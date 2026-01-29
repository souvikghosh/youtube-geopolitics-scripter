"""YouTube Data API v3 client for fetching trending videos."""

from datetime import datetime, timedelta
from typing import Optional
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from .config import (
    YOUTUBE_API_KEY,
    YOUTUBE_REGION_CODE,
    YOUTUBE_CATEGORY_ID,
    YOUTUBE_DEFAULT_MAX_RESULTS,
    GEOPOLITICS_KEYWORDS,
)


class YouTubeClient:
    """Client for interacting with YouTube Data API v3."""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or YOUTUBE_API_KEY
        if not self.api_key:
            raise ValueError(
                "YouTube API key not found. Set YOUTUBE_API_KEY in .env file."
            )
        self.youtube = build("youtube", "v3", developerKey=self.api_key)

    def search_trending_videos(
        self,
        days_back: int = 7,
        max_results: int = YOUTUBE_DEFAULT_MAX_RESULTS,
        query: Optional[str] = None,
    ) -> list:
        """
        Search for trending videos in News & Politics category.

        Args:
            days_back: Number of days to look back
            max_results: Maximum number of results to return
            query: Optional search query to filter results

        Returns:
            List of video data dictionaries
        """
        published_after = (
            datetime.utcnow() - timedelta(days=days_back)
        ).isoformat() + "Z"

        try:
            search_params = {
                "part": "snippet",
                "type": "video",
                "regionCode": YOUTUBE_REGION_CODE,
                "videoCategoryId": YOUTUBE_CATEGORY_ID,
                "publishedAfter": published_after,
                "maxResults": min(max_results, 50),
                "order": "viewCount",
            }

            if query:
                search_params["q"] = query

            request = self.youtube.search().list(**search_params)
            response = request.execute()

            videos = []
            video_ids = []

            for item in response.get("items", []):
                video_id = item["id"]["videoId"]
                video_ids.append(video_id)
                snippet = item["snippet"]

                videos.append({
                    "video_id": video_id,
                    "title": snippet["title"],
                    "channel_id": snippet["channelId"],
                    "channel_title": snippet["channelTitle"],
                    "description": snippet["description"],
                    "published_at": snippet["publishedAt"],
                    "thumbnail_url": snippet["thumbnails"]["high"]["url"],
                })

            # Get detailed stats for videos
            if video_ids:
                stats = self._get_video_stats(video_ids)
                for video in videos:
                    video_stats = stats.get(video["video_id"], {})
                    video.update(video_stats)

            return videos

        except HttpError as e:
            print(f"YouTube API error: {e}")
            raise

    def search_geopolitics_videos(
        self,
        days_back: int = 7,
        max_results: int = YOUTUBE_DEFAULT_MAX_RESULTS,
    ) -> list:
        """
        Search for geopolitics-related videos using keyword queries.

        This searches for specific geopolitics terms to get more relevant results.
        """
        all_videos = {}

        # Search with key geopolitics terms
        search_terms = [
            "India China news",
            "India Pakistan news",
            "Indian foreign policy",
            "India defense news",
            "India geopolitics",
            "India LAC news",
            "India diplomatic news",
        ]

        for term in search_terms:
            try:
                videos = self.search_trending_videos(
                    days_back=days_back,
                    max_results=25,
                    query=term,
                )
                for video in videos:
                    if video["video_id"] not in all_videos:
                        all_videos[video["video_id"]] = video
            except HttpError:
                continue

            if len(all_videos) >= max_results:
                break

        # Filter and tag videos
        result = []
        for video in all_videos.values():
            is_geo, keywords = self._is_geopolitics_video(video)
            video["is_geopolitics"] = 1 if is_geo else 0
            video["matched_keywords"] = ",".join(keywords)
            if is_geo:
                result.append(video)

        # Sort by view count
        result.sort(key=lambda x: x.get("view_count", 0), reverse=True)

        return result[:max_results]

    def _get_video_stats(self, video_ids: list) -> dict:
        """Get detailed statistics for videos."""
        try:
            request = self.youtube.videos().list(
                part="statistics,contentDetails",
                id=",".join(video_ids),
            )
            response = request.execute()

            stats = {}
            for item in response.get("items", []):
                video_id = item["id"]
                statistics = item.get("statistics", {})
                content_details = item.get("contentDetails", {})

                stats[video_id] = {
                    "view_count": int(statistics.get("viewCount", 0)),
                    "like_count": int(statistics.get("likeCount", 0)),
                    "comment_count": int(statistics.get("commentCount", 0)),
                    "duration": content_details.get("duration", ""),
                }

            return stats

        except HttpError as e:
            print(f"Error fetching video stats: {e}")
            return {}

    def _is_geopolitics_video(self, video: dict) -> tuple[bool, list]:
        """
        Check if a video is related to geopolitics.

        Returns:
            Tuple of (is_geopolitics, matched_keywords)
        """
        text_to_check = (
            f"{video.get('title', '')} {video.get('description', '')}"
        ).lower()

        matched = []
        for keyword in GEOPOLITICS_KEYWORDS:
            if keyword.lower() in text_to_check:
                matched.append(keyword)

        return len(matched) > 0, matched

    def get_video_details(self, video_id: str) -> Optional[dict]:
        """Get detailed information for a single video."""
        try:
            request = self.youtube.videos().list(
                part="snippet,statistics,contentDetails",
                id=video_id,
            )
            response = request.execute()

            items = response.get("items", [])
            if not items:
                return None

            item = items[0]
            snippet = item["snippet"]
            statistics = item.get("statistics", {})
            content_details = item.get("contentDetails", {})

            return {
                "video_id": video_id,
                "title": snippet["title"],
                "channel_id": snippet["channelId"],
                "channel_title": snippet["channelTitle"],
                "description": snippet["description"],
                "published_at": snippet["publishedAt"],
                "thumbnail_url": snippet["thumbnails"]["high"]["url"],
                "view_count": int(statistics.get("viewCount", 0)),
                "like_count": int(statistics.get("likeCount", 0)),
                "comment_count": int(statistics.get("commentCount", 0)),
                "duration": content_details.get("duration", ""),
            }

        except HttpError as e:
            print(f"Error fetching video details: {e}")
            return None
