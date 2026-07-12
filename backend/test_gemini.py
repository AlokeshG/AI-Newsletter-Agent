import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

key = os.getenv("GEMINI_API_KEY")

print("Loaded key starts with:", key[:12])

client = genai.Client(api_key=key)

response = client.models.generate_content(
    model="models/gemini-flash-latest",
    contents="Say only: Hello"
)

print(response.text)