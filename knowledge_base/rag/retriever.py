from pathlib import Path
import time

import chromadb
from sentence_transformers import SentenceTransformer


# =========================================================
# PROJECT CONFIGURATION
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent.parent

VECTOR_DB_DIR = (
    BASE_DIR
    / "data"
    / "vector_db"
)

COLLECTION_NAME = "historical_defects_balanced"

MODEL_NAME = "all-MiniLM-L6-v2"


# =========================================================
# INITIALIZE MODEL
# =========================================================

_model = SentenceTransformer(
    MODEL_NAME
)


# =========================================================
# INITIALIZE CHROMADB
# =========================================================

_client = chromadb.PersistentClient(
    path=str(VECTOR_DB_DIR)
)


_collection = _client.get_collection(
    name=COLLECTION_NAME
)


# =========================================================
# RETRIEVE SIMILAR DEFECTS
# =========================================================

def retrieve_similar_bugs(query, top_k=5):

    if not query or not query.strip():
        return []

    total_start = time.perf_counter()

    # Generate embedding
    start = time.perf_counter()

    query_embedding = _model.encode(
        query,
        normalize_embeddings=True
    )

    print(
        f"[RAG Timing] Embedding generation: "
        f"{time.perf_counter() - start:.2f}s"
    )

    # ChromaDB search
    start = time.perf_counter()

    results = _collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=top_k
    )

    print(
        f"[RAG Timing] ChromaDB query: "
        f"{time.perf_counter() - start:.2f}s"
    )

    # Structure results
    start = time.perf_counter()

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    retrieved_bugs = []

    for rank, (document, metadata, distance) in enumerate(
        zip(documents, metadatas, distances),
        start=1
    ):

        retrieved_bugs.append({
            "rank": rank,
            "bug_id": metadata.get("bug_id"),
            "source": metadata.get("source"),
            "title": metadata.get("title"),
            "product": metadata.get("product"),
            "component": metadata.get("component"),
            "severity": metadata.get("severity"),
            "priority": metadata.get("priority"),
            "status": metadata.get("status"),
            "resolution": metadata.get("resolution"),
            "similarity": round(1 - distance, 4),
            "text": document
        })

    print(
        f"[RAG Timing] Result formatting: "
        f"{time.perf_counter() - start:.2f}s"
    )

    print(
        f"[RAG Timing] Total retrieval: "
        f"{time.perf_counter() - total_start:.2f}s"
    )

    return retrieved_bugs