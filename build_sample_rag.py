import csv
import chromadb
from pathlib import Path
from sentence_transformers import SentenceTransformer

BASE = Path(__file__).resolve().parent
CSV_FILE = BASE / "data" / "historical" / "sample_historical_bugs.csv"
DB_DIR = BASE / "data" / "vector_db"

MODEL_NAME = "all-MiniLM-L6-v2"
COLLECTION = "historical_defects_balanced"

print("Loading sample dataset...")
with open(CSV_FILE, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

if not rows:
    raise ValueError("Sample dataset is empty.")

documents = []
metadatas = []
ids = []

for row in rows:
    text = (
        f"Title: {row['title']}. "
        f"Description: {row['description']}. "
        f"Component: {row['component']}. "
        f"Severity: {row['severity']}. "
        f"Status: {row['status']}. "
        f"Resolution: {row['resolution']}."
    )

    documents.append(text)
    ids.append(row["bug_id"])
    metadatas.append({
        "bug_id": row["bug_id"],
        "source": row["source"],
        "title": row["title"],
        "product": row["source"],
        "component": row["component"],
        "severity": row["severity"],
        "priority": "Unknown",
        "status": row["status"],
        "resolution": row["resolution"]
    })

print("Loading embedding model...")
model = SentenceTransformer(MODEL_NAME)
embeddings = model.encode(
    documents,
    normalize_embeddings=True
).tolist()

client = chromadb.PersistentClient(path=str(DB_DIR))

existing = client.list_collections()
if any(c.name == COLLECTION for c in existing):
    client.delete_collection(COLLECTION)

collection = client.create_collection(
    name=COLLECTION,
    metadata={
        "description": "Temporary sample defect knowledge base",
        "embedding_model": MODEL_NAME
    },
    configuration={"hnsw": {"space": "cosine"}}
)

collection.add(
    ids=ids,
    documents=documents,
    embeddings=embeddings,
    metadatas=metadatas
)

print("\nDatabase created successfully.")
print("Collection:", COLLECTION)
print("Vectors:", collection.count())
