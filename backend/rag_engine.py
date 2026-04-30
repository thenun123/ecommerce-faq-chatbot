"""
Hybrid RAG Engine — BM25 + TF-IDF Semantic Search
Combines sparse (BM25) and dense (TF-IDF cosine similarity) retrieval
for robust FAQ matching. No PyTorch dependency required.
"""

import numpy as np
from rank_bm25 import BM25Okapi
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from knowledge_base import get_faq_chunks
import re


class HybridRAGEngine:
    def __init__(self, bm25_weight: float = 0.4, semantic_weight: float = 0.6):
        """
        Initialize the hybrid search engine.
        
        Args:
            bm25_weight: Weight for BM25 scores in hybrid ranking
            semantic_weight: Weight for semantic/TF-IDF scores in hybrid ranking
        """
        self.bm25_weight = bm25_weight
        self.semantic_weight = semantic_weight
        self.chunks = []
        self.bm25 = None
        self.tfidf_vectorizer = None
        self.tfidf_matrix = None
        
        print("[RAG] Initializing hybrid search engine...")
        
        # Build indices on init
        self._build_indices()
    
    def _tokenize(self, text: str) -> list[str]:
        """Simple tokenizer for BM25."""
        text = text.lower()
        text = re.sub(r'[^\w\s]', ' ', text)
        tokens = text.split()
        # Remove very short tokens
        return [t for t in tokens if len(t) > 1]
    
    def _build_indices(self):
        """Build both BM25 and TF-IDF indices from the knowledge base."""
        self.chunks = get_faq_chunks()
        
        if not self.chunks:
            print("[RAG] WARNING: No chunks found in knowledge base!")
            return
        
        print(f"[RAG] Building indices for {len(self.chunks)} chunks...")
        
        # --- BM25 Index ---
        tokenized_corpus = [self._tokenize(chunk["text"]) for chunk in self.chunks]
        self.bm25 = BM25Okapi(tokenized_corpus)
        print("[RAG] ✅ BM25 index built.")
        
        # --- TF-IDF Semantic Index ---
        texts = [chunk["text"] for chunk in self.chunks]
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=5000,
            ngram_range=(1, 2),       # Unigrams + bigrams for better semantic capture
            stop_words="english",
            sublinear_tf=True,        # Apply log normalization
            min_df=1,
        )
        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(texts)
        print(f"[RAG] ✅ TF-IDF index built. Shape: {self.tfidf_matrix.shape}")
    
    @property
    def total_chunks(self):
        return len(self.chunks)
    
    def _bm25_search(self, query: str, top_k: int = 10) -> list[tuple[int, float]]:
        """
        BM25 sparse retrieval.
        Returns list of (chunk_index, score) tuples.
        """
        tokenized_query = self._tokenize(query)
        scores = self.bm25.get_scores(tokenized_query)
        
        # Get top-k indices
        top_indices = np.argsort(scores)[::-1][:top_k]
        results = [(int(idx), float(scores[idx])) for idx in top_indices if scores[idx] > 0]
        return results
    
    def _semantic_search(self, query: str, top_k: int = 10) -> list[tuple[int, float]]:
        """
        TF-IDF + Cosine Similarity semantic retrieval.
        Returns list of (chunk_index, score) tuples.
        """
        query_vec = self.tfidf_vectorizer.transform([query])
        similarities = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        
        top_indices = np.argsort(similarities)[::-1][:top_k]
        results = [(int(idx), float(similarities[idx])) for idx in top_indices if similarities[idx] > 0]
        return results
    
    def _normalize_scores(self, scores: list[float]) -> list[float]:
        """Min-max normalize scores to [0, 1]."""
        if not scores:
            return scores
        min_s = min(scores)
        max_s = max(scores)
        if max_s == min_s:
            return [1.0] * len(scores)
        return [(s - min_s) / (max_s - min_s) for s in scores]
    
    def hybrid_search(self, query: str, top_k: int = 5) -> list[dict]:
        """
        Perform hybrid search combining BM25 and TF-IDF semantic scores.
        
        Args:
            query: User's question
            top_k: Number of results to return
            
        Returns:
            List of dicts with chunk data and scores
        """
        # Get results from both methods (fetch more candidates than needed)
        candidates_k = min(top_k * 3, len(self.chunks))
        bm25_results = self._bm25_search(query, top_k=candidates_k)
        semantic_results = self._semantic_search(query, top_k=candidates_k)
        
        # Collect all unique candidate indices
        all_indices = set()
        bm25_scores = {}
        semantic_scores = {}
        
        for idx, score in bm25_results:
            all_indices.add(idx)
            bm25_scores[idx] = score
        
        for idx, score in semantic_results:
            all_indices.add(idx)
            semantic_scores[idx] = score
        
        # Normalize scores
        if bm25_scores:
            bm25_vals = list(bm25_scores.values())
            bm25_norm = self._normalize_scores(bm25_vals)
            bm25_keys = list(bm25_scores.keys())
            bm25_scores = {bm25_keys[i]: bm25_norm[i] for i in range(len(bm25_keys))}
        
        if semantic_scores:
            sem_vals = list(semantic_scores.values())
            sem_norm = self._normalize_scores(sem_vals)
            sem_keys = list(semantic_scores.keys())
            semantic_scores = {sem_keys[i]: sem_norm[i] for i in range(len(sem_keys))}
        
        # Compute hybrid scores
        hybrid_results = []
        for idx in all_indices:
            bm25_s = bm25_scores.get(idx, 0.0)
            semantic_s = semantic_scores.get(idx, 0.0)
            hybrid_score = (self.bm25_weight * bm25_s) + (self.semantic_weight * semantic_s)
            
            chunk = self.chunks[idx]
            hybrid_results.append({
                "id": chunk["id"],
                "category": chunk["category"],
                "question": chunk["question"],
                "answer": chunk["answer"],
                "text": chunk["text"],
                "bm25_score": round(bm25_s, 4),
                "semantic_score": round(semantic_s, 4),
                "hybrid_score": round(hybrid_score, 4),
            })
        
        # Sort by hybrid score descending
        hybrid_results.sort(key=lambda x: x["hybrid_score"], reverse=True)
        
        return hybrid_results[:top_k]
    
    def get_context_for_llm(self, query: str, top_k: int = 3) -> tuple[str, list[dict]]:
        """
        Get formatted context string for the LLM prompt.
        
        Returns:
            Tuple of (context_string, source_documents)
        """
        results = self.hybrid_search(query, top_k=top_k)
        
        if not results:
            return "No relevant FAQ entries found.", []
        
        context_parts = []
        sources = []
        
        for i, result in enumerate(results, 1):
            context_parts.append(
                f"[Source {i}] (Category: {result['category']}, Relevance: {result['hybrid_score']:.2f})\n"
                f"Q: {result['question']}\n"
                f"A: {result['answer']}"
            )
            sources.append({
                "id": result["id"],
                "category": result["category"],
                "question": result["question"],
                "bm25_score": result["bm25_score"],
                "semantic_score": result["semantic_score"],
                "hybrid_score": result["hybrid_score"],
            })
        
        context_string = "\n\n---\n\n".join(context_parts)
        return context_string, sources
