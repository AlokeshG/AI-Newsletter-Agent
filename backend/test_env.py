import os
from dotenv import load_dotenv
from pathlib import Path

# Explicitly load the .env file
env_path = Path(__file__).parent / ".env"
loaded = load_dotenv(dotenv_path=env_path)

print("Loaded:", loaded)
print("Env Path:", env_path)
print("Gemini Key:", os.getenv("GEMINI_API_KEY"))
print("Tavily Key:", os.getenv("TAVILY_API_KEY"))