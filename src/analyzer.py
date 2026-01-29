"""Pattern analysis for successful geopolitics videos."""

import re
from collections import Counter
from typing import Optional

try:
    import spacy
    SPACY_AVAILABLE = True
except ImportError:
    SPACY_AVAILABLE = False

try:
    import nltk
    from nltk.tokenize import sent_tokenize, word_tokenize
    from nltk.corpus import stopwords
    NLTK_AVAILABLE = True
except ImportError:
    NLTK_AVAILABLE = False

from .config import GEOPOLITICS_KEYWORDS, MIN_VIEWS_FOR_SUCCESS


class VideoAnalyzer:
    """Analyzes video patterns for script generation."""

    def __init__(self):
        self.nlp = None
        self.stop_words = set()

        if SPACY_AVAILABLE:
            try:
                self.nlp = spacy.load("en_core_web_sm")
            except OSError:
                print("SpaCy model not found. Run: python -m spacy download en_core_web_sm")

        if NLTK_AVAILABLE:
            try:
                self.stop_words = set(stopwords.words("english"))
                self.stop_words.update(stopwords.words("hindi") if "hindi" in stopwords.fileids() else [])
            except LookupError:
                print("NLTK data not found. Run: python -c \"import nltk; nltk.download('stopwords')\"")

    def analyze_video(self, video: dict) -> dict:
        """
        Analyze a single video for patterns.

        Args:
            video: Video data dict with title, description, transcript_text

        Returns:
            Analysis results dict
        """
        title = video.get("title", "")
        transcript = video.get("transcript_text", "")

        return {
            "video_id": video.get("video_id"),
            "title_pattern": self._analyze_title_pattern(title),
            "content_structure": self._analyze_content_structure(transcript),
            "key_topics": self._extract_key_topics(title, transcript),
            "intro_style": self._analyze_intro(transcript),
            "hook_type": self._identify_hook_type(title, transcript),
        }

    def _analyze_title_pattern(self, title: str) -> str:
        """Identify the title pattern used."""
        patterns = []

        # Check for common patterns
        if "?" in title:
            patterns.append("question")
        if "!" in title:
            patterns.append("exclamation")
        if re.search(r"\d+", title):
            patterns.append("numbers")
        if re.search(r"breaking|urgent|live|latest", title.lower()):
            patterns.append("urgency")
        if re.search(r"exclusive|reveal|secret|inside", title.lower()):
            patterns.append("exclusive")
        if "|" in title or ":" in title:
            patterns.append("segmented")
        if re.search(r"vs\.?|versus|बनाम", title.lower()):
            patterns.append("comparison")
        if re.search(r"why|क्यों|कैसे|how", title.lower()):
            patterns.append("explainer")
        if re.search(r"warn|threat|danger|खतरा", title.lower()):
            patterns.append("warning")

        return ",".join(patterns) if patterns else "standard"

    def _analyze_content_structure(self, transcript: str) -> str:
        """Analyze the content structure of transcript."""
        if not transcript or len(transcript) < 100:
            return "insufficient_data"

        # Approximate structure based on length segments
        length = len(transcript)
        intro_end = length // 10
        conclusion_start = length - (length // 10)

        structures = []

        # Check for numbered points
        if re.search(r"(first|second|third|पहला|दूसरा|तीसरा|number \d|point \d)", transcript.lower()):
            structures.append("numbered_points")

        # Check for timeline/chronological
        if re.search(r"(\d{4}|yesterday|today|tomorrow|कल|आज)", transcript.lower()):
            structures.append("chronological")

        # Check for argument structure
        if re.search(r"(however|but|although|लेकिन|परंतु|on the other hand)", transcript.lower()):
            structures.append("argumentative")

        # Check for Q&A style
        if transcript.count("?") > 5:
            structures.append("qa_style")

        return ",".join(structures) if structures else "narrative"

    def _extract_key_topics(self, title: str, transcript: str) -> str:
        """Extract key topics from video content."""
        text = f"{title} {transcript}".lower()
        found_topics = []

        for keyword in GEOPOLITICS_KEYWORDS:
            if keyword.lower() in text:
                found_topics.append(keyword)

        # Also extract named entities if spacy available
        if self.nlp and transcript:
            try:
                # Process only first 10000 chars for performance
                doc = self.nlp(transcript[:10000])
                entities = [
                    ent.text for ent in doc.ents
                    if ent.label_ in ("GPE", "ORG", "PERSON", "EVENT")
                ]
                found_topics.extend(entities[:10])
            except Exception:
                pass

        # Deduplicate and limit
        unique_topics = list(dict.fromkeys(found_topics))
        return ",".join(unique_topics[:20])

    def _analyze_intro(self, transcript: str) -> str:
        """Analyze the intro style."""
        if not transcript or len(transcript) < 200:
            return "unknown"

        intro = transcript[:500].lower()

        styles = []

        # Check for greeting
        if re.search(r"(namaste|namaskar|hello|hi|नमस्ते|नमस्कार|स्वागत)", intro):
            styles.append("greeting")

        # Check for hook/question
        if re.search(r"(क्या आप|do you know|have you|did you|kya aap)", intro):
            styles.append("question_hook")

        # Check for news hook
        if re.search(r"(breaking|just in|big news|बड़ी खबर|ताज़ा)", intro):
            styles.append("news_hook")

        # Check for context setting
        if re.search(r"(today we|आज हम|in this video|is video mein)", intro):
            styles.append("context_setting")

        # Check for dramatic
        if re.search(r"(!.*!|shock|unbelievable|चौंकाने|हैरान)", intro):
            styles.append("dramatic")

        return ",".join(styles) if styles else "direct"

    def _identify_hook_type(self, title: str, transcript: str) -> str:
        """Identify the type of hook used."""
        text = f"{title} {transcript[:300] if transcript else ''}".lower()

        if re.search(r"(क्यों|why|reason|वजह)", text):
            return "curiosity"
        if re.search(r"(breaking|urgent|अभी|just now)", text):
            return "urgency"
        if re.search(r"(exclusive|पहली बार|first time|reveal)", text):
            return "exclusivity"
        if re.search(r"(warn|danger|खतरा|threat)", text):
            return "fear"
        if re.search(r"(proud|victory|जीत|गर्व)", text):
            return "pride"

        return "informational"

    def get_successful_patterns(self, videos: list) -> dict:
        """
        Analyze multiple videos to find successful patterns.

        Args:
            videos: List of video dicts with view_count

        Returns:
            Dict of pattern frequencies for successful videos
        """
        successful = [
            v for v in videos
            if v.get("view_count", 0) >= MIN_VIEWS_FOR_SUCCESS
        ]

        if not successful:
            return {"error": "No successful videos found"}

        title_patterns = Counter()
        content_structures = Counter()
        intro_styles = Counter()
        hook_types = Counter()
        topics = Counter()

        for video in successful:
            analysis = self.analyze_video(video)

            for pattern in analysis["title_pattern"].split(","):
                if pattern:
                    title_patterns[pattern] += 1

            for structure in analysis["content_structure"].split(","):
                if structure:
                    content_structures[structure] += 1

            for style in analysis["intro_style"].split(","):
                if style:
                    intro_styles[style] += 1

            hook_types[analysis["hook_type"]] += 1

            for topic in analysis["key_topics"].split(","):
                if topic:
                    topics[topic] += 1

        return {
            "sample_size": len(successful),
            "avg_views": sum(v.get("view_count", 0) for v in successful) // len(successful),
            "title_patterns": dict(title_patterns.most_common(10)),
            "content_structures": dict(content_structures.most_common(10)),
            "intro_styles": dict(intro_styles.most_common(10)),
            "hook_types": dict(hook_types.most_common(10)),
            "trending_topics": dict(topics.most_common(20)),
        }

    def extract_arguments(self, transcript: str) -> list:
        """Extract main arguments/points from transcript."""
        if not transcript:
            return []

        arguments = []

        # Split into sentences
        if NLTK_AVAILABLE:
            try:
                sentences = sent_tokenize(transcript)
            except Exception:
                sentences = transcript.split("।")  # Hindi sentence splitter
        else:
            sentences = re.split(r"[.।!?]", transcript)

        # Look for key argument indicators
        argument_markers = [
            r"(important|महत्वपूर्ण|key point|मुख्य बात)",
            r"(because|क्योंकि|reason|कारण)",
            r"(therefore|इसलिए|hence|अतः)",
            r"(first|second|third|पहला|दूसरा|तीसरा)",
        ]

        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) < 20:
                continue

            for marker in argument_markers:
                if re.search(marker, sentence.lower()):
                    arguments.append(sentence)
                    break

        return arguments[:10]  # Limit to top 10 arguments
