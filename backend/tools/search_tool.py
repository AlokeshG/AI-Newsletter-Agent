import os
from pathlib import Path
from dotenv import load_dotenv
import requests

# Load .env
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

NEWS_API_KEY = os.getenv("NEWS_API_KEY")


def search_ai_news(query):
    if not NEWS_API_KEY:
        raise ValueError("NEWS_API_KEY not found in .env")

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": query,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 5,
        "apiKey": NEWS_API_KEY,
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        articles = []

        for article in data.get("articles", []):
            articles.append({
                "title": article.get("title", "No Title"),
                "content": article.get("description") or article.get("content") or "",
                "url": article.get("url", "")
            })

        return articles

    except requests.exceptions.RequestException as e:
        print(f"NewsAPI Error: {e}")
        return []


if __name__ == "__main__":
    news = search_ai_news("Latest AI Agent News")

    if not news:
        print("No articles found.")
    else:
        for article in news:
            print("=" * 80)
            print("Title :", article["title"])
            print("URL   :", article["url"])
            print("Content:", article["content"])