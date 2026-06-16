import hashlib
import io
from datetime import datetime
from typing import List
from pypdf import PdfReader
from langchain_core.documents import Document
from app.core.config import settings
from app.core.logging import logger

class DocumentService:
    @staticmethod
    def calculate_hash(content: bytes) -> str:
        return hashlib.sha256(content).hexdigest()

    @staticmethod
    def extract_text(content: bytes, filename: str) -> str:
        extension = filename.split(".")[-1].lower()
        
        if extension == "pdf":
            reader = PdfReader(io.BytesIO(content))
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
        elif extension in ["txt", "md"]:
            return content.decode("utf-8", errors="ignore")
        else:
            raise ValueError(f"Unsupported file type: {extension}")

    @staticmethod
    def create_langchain_docs(text: str, filename: str, content_hash: str, doc_id: str) -> List[Document]:
        # Simple cleaning
        text = text.replace("\x00", "") # Remove null bytes
        
        return [
            Document(
                page_content=text,
                metadata={
                    "doc_id": doc_id,
                    "filename": filename,
                    "content_hash": content_hash,
                    "upload_timestamp": datetime.utcnow().isoformat(),
                }
            )
        ]
