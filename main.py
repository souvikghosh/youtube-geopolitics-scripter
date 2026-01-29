#!/usr/bin/env python3
"""
YouTube Geopolitics Scripter - CLI Entry Point

Analyzes trending Indian geopolitics YouTube videos and generates
Hinglish video scripts based on successful patterns.
"""

import argparse
import sys
from pathlib import Path

from src.config import YOUTUBE_API_KEY, TIMEFRAMES, DATABASE_PATH
from src.database import (
    init_database,
    save_video,
    save_transcript,
    save_analysis,
    save_script,
    get_stats,
    list_videos,
    get_geopolitics_videos,
    get_videos_with_transcripts,
)
from src.youtube_client import YouTubeClient
from src.transcript import TranscriptFetcher
from src.analyzer import VideoAnalyzer
from src.generator import ScriptGenerator


def cmd_analyze(args):
    """Analyze trending geopolitics videos."""
    print("Initializing database...")
    init_database()

    if not YOUTUBE_API_KEY:
        print("Error: YOUTUBE_API_KEY not set in .env file")
        print("Get your API key from: https://console.cloud.google.com/")
        sys.exit(1)

    days = TIMEFRAMES.get(args.timeframe, 7)
    max_videos = args.max_videos

    print(f"Fetching trending videos from last {days} days...")
    print(f"Maximum videos to analyze: {max_videos}")

    try:
        client = YouTubeClient()
        videos = client.search_geopolitics_videos(
            days_back=days,
            max_results=max_videos,
        )
    except Exception as e:
        print(f"Error fetching videos: {e}")
        sys.exit(1)

    print(f"Found {len(videos)} geopolitics videos")

    if not videos:
        print("No videos found. Try different timeframe or check API key.")
        return

    # Save videos and fetch transcripts
    fetcher = TranscriptFetcher()
    analyzer = VideoAnalyzer()

    videos_with_transcripts = 0
    analyzed_count = 0

    for i, video in enumerate(videos, 1):
        print(f"\n[{i}/{len(videos)}] {video['title'][:60]}...")

        # Save video
        save_video(video)

        # Fetch transcript
        print("  Fetching transcript...")
        transcript = fetcher.get_transcript(video["video_id"])

        if transcript:
            save_transcript(
                video["video_id"],
                transcript["text"],
                transcript["language"],
                transcript["is_auto_generated"],
            )
            video["transcript_text"] = transcript["text"]
            videos_with_transcripts += 1
            print(f"  Transcript: {len(transcript['text'])} chars")

            # Analyze video
            print("  Analyzing patterns...")
            analysis = analyzer.analyze_video(video)
            save_analysis(video["video_id"], analysis)
            analyzed_count += 1
        else:
            print("  No transcript available")

        print(f"  Views: {video.get('view_count', 'N/A'):,}")

    print("\n" + "=" * 50)
    print("Analysis Complete!")
    print(f"Videos processed: {len(videos)}")
    print(f"Transcripts fetched: {videos_with_transcripts}")
    print(f"Videos analyzed: {analyzed_count}")

    # Show pattern summary if we have data
    if analyzed_count > 0:
        print("\nTop Patterns in Successful Videos:")
        videos_data = get_videos_with_transcripts(50)
        if videos_data:
            patterns = analyzer.get_successful_patterns(videos_data)
            if "title_patterns" in patterns:
                print("\nTitle Patterns:")
                for pattern, count in list(patterns["title_patterns"].items())[:5]:
                    print(f"  - {pattern}: {count}")
            if "trending_topics" in patterns:
                print("\nTrending Topics:")
                for topic, count in list(patterns["trending_topics"].items())[:10]:
                    print(f"  - {topic}: {count}")


