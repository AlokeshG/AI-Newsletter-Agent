from agent import run_newsletter_agent

news = run_newsletter_agent(
    "Create weekly newsletter on latest AI Agent news."
)

print("\n")

for article in news:
    print("=" * 80)
    print(article["title"])
    print(article["summary"])