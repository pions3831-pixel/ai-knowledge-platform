# ADR 001: Parent-Child Chunking Strategy

## Status
Proposed

## Context
Standard RAG often faces a trade-off: small chunks are better for semantic retrieval (less noise), but large chunks provide better context for LLM generation. 

## Decision
We will implement a **Parent-Child Retrieval** strategy. 
1. Documents are split into "Parent" chunks (e.g., 2000 tokens) and "Child" chunks (e.g., 400 tokens).
2. Only Child chunks are embedded and indexed in the vector store.
3. Upon retrieval, we fetch the Top-K Child chunks but then resolve and feed the corresponding Parent chunks to the LLM.

## Consequences
- **Pros:** Improved retrieval precision + superior generation context.
- **Cons:** Slightly higher storage requirements (storing both chunk levels).
- **Implementation:** Will use LangChain's `ParentDocumentRetriever`.
