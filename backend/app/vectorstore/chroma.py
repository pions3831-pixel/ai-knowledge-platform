import chromadb
from app.core.config import settings
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma

def get_vectorstore(embeddings):
    return Chroma(
        persist_directory=settings.CHROMA_PERSIST_DIRECTORY,
        embedding_function=embeddings,
        collection_name="rag_collection"
    )

def get_embeddings():
    if settings.GOOGLE_API_KEY:
        return GoogleGenerativeAIEmbeddings(model="models/embedding-001", google_api_key=settings.GOOGLE_API_KEY)
    else:
        raise ValueError("No API Key found for Google Embeddings")
