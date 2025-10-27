import faiss
import numpy as np
import json
import os

INDEX_PATH = "data/indices/faiss_index.bin"
META_PATH  = "data/indices/metadata.json"

def build_index(embeddings: np.ndarray, chunks: list[dict]):
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)
    # persist
    faiss.write_index(index, INDEX_PATH)
    with open(META_PATH, "w", encoding="utf-8") as f:
        json.dump(chunks, f)
    return index

def load_index():
    if os.path.exists(INDEX_PATH) and os.path.exists(META_PATH):
        index = faiss.read_index(INDEX_PATH)
        with open(META_PATH, "r", encoding="utf-8") as f:
            chunks = json.load(f)
        return index, chunks
    return None, None

def retrieve_top_k(query_embedding: np.ndarray, index, chunks: list[dict], k: int =3) -> list[dict]:
    D, I = index.search(query_embedding, k)
    results = [chunks[i] for i in I[0] if i < len(chunks)]
    return results
