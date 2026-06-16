# 🚀 Enterprise Core RAG Engine

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![LangChain](https://img.shields.io/badge/LangChain-121212?style=for-the-badge&logo=chainlink)](https://python.langchain.com/)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![Python 3.13](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)](https://www.python.org/downloads/release/python-3130/)

A high-performance, production-ready Retrieval-Augmented Generation (RAG) engine designed for enterprise-grade knowledge retrieval. This project implements advanced retrieval strategies, structured observability, and scalable document processing.

---

## 🏗️ Architecture Overview

The system follows a **Clean Architecture** pattern, isolating business logic (RAG Engine) from infrastructure (ChromaDB, FastAPI).

```mermaid
graph TD
    User([User/Client]) --> API[FastAPI Layer]
    API --> Logging[Structured Logging Middleware]
    API --> Ingestion[Ingestion Pipeline]
    API --> Engine[RAG Engine]
    
    Ingestion --> Splitter[Recursive Parent-Child Splitter]
    Splitter --> Embeddings[Google Generative AI Embeddings]
    Embeddings --> VectorDB[(ChromaDB)]
    
    Engine --> Retriever[Parent Document Retriever]
    Retriever --> LLM[Gemini 1.5 Flash]
    LLM --> User
```

### 💎 Key Strategy: Parent-Child Retrieval
Unlike naive RAG, this engine decouples the **retrieval unit** from the **generation unit**:
- **Child Chunks (400 tokens):** Optimized for high-precision semantic search.
- **Parent Chunks (2000 tokens):** Provide rich context to the LLM for more accurate and hallucination-free answers.

---

## ✨ Features

- **🛡️ Enterprise Ingestion:** Supports PDF, TXT, and Markdown with SHA256 deduplication.
- **🔍 Parent-Child Retrieval:** Significantly reduces hallucinations by providing broader context than standard chunking.
- **📊 Production Observability:** Full JSON structured logging via `structlog` with request-ID tracking.
- **🚀 Optimized Performance:** Asynchronous processing with FastAPI and high-efficiency vector indexing.
- **🐳 Containerized Deployment:** One-command setup with Docker Compose.
- **✅ Metadata-Rich:** Every response includes citations and source document metadata.

---

## 🛠️ Tech Stack

- **Framework:** FastAPI
- **Orchestration:** LangChain 0.3
- **Vector Database:** ChromaDB
- **Models:** Gemini 1.5 Flash (LLM), Google Embedding-001
- **Observability:** Structlog
- **Data Integrity:** Pydantic v2, SHA256 hashing
- **Containerization:** Docker / Docker Compose

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.13+
- Google Gemini API Key

### 2. Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/enterprise-rag-engine.git
cd enterprise-rag-engine

# Create .env
cat <<EOF > backend/.env
PROJECT_NAME="Enterprise RAG Engine"
GOOGLE_API_KEY="your_api_key_here"
CHROMA_PERSIST_DIRECTORY="./chroma_db"
EOF

# Install dependencies
python3 -m venv venv
source venv/bin/activate
pip install -r backend/requirements.txt
```

### 3. Running with Docker (Recommended)
```bash
docker-compose up --build
```

---

## 📖 API Examples

### Index a Document
```bash
curl -X POST "http://localhost:8000/api/v1/documents/upload" \
     -H "accept: application/json" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@knowledge_base.pdf"
```

### Query the Engine
```bash
curl -X POST "http://localhost:8000/api/v1/chat/query" \
     -H "Content-Type: application/json" \
     -d '{
           "query": "Explain the architecture's focus on precision."
         }'
```

---

## 🖼️ Screenshots

| API Documentation (Swagger) | Chat Query Response |
|---|---|
| ![Swagger](https://via.placeholder.com/400x200?text=Swagger+API+UI) | ![Chat](https://via.placeholder.com/400x200?text=RAG+Response+with+Citations) |

---

## 🗺️ Future Roadmap

- [ ] **Hybrid Search:** Integrate BM25 for keyword-based retrieval alongside semantic search.
- [ ] **Reranking:** Implement Cohere/FlashRank reranker for top-K results.
- [ ] **Evaluation Framework:** Integrate RAGAS for automated faithfulness and relevance scoring.
- [ ] **PostgreSQL Support:** Optional migration to `pgvector` for enterprise data persistence.

---

## 📄 License
MIT License. See [LICENSE](LICENSE) for details.
