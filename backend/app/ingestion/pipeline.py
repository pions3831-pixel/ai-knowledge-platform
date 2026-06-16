from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_classic.retrievers import ParentDocumentRetriever
from langchain_core.stores import InMemoryStore
from app.core.config import settings
from app.vectorstore.chroma import get_vectorstore, get_embeddings
import uuid

class IngestionPipeline:
    def __init__(self):
        self.embeddings = get_embeddings()
        self.vectorstore = get_vectorstore(self.embeddings)
        
        # Parent-Child Retrieval Strategy
        # Child chunks for vector search, Parent chunks for context
        self.parent_splitter = RecursiveCharacterTextSplitter(chunk_size=settings.PARENT_CHUNK_SIZE)
        self.child_splitter = RecursiveCharacterTextSplitter(chunk_size=settings.CHILD_CHUNK_SIZE)
        
        # This store will hold the actual parent documents (persistent in real apps, memory for now)
        self.store = InMemoryStore()
        
        self.retriever = ParentDocumentRetriever(
            vectorstore=self.vectorstore,
            docstore=self.store,
            child_splitter=self.child_splitter,
            parent_splitter=self.parent_splitter,
        )

    def ingest_documents(self, documents):
        # Assign unique IDs to docs for tracking
        for doc in documents:
            if "doc_id" not in doc.metadata:
                doc.metadata["doc_id"] = str(uuid.uuid4())
        
        self.retriever.add_documents(documents, ids=None)
        return len(documents)

    def get_retriever(self):
        return self.retriever
