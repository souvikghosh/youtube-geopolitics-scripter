# YouTube Geopolitics Script Generator

A personal tool that analyzes trending Indian geopolitics YouTube videos and generates Hinglish video scripts based on successful patterns.

## Features

- Fetches trending videos from YouTube (India, News & Politics category)
- Filters for geopolitics content using keyword matching
- Extracts and analyzes video transcripts
- Identifies successful title patterns and content structures
- Generates 5-minute Hinglish scripts using template-based generation

## Setup

### 1. Clone and create virtual environment

```bash
cd youtube-geopolitics-scripter
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows
```

### 2. Install dependencies

```bash
pip install -r requirements.txt

# Download NLP models
python -m spacy download en_core_web_sm
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('punkt_tab')"
```

### 3. Configure API Key

```bash
cp .env.example .env
# Edit .env and add your YouTube API key
```

Get your YouTube Data API v3 key:
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project (or select existing)
3. Enable "YouTube Data API v3"
4. Create credentials (API Key)
5. Copy the key to your `.env` file

## Usage

### Analyze trending videos

```bash
# Analyze last 7 days (default)
python main.py analyze

# Analyze specific timeframe
python main.py analyze --timeframe 1d
python main.py analyze --timeframe 7d
python main.py analyze --timeframe 30d

# Limit number of videos
python main.py analyze --max-videos 25
```

### Generate a script

```bash
# Generate script for a topic
python main.py generate "India-Maldives diplomatic row"

# Specify output file
python main.py generate "LAC tensions with China" --output script.md
```

### View stored data

```bash
# List stored videos
python main.py list-videos

# Show statistics
python main.py stats
```

## Project Structure

```
youtube-geopolitics-scripter/
├── .gitignore
├── .env.example
├── .env                    # Your API key (not committed)
├── requirements.txt
├── README.md
├── main.py                 # CLI entry point
├── src/
│   ├── __init__.py
│   ├── config.py           # Configuration and constants
│   ├── database.py         # SQLite operations
│   ├── youtube_client.py   # YouTube API wrapper
│   ├── transcript.py       # Transcript fetching
│   ├── analyzer.py         # Pattern analysis
│   └── generator.py        # Script generation
├── templates/
│   └── hinglish_geopolitics.py  # Script templates
└── data/
    └── videos.db           # SQLite database (created on first run)
```

## Geopolitics Keywords Tracked

India-China, India-Pakistan, LAC, LOC, Arunachal, Ladakh, Kashmir, defense deal, S-400, Rafale, foreign policy, Modi meeting, bilateral, BRICS, SCO, G20, UN, Bangladesh, Nepal, Sri Lanka, Maldives, Myanmar, Indian Navy, Indian Army, IAF, ISRO, nuclear, sanctions, trade war, visa, diplomatic row

## Limitations

- Transcripts available for ~70-80% of videos (depends on auto-captions)
- API quota: 10,000 units/day (sufficient for personal use)
- Template-based generation is less creative than LLM but free and offline

## License

Personal use only.
