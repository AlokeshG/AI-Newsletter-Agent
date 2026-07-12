import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load .env
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_newsletter(summaries):
    prompt = f"""
You are a professional newsletter writer.

Using the summarized articles below, create a beautiful weekly newsletter.

Format:

# Weekly AI Newsletter

## Introduction
Write a short introduction about this week's AI news.

For each article include:

### Article Title

Summary

Why it Matters

End with:

---
Thanks for reading!
See you next week.
"""

    response = client.models.generate_content(
        model="models/gemini-3.5-flash",
        contents=prompt + "\n\n" + summaries
    )

    return response.text


if __name__ == "__main__":
    sample_summary = """
## Article 1

Title: OpenAI launches new AI Agent

Summary:
- OpenAI released a new autonomous AI agent.
- It can browse the web and write code.
- It improves task automation.

Why it Matters:
AI agents are becoming more capable.

## Article 2

Title: Google launches Gemini 3.5

Summary:
- Google introduced Gemini 3.5 Flash.
- Better reasoning and coding performance.

Why it Matters:
Competition among AI models continues to grow.
"""

    newsletter = generate_newsletter(sample_summary)

    print(newsletter)