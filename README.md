# Latest News Scraper (Streamlit)

This is a simple Streamlit application that aggregates the latest headlines from RSS feeds and optionally fetches article snippets.

## Features
- Pre-populated RSS feeds (BBC, Reuters, CNN, Al Jazeera, The Hindu)
- Add custom RSS URLs
- Optionally fetch the first paragraph of the article (slower)
- Filter headlines by keyword
- Export results as CSV

## Run locally
1. Create a virtualenv (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   streamlit run app.py
   ```

## Docker
Build and run:
```bash
docker build -t news-scraper .
docker run -p 8501:8501 news-scraper
```

## Deploy
- Streamlit Community Cloud: push the repo to GitHub and connect.
- Any container platform (Docker, Google Cloud Run, AWS ECS, Azure Container Instances): use the Dockerfile.

## Notes
- This project uses RSS feeds - no API keys required.
- Respect the terms of the news websites. For heavy production use, consider official APIs (NewsAPI, GDELT, etc.).