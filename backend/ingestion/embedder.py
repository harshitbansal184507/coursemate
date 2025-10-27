from sentence_transformers import SentenceTransformer
import numpy as np

# Load once globally (cached)
_model = None

def get_embedder():
    global _model
    if _model is None:
        # ✅ Compact + very good model for RAG
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model

def embed_chunks(chunks, model):
    texts = [c["text"] for c in chunks]
    embeddings = model.encode(texts, convert_to_numpy=True, normalize_embeddings=True)
    return embeddings

def embed_query(question: str, model):
    embedding = model.encode([question], convert_to_numpy=True, normalize_embeddings=True)
    return embedding  # shape (1, dim)
