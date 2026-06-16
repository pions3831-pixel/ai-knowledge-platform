from fastapi import APIRouter, UploadFile, File, HTTPException
from app.core.config import settings
from app.services.document_service import DocumentService
from app.api.endpoints.chat import pipeline # Reuse the same pipeline
from app.core.logging import logger
import uuid
import time

router = APIRouter()

# Simple in-memory storage for hashes to prevent duplicates
processed_hashes = set()

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    start_time = time.time()
    
    # 1. Validation: File Type
    extension = file.filename.split(".")[-1].lower()
    if extension not in settings.ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=415, detail=f"File type {extension} not allowed")

    # 2. Validation: Empty File / Size
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="File is empty")
    
    if len(content) > settings.MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File too large")

    # 3. Duplicate Detection (SHA256)
    content_hash = DocumentService.calculate_hash(content)
    if content_hash in processed_hashes:
        raise HTTPException(status_code=400, detail="Document already indexed (duplicate hash)")

    logger.info("upload_started", filename=file.filename, size=len(content))

    try:
        # 4. Text Extraction
        text = DocumentService.extract_text(content, file.filename)
        
        # 5. Pipeline Ingestion
        doc_id = str(uuid.uuid4())
        docs = DocumentService.create_langchain_docs(text, file.filename, content_hash, doc_id)
        
        # This triggers: Parent/Child chunking + Embedding + ChromaDB Indexing
        pipeline.ingest_documents(docs)
        
        processed_hashes.add(content_hash)
        
        duration = time.time() - start_time
        logger.info(
            "upload_complete", 
            filename=file.filename, 
            doc_id=doc_id, 
            duration_ms=round(duration * 1000, 2)
        )

        return {
            "document_id": doc_id,
            "filename": file.filename,
            "status": "indexed",
            "chunks_created": 1 # Since it's a single parent doc added to the retriever
        }

    except Exception as e:
        logger.error("upload_failed", filename=file.filename, error=str(e))
        raise HTTPException(status_code=500, detail=str(e))
