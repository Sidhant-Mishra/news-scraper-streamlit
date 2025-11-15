
import streamlit as st
import feedparser
import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

DEFAULT_FEEDS = {
    "BBC World": "http://feeds.bbci.co.uk/news/world/rss.xml",
    "Reuters World": "http://feeds.reuters.com/Reuters/worldNews",
    "CNN Top": "http://rss.cnn.com/rss/edition.rss",
    "Al Jazeera": "https://www.aljazeera.com/xml/rss/all.xml",
    "The Hindu": "https://www.thehindu.com/news/international/feeder/default.rss"
}

st.set_page_config(page_title="Latest News Scraper", layout="wide")

st.title("Latest News Scraper - Streamlit")
st.markdown(
    "Scrapes headlines from RSS feeds and (optionally) fetches article snippets. "
    "Add your own RSS URLs, filter by keywords, and export results."
)

with st.sidebar:
    st.header("Configuration")
    feeds = st.multiselect("Choose feeds to fetch (pre-populated)", list(DEFAULT_FEEDS.keys()), default=list(DEFAULT_FEEDS.keys())[:3])
    custom_feed = st.text_input("Or add a custom RSS feed URL and click Add", "")
    add_feed = st.button("Add custom feed")
    if add_feed and custom_feed:
        try:
            parsed = feedparser.parse(custom_feed)
            if parsed.bozo:
                st.warning("Feed appears invalid but will still be added. You may get no entries.")
            DEFAULT_FEEDS[custom_feed] = custom_feed
            feeds.append(custom_feed)
            st.success("Added custom feed for this session.")
        except Exception as e:
            st.error(f"Could not add feed: {e}")

    fetch_full = st.checkbox("Fetch article snippet (slow)", value=False)
    max_items = st.slider("Max items per feed", min_value=5, max_value=50, value=15)
    keyword = st.text_input("Filter headlines by keyword (case-insensitive)", "")
    st.write("---")
    st.markdown("Export / Deploy")
    if st.button("Export results as CSV"):
        st.session_state.get("export_csv", True)

# Build selected feed URL list
feed_urls = []
for key in feeds:
    if key in DEFAULT_FEEDS:
        feed_urls.append((key, DEFAULT_FEEDS[key]))
    else:
        # If user typed a full URL as selection
        feed_urls.append((key, key))

if not feed_urls:
    st.warning("No feeds selected. Use the sidebar to choose feeds or add custom RSS URLs.")
    st.stop()

progress_text = st.empty()
all_entries = []

for name, url in feed_urls:
    progress_text.text(f"Fetching: {name} - {url}")
    try:
        parsed = feedparser.parse(url)
        entries = parsed.entries[:max_items]
        for e in entries:
            title = e.get('title', '')
            link = e.get('link', '')
            published = e.get('published', e.get('updated', ''))
            summary = e.get('summary', '')
            snippet = ""
            if fetch_full and link:
                # attempt to fetch the article and extract first meaningful paragraph
                try:
                    resp = requests.get(link, timeout=6, headers={'User-Agent':'news-scraper/1.0'})
                    if resp.status_code == 200:
                        soup = BeautifulSoup(resp.text, 'html.parser')
                        article = soup.find('article')
                        if article:
                            p = article.find('p')
                            snippet = p.get_text().strip() if p else ""
                        if not snippet:
                            p = soup.find('p')
                            snippet = p.get_text().strip() if p else ""
                        if snippet and len(snippet)>500:
                            snippet = snippet[:500].rsplit(' ',1)[0] + "..."
                except Exception:
                    snippet = ""
            item = {
                "source": name,
                "feed_url": url,
                "title": title,
                "link": link,
                "published": published,
                "summary": summary,
                "snippet": snippet
            }
            all_entries.append(item)
    except Exception as ex:
        st.error(f"Error fetching {name}: {ex}")

progress_text.text("Build table...")

df = pd.DataFrame(all_entries)
if keyword:
    df = df[df['title'].str.contains(keyword, case=False, na=False) | df['summary'].str.contains(keyword, case=False, na=False)]

if df.empty:
    st.info("No articles found for the selected feeds / filters.")
else:
    st.write(f"Found {len(df)} articles.")
    def make_clickable(link):
        return f'<a href="{link}" target="_blank">Open</a>' if link else ""
    df_display = df.copy()
    df_display['link'] = df_display['link'].apply(lambda x: make_clickable(x))
    st.write("### Articles")
    st.markdown(df_display.to_html(escape=False, index=False), unsafe_allow_html=True)
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("Download CSV", data=csv, file_name=f"news_{datetime.utcnow().strftime('%Y%m%d_%H%M')}.csv", mime='text/csv')

st.write("---")
st.markdown("## Notes")
st.markdown("""
- This app uses RSS feeds (no API keys). RSS is the fastest, most reliable way to get latest headlines.
- If you enable 'Fetch article snippet', the app will make HTTP requests to article pages to extract the first paragraph - this is slower and may fail on some sites that block scrapers.
- To deploy: you can use Streamlit Community Cloud, Docker, or any container platform. A Dockerfile is included.
- Respect site terms of service. This app is intended for personal / educational use.
""")
