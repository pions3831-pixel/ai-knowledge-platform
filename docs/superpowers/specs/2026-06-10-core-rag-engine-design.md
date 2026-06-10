# Design Document: AI Knowledge Platform (Phase 1)

**Topic:** Enterprise-Grade Core RAG Engine  
**Date:** 2026-06-10  
**Status:** Draft / Pending Review

## 1. Executive Summary
This design defines the "brain" of the AI Knowledge Platform. It focuses on high-precision retrieval using a Parent-Child strategy, production-grade observability (structured logging, metrics), and an evaluation framework to ensure answer quality.

## 2. Architecture Overview
[View Visual Architecture](http://localhost:63668/architecture_v2.html)

### Key Components
- **FastAPI Layer:** Dependency injection, request IDs, and centralized exception handling.
- **Ingestion Pipeline:** Recursive chunking with Parent-Child mapping.
- **RAG Engine:** ChromaDB for child vector storage, persistent metadata storage for parents.
- **Observability:** `structlog` for JSON logging, custom middleware for processing duration.
- **Evaluation:** Hooks for context relevance and faithfulness scoring.

## 3. Data Design
### Metadata Schema
Extended for enterprise tracking:
- `doc_id` (UUID): Unique document identifier.
- `title` (String): Document title.
- `document_type` (Enum): PDF, TXT, MD.
- `author` (String): If available.
- `version` (String): Internal versioning.
- `tags` (List): Custom categorization.
- `ingestion_timestamp` (ISO8601).
- `content_hash` (SHA256): For deduplication.

## 4. API Specification
### Key Endpoints
- `POST /chat/query`: Returns structured answer with `request_id`, `retrieval_time_ms`, and `generation_time_ms`.
- `POST /documents/upload`: Multi-part upload with automatic pipeline trigger.
- `GET /metrics`: Returns system-level RAG performance metrics.

## 5. Evaluation Framework
- **Retrieval Score:** Tracking vector similarity scores.
- **Precision@K:** Evaluating if the correct document is in the top-K.
- **Hallucination Detection:** Comparison of answer snippets against retrieved parent chunks.

## 6. Future Compatibility (Phase 2)
- Interface-based repositories for easy swapping of ChromaDB with PostgreSQL + pgvector.
- Middleware hooks for JWT authentication and RBAC.

## 7. Portfolio Value
This implementation demonstrates staff-level engineering through:
- **Scalability:** Optimized retrieval strategies.
- **Reliability:** Comprehensive observability and error handling.
- **Scientific Rigor:** Integrated evaluation metrics.