def cmd_generate(args):
    """Generate a video script."""
    print("Initializing...")
    init_database()

    topic = args.topic
    print(f"Generating script for: {topic}")

    # Get reference videos
    print("Loading reference videos...")
    reference_videos = get_videos_with_transcripts(50)

    if not reference_videos:
        print("Warning: No analyzed videos found. Generating with default patterns.")
        reference_videos = None

    # Generate script
    generator = ScriptGenerator()
    result = generator.generate_script(
        topic=topic,
        reference_videos=reference_videos,
    )

    # Display script
    print("\n" + "=" * 60)
    print("GENERATED SCRIPT")
    print("=" * 60)
    print(f"\nTopic: {result['topic']}")
    print(f"Word Count: {result['word_count']}")
    print(f"Estimated Duration: {result['estimated_duration_mins']} minutes")
    print(f"Hook Type: {result['hook_type']}")
    print(f"Structure: {result['structure']}")

    print("\n--- TITLE SUGGESTIONS ---")
    for i, title in enumerate(result['title_suggestions'], 1):
        print(f"{i}. {title}")

    print("\n--- SCRIPT ---\n")
    print(result['script'])
    print("\n" + "=" * 60)

    # Save to file if output specified
    if args.output:
        output_path = Path(args.output)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"# {topic}\n\n")
            f.write(f"**Word Count:** {result['word_count']}\n")
            f.write(f"**Duration:** ~{result['estimated_duration_mins']} minutes\n\n")
            f.write("## Title Suggestions\n\n")
            for title in result['title_suggestions']:
                f.write(f"- {title}\n")
            f.write("\n## Script\n\n")
            f.write(result['script'])
        print(f"\nScript saved to: {output_path}")

    # Save to database
    script_id = save_script(
        topic=topic,
        script_text=result['script'],
        word_count=result['word_count'],
        based_on_videos=[v['video_id'] for v in (reference_videos or [])[:5]],
    )
    print(f"Script saved to database (ID: {script_id})")


def cmd_list_videos(args):
    """List stored videos."""
    init_database()

    videos = list_videos(limit=args.limit, geopolitics_only=True)

    if not videos:
        print("No videos found. Run 'analyze' first.")
        return

    print(f"\nStored Geopolitics Videos ({len(videos)} shown):\n")
    print("-" * 80)

    for v in videos:
        views = v.get('view_count', 0)
        views_str = f"{views:,}" if views else "N/A"
        title = v['title'][:55] + "..." if len(v['title']) > 55 else v['title']
        channel = v.get('channel_title', 'Unknown')[:20]

        print(f"{title}")
        print(f"  Channel: {channel} | Views: {views_str}")
        print(f"  ID: {v['video_id']}")
        print("-" * 80)


def cmd_stats(args):
    """Show database statistics."""
    init_database()

    stats = get_stats()

    print("\nDatabase Statistics:")
    print("=" * 40)
    print(f"Total Videos:         {stats['total_videos']}")
    print(f"Geopolitics Videos:   {stats['geopolitics_videos']}")
    print(f"With Transcripts:     {stats['transcripts']}")
    print(f"Analyzed:             {stats['analyses']}")
    print(f"Scripts Generated:    {stats['scripts_generated']}")
    print(f"Avg Views (Geopol.):  {stats['avg_views_geopolitics']:,}")
    print("=" * 40)
    print(f"\nDatabase: {DATABASE_PATH}")


def main():
    parser = argparse.ArgumentParser(
        description="YouTube Geopolitics Script Generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py analyze                    # Analyze trending videos
  python main.py analyze --timeframe 30d   # Analyze last 30 days
  python main.py generate "India-China LAC" # Generate script
  python main.py list-videos               # List stored videos
  python main.py stats                     # Show statistics
        """,
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Analyze command
    analyze_parser = subparsers.add_parser(
        "analyze",
        help="Analyze trending geopolitics videos",
    )
    analyze_parser.add_argument(
        "--timeframe",
        choices=list(TIMEFRAMES.keys()),
        default="7d",
        help="Timeframe to analyze (default: 7d)",
    )
    analyze_parser.add_argument(
        "--max-videos",
        type=int,
        default=50,
        help="Maximum videos to analyze (default: 50)",
    )
    analyze_parser.set_defaults(func=cmd_analyze)

    # Generate command
    generate_parser = subparsers.add_parser(
        "generate",
        help="Generate a video script",
    )
    generate_parser.add_argument(
        "topic",
        help="Topic for the script",
    )
    generate_parser.add_argument(
        "--output", "-o",
        help="Output file path (optional)",
    )
    generate_parser.set_defaults(func=cmd_generate)

    # List videos command
    list_parser = subparsers.add_parser(
        "list-videos",
        help="List stored videos",
    )
    list_parser.add_argument(
        "--limit",
        type=int,
        default=20,
        help="Number of videos to show (default: 20)",
    )
    list_parser.set_defaults(func=cmd_list_videos)

    # Stats command
    stats_parser = subparsers.add_parser(
        "stats",
        help="Show database statistics",
    )
    stats_parser.set_defaults(func=cmd_stats)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    args.func(args)


if __name__ == "__main__":
    main()
