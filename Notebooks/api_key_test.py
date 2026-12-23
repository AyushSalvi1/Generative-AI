import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

print("API Key Loaded:", bool(os.getenv("GROQ_API_KEY")))