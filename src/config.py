"""Configuration and constants for the YouTube Geopolitics Scripter."""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
DATABASE_PATH = DATA_DIR / "videos.db"

# YouTube API
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

# YouTube search parameters
YOUTUBE_REGION_CODE = "IN"  # India
YOUTUBE_CATEGORY_ID = "25"  # News & Politics
YOUTUBE_DEFAULT_MAX_RESULTS = 50

# Geopolitics keywords for filtering
GEOPOLITICS_KEYWORDS = [
    # Bilateral relations
    "india-china", "india china", "india-pakistan", "india pakistan",
    "india-bangladesh", "india bangladesh", "india-nepal", "india nepal",
    "india-sri lanka", "india sri lanka", "india-maldives", "india maldives",
    "india-myanmar", "india myanmar", "india-bhutan", "india bhutan",

    # Border issues
    "lac", "line of actual control", "loc", "line of control",
    "arunachal", "ladakh", "kashmir", "galwan", "doklam", "siachen",
    "aksai chin", "gilgit", "pok", "balochistan",

    # Defense
    "defense deal", "defence deal", "s-400", "s400", "rafale",
    "brahmos", "tejas", "ins vikrant", "agni", "prithvi",
    "indian navy", "indian army", "indian air force", "iaf",
    "isro", "drdo", "hal",

    # Diplomacy
    "foreign policy", "modi meeting", "bilateral", "trilateral",
    "brics", "sco", "g20", "g7", "quad", "un", "unga",
    "diplomatic row", "diplomatic tension", "ambassador",
    "high commissioner", "mea", "jaishankar", "doval",

    # Economic
    "sanctions", "trade war", "tariff", "visa", "trade deficit",
    "fta", "free trade", "investment",

    # Strategic
    "nuclear", "missile", "submarine", "aircraft carrier",
    "military exercise", "war games", "ceasefire",

    # Current topics
    "pla", "chinese military", "pakistan army",
    "terrorism", "cross border", "infiltration",
    "belt and road", "bri", "cpec", "string of pearls",
]

# Timeframe options
TIMEFRAMES = {
    "1d": 1,
    "7d": 7,
    "14d": 14,
    "30d": 30,
}

# Script generation settings
TARGET_SCRIPT_DURATION_MINUTES = 5
WORDS_PER_MINUTE = 150  # Average speaking rate for Hinglish content
TARGET_WORD_COUNT = TARGET_SCRIPT_DURATION_MINUTES * WORDS_PER_MINUTE

# Minimum requirements for video analysis
MIN_VIEWS_FOR_SUCCESS = 10000
MIN_TRANSCRIPT_LENGTH = 500  # characters
