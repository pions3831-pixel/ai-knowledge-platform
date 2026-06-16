import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv("backend/.env")
api_key = os.getenv("GOOGLE_API_KEY")

models_to_test = [
    "models/gemini-embedding-001",
    "models/gemini-embedding-2",
    "gemini-embedding-001",
    "gemini-embedding-2"
]

for model in models_to_test:
    print(f"\nTesting model: {model}")
    try:
        embeddings = GoogleGenerativeAIEmbeddings(
            model=model, 
            google_api_key=api_key,
            task_type="retrieval_document"
        )
        vector = embeddings.embed_query("test query")
        print(f"✅ Success with {model}")
        break
    except Exception as e:
        print(f"❌ Failed with {model}: {e}")
