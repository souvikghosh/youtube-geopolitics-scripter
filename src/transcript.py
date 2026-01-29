"""Transcript fetching using youtube-transcript-api."""

from typing import Optional
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable,
)


class TranscriptFetcher:
    """Fetches transcripts from YouTube videos."""

    # Preferred languages in order of priority
    PREFERRED_LANGUAGES = ["hi", "en", "hi-Latn", "en-IN"]

    def __init__(self):
        self.api = YouTubeTranscriptApi()

    def get_transcript(self, video_id: str) -> Optional[dict]:
        """
        Fetch transcript for a video.

        Args:
            video_id: YouTube video ID

        Returns:
            Dict with transcript text, language, and auto-generated flag,
            or None if transcript unavailable
        """
        try:
            transcript_list = self.api.list(video_id)

            # Try to get manually created transcript first
            transcript = self._try_get_transcript(
                transcript_list, generated=False
            )

            # Fall back to auto-generated
            if not transcript:
                transcript = self._try_get_transcript(
                    transcript_list, generated=True
                )

            if transcript:
                return transcript

            # Last resort: get any available transcript
            for t in transcript_list:
                fetched = t.fetch()
                return {
                    "text": self._format_transcript(fetched),
                    "language": t.language_code,
                    "is_auto_generated": t.is_generated,
                }

        except TranscriptsDisabled:
            print(f"Transcripts disabled for video: {video_id}")
        except NoTranscriptFound:
            print(f"No transcript found for video: {video_id}")
        except VideoUnavailable:
            print(f"Video unavailable: {video_id}")
        except Exception as e:
            print(f"Error fetching transcript for {video_id}: {e}")

        return None

    def _try_get_transcript(
        self, transcript_list, generated: bool
    ) -> Optional[dict]:
        """Try to get transcript in preferred languages."""
        for lang in self.PREFERRED_LANGUAGES:
            try:
                if generated:
                    transcript = transcript_list.find_generated_transcript(
                        [lang]
                    )
                else:
                    transcript = transcript_list.find_manually_created_transcript(
                        [lang]
                    )

                fetched = transcript.fetch()
                return {
                    "text": self._format_transcript(fetched),
                    "language": transcript.language_code,
                    "is_auto_generated": transcript.is_generated,
                }
            except NoTranscriptFound:
                continue

        return None

    def _format_transcript(self, transcript_data) -> str:
        """Convert transcript data to plain text."""
        # Handle both list and FetchedTranscript objects
        if hasattr(transcript_data, '__iter__'):
            parts = []
            for entry in transcript_data:
                if hasattr(entry, 'text'):
                    parts.append(entry.text.strip())
                elif isinstance(entry, dict) and entry.get("text"):
                    parts.append(entry["text"].strip())
            return " ".join(parts)
        return ""

    def get_transcript_with_timestamps(
        self, video_id: str
    ) -> Optional[list]:
        """
        Fetch transcript with timestamps for segment analysis.

        Returns:
            List of dicts with 'text', 'start', 'duration' keys
        """
        try:
            transcript_list = self.api.list(video_id)

            for lang in self.PREFERRED_LANGUAGES:
                try:
                    transcript = transcript_list.find_transcript([lang])
                    return transcript.fetch()
                except NoTranscriptFound:
                    continue

            # Get any available
            for t in transcript_list:
                return t.fetch()

        except Exception as e:
            print(f"Error fetching timestamped transcript: {e}")

        return None
