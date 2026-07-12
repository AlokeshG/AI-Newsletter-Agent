import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def review_newsletter(newsletter):

    prompt = f"""
Review this newsletter.

Check

Grammar

Readability

Duplicate Information

Missing Points

If possible improve it.

Newsletter:

{newsletter}
"""

    response = client.models.generate_content(
        model="models/gemini-3.5-flash",
        contents=prompt
    )

    return response.text