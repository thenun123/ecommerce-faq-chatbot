"""
FastAPI Backend — E-commerce FAQ RAG Chatbot
Serves the API endpoints and the frontend static files.
"""

import utils.session
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import json
import time

from rag_engine import HybridRAGEngine
from groq_client import GroqClient
from knowledge_base import get_all_faqs, get_categories

# ── Paths ──────────────────────────────────────────────────────
FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

# ── App Setup ──────────────────────────────────────────────────
app = FastAPI(
    title="E-commerce FAQ Chatbot API",
    description="RAG-based FAQ chatbot with hybrid BM25 + semantic search",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Initialize engines ────────────────────────────────────────
print("=" * 60)
print("  E-commerce FAQ Chatbot — Starting up...")
print("=" * 60)

rag_engine = HybridRAGEngine()
groq_client = GroqClient()

print("=" * 60)
print("  ✅ All systems ready!")
print("=" * 60)


# ── Request/Response Models ───────────────────────────────────
class ChatRequest(BaseModel):
    query: str
    chat_history: list[dict] | None = None
    top_k: int = 3


class SearchRequest(BaseModel):
    query: str
    top_k: int = 5


# ── API Endpoints ─────────────────────────────────────────────

@app.get("/")
def root():
    """Serve the frontend index.html."""
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "tfidf_features": rag_engine.tfidf_matrix.shape[1] if rag_engine.tfidf_matrix is not None else 0,
        "total_chunks": rag_engine.total_chunks,
    }


@app.post("/chat")
def chat(request: ChatRequest):
    """
    Main chat endpoint — retrieves relevant FAQs and generates a response.
    """
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    start_time = time.time()
    
    # Step 1: Hybrid retrieval
    context, sources = rag_engine.get_context_for_llm(request.query, top_k=request.top_k)
    retrieval_time = time.time() - start_time
    
    # Step 2: LLM generation
    gen_start = time.time()
    response = groq_client.generate_response(
        query=request.query,
        context=context,
        chat_history=request.chat_history
    )
    generation_time = time.time() - gen_start
    
    total_time = time.time() - start_time
    
    return {
        "response": response,
        "sources": sources,
        "metadata": {
            "retrieval_time_ms": round(retrieval_time * 1000, 2),
            "generation_time_ms": round(generation_time * 1000, 2),
            "total_time_ms": round(total_time * 1000, 2),
            "model": groq_client.model,
            "top_k": request.top_k,
        }
    }


@app.post("/chat/stream")
def chat_stream(request: ChatRequest):
    """
    Streaming chat endpoint — returns SSE stream.
    """
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    # Step 1: Hybrid retrieval
    context, sources = rag_engine.get_context_for_llm(request.query, top_k=request.top_k)
    
    def event_stream():
        # Send sources first
        yield f"data: {json.dumps({'type': 'sources', 'sources': sources})}\n\n"
        
        # Stream the response
        for chunk in groq_client.generate_response_stream(
            query=request.query,
            context=context,
            chat_history=request.chat_history
        ):
            yield f"data: {json.dumps({'type': 'token', 'content': chunk})}\n\n"
        
        # Send done signal
        yield f"data: {json.dumps({'type': 'done'})}\n\n"
    
    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        }
    )


@app.post("/search")
def search(request: SearchRequest):
    """
    Search-only endpoint — returns hybrid search results without LLM generation.
    """
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    start_time = time.time()
    results = rag_engine.hybrid_search(request.query, top_k=request.top_k)
    search_time = time.time() - start_time
    
    return {
        "results": results,
        "metadata": {
            "search_time_ms": round(search_time * 1000, 2),
            "total_results": len(results),
        }
    }


@app.get("/faqs")
def get_faqs():
    """Return all FAQs (for browsing)."""
    return {"faqs": get_all_faqs()}


@app.get("/categories")
def get_cats():
    """Return available FAQ categories."""
    return {"categories": get_categories()}


# ── Serve Frontend Static Files (MUST be last) ────────────────
# This catches all remaining paths and serves them as static files
app.mount("/", StaticFiles(directory=str(FRONTEND_DIR)), name="frontend")
