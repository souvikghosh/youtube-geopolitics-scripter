"""SQLite database operations for storing videos and analysis results."""

import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Optional
from contextlib import contextmanager

from .config import DATABASE_PATH, DATA_DIR


def init_database():
    """Initialize the database with required tables."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with get_connection() as conn:
        cursor = conn.cursor()

        # Videos table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS videos (
                video_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                channel_id TEXT,
                channel_title TEXT,
                description TEXT,
                published_at TEXT,
                view_count INTEGER,
                like_count INTEGER,
                comment_count INTEGER,
                duration TEXT,
                thumbnail_url TEXT,
                fetched_at TEXT NOT NULL,
                is_geopolitics INTEGER DEFAULT 0,
                matched_keywords TEXT
            )
        """)

        # Transcripts table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transcripts (
                video_id TEXT PRIMARY KEY,
                transcript_text TEXT,
                language TEXT,
                is_auto_generated INTEGER,
                fetched_at TEXT NOT NULL,
                FOREIGN KEY (video_id) REFERENCES videos(video_id)
            )
        """)

        # Analysis results table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS analysis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                video_id TEXT NOT NULL,
                title_pattern TEXT,
                content_structure TEXT,
                key_topics TEXT,
                intro_style TEXT,
                hook_type TEXT,
                analyzed_at TEXT NOT NULL,
                FOREIGN KEY (video_id) REFERENCES videos(video_id)
            )
        """)

        # Generated scripts table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS scripts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                script_text TEXT NOT NULL,
                word_count INTEGER,
                based_on_videos TEXT,
                generated_at TEXT NOT NULL
            )
        """)

        conn.commit()


@contextmanager
def get_connection():
    """Context manager for database connections."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


def save_video(video_data: dict) -> bool:
    """Save or update a video in the database."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT OR REPLACE INTO videos (
                video_id, title, channel_id, channel_title, description,
                published_at, view_count, like_count, comment_count,
                duration, thumbnail_url, fetched_at, is_geopolitics, matched_keywords
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            video_data["video_id"],
            video_data["title"],
            video_data.get("channel_id"),
            video_data.get("channel_title"),
            video_data.get("description"),
            video_data.get("published_at"),
            video_data.get("view_count", 0),
            video_data.get("like_count", 0),
            video_data.get("comment_count", 0),
            video_data.get("duration"),
            video_data.get("thumbnail_url"),
            datetime.now().isoformat(),
            video_data.get("is_geopolitics", 0),
            video_data.get("matched_keywords", ""),
        ))
        conn.commit()
        return True


def save_transcript(video_id: str, transcript_text: str, language: str = "hi",
                    is_auto_generated: bool = True) -> bool:
    """Save a video transcript."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT OR REPLACE INTO transcripts (
                video_id, transcript_text, language, is_auto_generated, fetched_at
            ) VALUES (?, ?, ?, ?, ?)
        """, (
            video_id,
            transcript_text,
            language,
            1 if is_auto_generated else 0,
            datetime.now().isoformat(),
        ))
        conn.commit()
        return True


def save_analysis(video_id: str, analysis_data: dict) -> bool:
    """Save analysis results for a video."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO analysis (
                video_id, title_pattern, content_structure, key_topics,
                intro_style, hook_type, analyzed_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            video_id,
            analysis_data.get("title_pattern"),
            analysis_data.get("content_structure"),
            analysis_data.get("key_topics"),
            analysis_data.get("intro_style"),
            analysis_data.get("hook_type"),
            datetime.now().isoformat(),
        ))
        conn.commit()
        return True


def save_script(topic: str, script_text: str, word_count: int,
                based_on_videos: list) -> int:
    """Save a generated script and return its ID."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO scripts (
                topic, script_text, word_count, based_on_videos, generated_at
            ) VALUES (?, ?, ?, ?, ?)
        """, (
            topic,
            script_text,
            word_count,
            ",".join(based_on_videos) if based_on_videos else "",
            datetime.now().isoformat(),
        ))
        conn.commit()
        return cursor.lastrowid


def get_video(video_id: str) -> Optional[dict]:
    """Get a video by ID."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM videos WHERE video_id = ?", (video_id,))
        row = cursor.fetchone()
        return dict(row) if row else None


def get_transcript(video_id: str) -> Optional[str]:
    """Get transcript text for a video."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT transcript_text FROM transcripts WHERE video_id = ?",
            (video_id,)
        )
        row = cursor.fetchone()
        return row["transcript_text"] if row else None


def get_geopolitics_videos(limit: int = 100, min_views: int = 0) -> list:
    """Get geopolitics videos, optionally filtered by minimum views."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT v.*, t.transcript_text
            FROM videos v
            LEFT JOIN transcripts t ON v.video_id = t.video_id
            WHERE v.is_geopolitics = 1 AND v.view_count >= ?
            ORDER BY v.view_count DESC
            LIMIT ?
        """, (min_views, limit))
        return [dict(row) for row in cursor.fetchall()]


def get_videos_with_transcripts(limit: int = 100) -> list:
    """Get videos that have transcripts."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT v.*, t.transcript_text
            FROM videos v
            INNER JOIN transcripts t ON v.video_id = t.video_id
            WHERE v.is_geopolitics = 1
            ORDER BY v.view_count DESC
            LIMIT ?
        """, (limit,))
        return [dict(row) for row in cursor.fetchall()]


def get_stats() -> dict:
    """Get database statistics."""
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) as count FROM videos")
        total_videos = cursor.fetchone()["count"]

        cursor.execute("SELECT COUNT(*) as count FROM videos WHERE is_geopolitics = 1")
        geopolitics_videos = cursor.fetchone()["count"]

        cursor.execute("SELECT COUNT(*) as count FROM transcripts")
        transcripts = cursor.fetchone()["count"]

        cursor.execute("SELECT COUNT(*) as count FROM analysis")
        analyses = cursor.fetchone()["count"]

        cursor.execute("SELECT COUNT(*) as count FROM scripts")
        scripts = cursor.fetchone()["count"]

        cursor.execute("""
            SELECT AVG(view_count) as avg_views
            FROM videos WHERE is_geopolitics = 1
        """)
        avg_views = cursor.fetchone()["avg_views"] or 0

        return {
            "total_videos": total_videos,
            "geopolitics_videos": geopolitics_videos,
            "transcripts": transcripts,
            "analyses": analyses,
            "scripts_generated": scripts,
            "avg_views_geopolitics": int(avg_views),
        }


def list_videos(limit: int = 20, geopolitics_only: bool = True) -> list:
    """List videos with basic info."""
    with get_connection() as conn:
        cursor = conn.cursor()
        query = """
            SELECT video_id, title, channel_title, view_count, published_at
            FROM videos
        """
        if geopolitics_only:
            query += " WHERE is_geopolitics = 1"
        query += " ORDER BY view_count DESC LIMIT ?"

        cursor.execute(query, (limit,))
        return [dict(row) for row in cursor.fetchall()]
