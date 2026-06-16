from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.rag.engine import RAGEngine
from app.ingestion.pipeline import IngestionPipeline

router = APIRouter()

# Shared Pipeline (In-memory for this example)
pipeline = IngestionPipeline()
engine = RAGEngine(pipeline)

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    answer: str
    source_documents: list

@router.post("/query", response_model=QueryResponse)
async def chat_query(request: QueryRequest):
    try:
        result = engine.query(request.query)
        sources = [
            {"content": doc.page_content, "metadata": doc.metadata}
            for doc in result["context"]
        ]
        return QueryResponse(answer=result["answer"], source_documents=sources)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
