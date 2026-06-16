import os
from google import genai
from dotenv import load_dotenv

load_dotenv("backend/.env")
api_key = os.getenv("GOOGLE_API_KEY")

client = genai.Client(api_key=api_key)

print("Listing available models using new SDK:")
try:
    for model in client.models.list():
        print(f"Model Name: {model.name}, Supported Actions: {model.supported_actions}")
except Exception as e:
    print(f"Error: {e}")
