r"""
hello_gemini.py: our very first test.

Goal: prove that our program can talk to Gemini.
If this works, every later piece of the agent can use the same connection.

Run it from the project folder with:
    .venv\Scripts\python.exe code\hello_gemini.py
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv   # reads our secret .env file
from google import genai         # Google's official Gemini library

# --- Step 1: load the secret key from the .env file -------------------------
# The .env file sits one folder above this script (in the project folder).
PROJECT_FOLDER = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_FOLDER / ".env")

api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not api_key:
    print("No key found. Open the .env file and paste your Gemini key after GEMINI_API_KEY=")
    sys.exit(1)

# --- Step 2: open a connection to Gemini ------------------------------------
client = genai.Client(api_key=api_key)

# --- Step 3: send a tiny message and print the reply ------------------------
try:
    reply = client.models.generate_content(
        model=model_name,
        contents="Say hello to a beginner who is building their first AI agent. One sentence.",
    )
    print(f"Model used: {model_name}")
    print(f"Gemini says: {reply.text}")
except Exception as error:
    print(f"Something went wrong: {error}")
    # A common cause is a model name that doesn't exist (anymore).
    # Show which models this key is allowed to use, so we can pick one.
    print("\nModels your key can use:")
    for m in client.models.list():
        if "generateContent" in (m.supported_actions or []):
            print("  ", m.name.replace("models/", ""))
