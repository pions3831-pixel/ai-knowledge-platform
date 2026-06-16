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
        # Verified working model name for LangChain Google GenAI 4.x
        return GoogleGenerativeAIEmbeddings(
            model="models/gemini-embedding-001", 
            google_api_key=settings.GOOGLE_API_KEY,
            task_type="retrieval_document"
        )
    else:
        raise ValueError("No API Key found for Google Embeddings")
