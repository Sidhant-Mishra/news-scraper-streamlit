
# 🚀 Latest News Scraper (Streamlit App)

A powerful, real-time global news aggregator with zero API usage.

## ▶️ Live Demo
https://news-scraper-app-wemusepugzjsyygh4mwsvk.streamlit.app/

---

## 🖼️ Preview Screenshots
![Preview 1](assets/screen1.png)
![Preview 2](assets/screen2.png)
![Preview 3](assets/screen3.png)

---

## 🏆 Features
- Global RSS-based news aggregation
- Custom RSS support
- Fast snippet extraction
- Keyword-based filtering
- Export to CSV
- Docker & Streamlit Cloud ready

---

## 🧠 Architecture
```
User → Streamlit → RSS Parser → HTML Snippet Extractor → DataFrame → CSV/Table Output
```

---

## 🐳 Run with Docker
```
docker build -t news-scraper .
docker run -p 8501:8501 news-scraper
```

---

## ☁ Deploy on Streamlit Cloud
1. Push to GitHub
2. Open Streamlit Cloud
3. Deploy repo

---

## License
MIT License
