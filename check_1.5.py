import os
from google import genai
from dotenv import load_dotenv

load_dotenv("backend/.env")
api_key = os.getenv("GOOGLE_API_KEY")

client = genai.Client(api_key=api_key)

print("Searching for gemini-1.5 models:")
try:
    for model in client.models.list():
        if "gemini-1.5" in model.name:
            print(f"Model Name: {model.name}")
except Exception as e:
    print(f"Error: {e}")
