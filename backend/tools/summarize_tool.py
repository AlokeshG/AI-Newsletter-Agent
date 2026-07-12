import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load .env
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def summarize_article(all_articles):
    prompt = f"""
You are an AI News Editor.

Read all the news articles below.

For each article provide:

- Title
- 3-4 bullet point summary
- Why it matters (1 line)

Return everything in Markdown format.

Articles:

{all_articles}
"""

    response = client.models.generate_content(
        model="models/gemini-3.5-flash",
        contents=prompt
    )

    return response.text


if __name__ == "__main__":

    all_articles = """
Article 1

Title:
OpenAI launches a new AI Agent

Content:
OpenAI introduced a new AI agent capable of autonomous task execution.
It can browse the web, write code, and automate workflows.


Article 2

Title:
Google releases Gemini 3.5

Content:
Google announced Gemini 3.5 Flash with improved reasoning,
lower latency and better coding capabilities.
"""

    summary = summarize_article(all_articles)

    print(summary)