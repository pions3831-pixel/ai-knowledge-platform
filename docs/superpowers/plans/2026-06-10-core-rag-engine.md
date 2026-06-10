# Core RAG Engine Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a production-grade RAG engine with parent-child retrieval, observability, and evaluation hooks.

**Architecture:** Clean architecture with FastAPI, LangChain, and ChromaDB. Parent-child retrieval strategy for high-precision context.

**Tech Stack:** Python 3.12, FastAPI, LangChain, ChromaDB, Pydantic v2, structlog.

---

### Task 1: Project Scaffolding & Environment

**Files:**
- Create: `backend/requirements.txt`
- Create: `backend/.env.example`
- Create: `backend/app/main.py`
- Create: `backend/app/core/config.py`

- [ ] **Step 1: Create requirements.txt**
```text
fastapi==0.111.0
uvicorn==0.30.1
pydantic-settings==2.3.1
langchain==0.2.1
langchain-community==0.2.1
langchain-openai==0.1.8
langchain-google-genai==1.0.5
chromadb==0.5.0
pypdf==4.2.0
structlog==24.2.0
python-multipart==0.0.9
pytest==8.2.1
httpx==0.27.0
```

- [ ] **Step 2: Create config.py with Pydantic Settings**
```python
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "Enterprise RAG Platform"
    API_V1_STR: str = "/api/v1"
    
    # AI Config
    OPENAI_API_KEY: str | None = None
    GOOGLE_API_KEY: str | None = None
    
    # Vector Store
    CHROMA_PERSIST_DIRECTORY: str = "./chroma_db"
    
    # RAG Config
    PARENT_CHUNK_SIZE: int = 2000
    CHILD_CHUNK_SIZE: int = 400
    CHUNK_OVERLAP: int = 50
    
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
```

- [ ] **Step 3: Create basic FastAPI app**
```python
from fastapi import FastAPI
from app.core.config import settings

app = FastAPI(title=settings.PROJECT_NAME)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

- [ ] **Step 4: Commit**
```bash
git add backend/
git commit -m "chore: initial project scaffolding"
```

---

### Task 2: Observability & Logging Middleware

**Files:**
- Create: `backend/app/core/logging.py`
- Modify: `backend/app/main.py`

- [ ] **Step 1: Implement Structured Logging**
- [ ] **Step 2: Add Request ID & Duration Middleware**
- [ ] **Step 3: Commit**

---

### Task 3: Vector Store & Ingestion Pipeline (Parent-Child)

**Files:**
- Create: `backend/app/vectorstore/chroma.py`
- Create: `backend/app/ingestion/pipeline.py`
- Create: `backend/app/services/document_service.py`

- [ ] **Step 1: Implement ChromaDB persistence wrapper**
- [ ] **Step 2: Implement ParentDocumentRetriever setup**
- [ ] **Step 3: Create Ingestion Pipeline for PDF/TXT/MD**
- [ ] **Step 4: Commit**

---

### Task 4: RAG Service & Chat API

**Files:**
- Create: `backend/app/rag/engine.py`
- Create: `backend/app/api/endpoints/chat.py`
- Create: `backend/app/api/endpoints/documents.py`

- [ ] **Step 1: Implement RAG Engine with citation support**
- [ ] **Step 2: Implement POST /documents/upload**
- [ ] **Step 3: Implement POST /chat/query**
- [ ] **Step 4: Commit**

---

### Task 5: Evaluation & Metrics Endpoints

**Files:**
- Create: `backend/app/services/evaluation_service.py`
- Modify: `backend/app/api/endpoints/chat.py`

- [ ] **Step 1: Implement context relevance scoring**
- [ ] **Step 2: Add metrics to chat response**
- [ ] **Step 3: Commit**

---

### Task 6: Docker & Final Integration

**Files:**
- Create: `Dockerfile`
- Create: `docker-compose.yml`
- Create: `README.md`

- [ ] **Step 1: Create Dockerfile**
- [ ] **Step 2: Create docker-compose.yml (App + ChromaDB)**
- [ ] **Step 3: Write README and API examples**
- [ ] **Step 4: Commit**
