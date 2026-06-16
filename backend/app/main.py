from fastapi import FastAPI
from app.core.config import settings
from app.core.logging import setup_logging, logging_middleware
from starlette.middleware.base import BaseHTTPMiddleware
from app.api.endpoints import chat, documents

# Setup structured logging
setup_logging()

app = FastAPI(title=settings.PROJECT_NAME)

# Add logging middleware
app.add_middleware(BaseHTTPMiddleware, dispatch=logging_middleware)

# Include routers
app.include_router(chat.router, prefix=settings.API_V1_STR + "/chat", tags=["chat"])
app.include_router(documents.router, prefix=settings.API_V1_STR + "/documents", tags=["documents"])

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.get("/")
async def root():
    return {"message": f"Welcome to {settings.PROJECT_NAME}", "docs": "/docs"}
