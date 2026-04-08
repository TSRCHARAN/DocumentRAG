import faiss
import numpy as np
import pickle
import os
import re
from services.ai_service import get_embedding

INDEX_PATH = "storage/faiss.index"
CHUNKS_PATH = "storage/chunks.pkl"

DIMENSION = 3072  # must match embedding model


# -------------------------------
# LOAD OR CREATE INDEX SAFELY
# -------------------------------
def load_index_and_chunks():
    # Load index
    if os.path.exists(INDEX_PATH):
        try:
            index = faiss.read_index(INDEX_PATH)
        except Exception:
            print("⚠️ Corrupted FAISS index. Creating new one...")
            index = faiss.IndexFlatL2(DIMENSION)
    else:
        print("⚠️ No FAISS index found. Creating new one...")
        index = faiss.IndexFlatL2(DIMENSION)

    # Load chunks
    if os.path.exists(CHUNKS_PATH):
        try:
            with open(CHUNKS_PATH, "rb") as f:
                chunks = pickle.load(f)
        except Exception:
            print("⚠️ Corrupted chunks file. Resetting...")
            chunks = []
    else:
        chunks = []

    return index, chunks


# GLOBAL STATE (safe now)
index, flat_chunks = load_index_and_chunks()


# -------------------------------
# SAVE
# -------------------------------
def save_index():
    os.makedirs("storage", exist_ok=True)
    faiss.write_index(index, INDEX_PATH)

    with open(CHUNKS_PATH, "wb") as f:
        pickle.dump(flat_chunks, f)


# -------------------------------
# SEMANTIC CHUNKING
# -------------------------------
def semantic_chunks(text):
    sentences = re.split(r'(?<=[.!?]) +', text)

    chunks = []
    current = ""

    for sentence in sentences:
        if len(current) + len(sentence) < 500:
            current += sentence + " "
        else:
            chunks.append(current.strip())
            current = sentence

    if current:
        chunks.append(current.strip())

    return chunks


# -------------------------------
# STORE DOCUMENT
# -------------------------------
def store_document(text):
    chunks = semantic_chunks(text)

    for chunk in chunks:
        emb = get_embedding(chunk)

        # 🚨 Safety check (dimension mismatch)
        if len(emb) != DIMENSION:
            raise ValueError(f"Embedding dimension mismatch: {len(emb)} != {DIMENSION}")

        index.add(np.array([emb]).astype("float32"))
        flat_chunks.append(chunk)

    save_index()


# -------------------------------
# RETRIEVE
# -------------------------------
def retrieve(query_embedding, k=5):
    if len(flat_chunks) == 0:
        return []

    if len(query_embedding) != DIMENSION:
        raise ValueError("Query embedding dimension mismatch")

    D, I = index.search(np.array([query_embedding]).astype("float32"), k)

    results = []
    for i in I[0]:
        if 0 <= i < len(flat_chunks):
            results.append(flat_chunks[i])

    return results