from tools.search_tool import search_ai_news
from tools.summarize_tool import summarize_article

def run_newsletter_agent(goal):
    print("=" * 60)
    print("Goal:", goal)
    print("=" * 60)

    print("\n🔍 Searching latest AI news...\n")

    articles = search_ai_news("Latest AI Agent News")

    summaries = []

    for i, article in enumerate(articles, start=1):
        print(f"Processing Article {i}: {article['title']}")

        summary = summarize_article(
            article["title"],
            article["content"]
        )

        summaries.append({
            "title": article["title"],
            "url": article["url"],
            "summary": summary
        })

    return summaries