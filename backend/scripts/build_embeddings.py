import faiss
import numpy as np
import pickle
import os
from pymongo import MongoClient
from sentence_transformers import SentenceTransformer

# ---------------- CONFIG ----------------
MAX_TO_PROCESS = 50000
CHECKPOINT_FILE = "data/processed_ids.pkl"
INDEX_FILE = "data/books.index"
ID_FILE = "data/book_ids.pkl"

DIM = 384

# ---------------- SETUP ----------------
client = MongoClient("mongodb://localhost:27017")
db = client["book_recommender"]
books = db["books"]

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# ---------------- LOAD CHECKPOINT ----------------
if os.path.exists(CHECKPOINT_FILE):
    with open(CHECKPOINT_FILE, "rb") as f:
        processed_ids = set(pickle.load(f))
else:
    processed_ids = set()

# ---------------- LOAD FAISS INDEX ----------------
if os.path.exists(INDEX_FILE):
    index = faiss.read_index(INDEX_FILE)
else:
    index = faiss.IndexFlatIP(DIM)

# ---------------- LOAD ID MAP ----------------
if os.path.exists(ID_FILE):
    with open(ID_FILE, "rb") as f:
        book_ids = pickle.load(f)
else:
    book_ids = []

# ---------------- PROCESS ----------------
cursor = books.find({}, {"title": 1, "description": 1, "book_id": 1, "_id": 0})

count = 0

for book in cursor:

    if count >= MAX_TO_PROCESS:
        break

    book_id = book["book_id"]

    # SKIP already done
    if book_id in processed_ids:
        continue

    text = f"{book.get('title','')} {book.get('description','')}"

    vector = model.encode(text).astype("float32")

    # normalize for cosine similarity
    faiss.normalize_L2(vector.reshape(1, -1))

    index.add(vector.reshape(1, -1))

    book_ids.append(book_id)
    processed_ids.add(book_id)

    count += 1

    if count % 1000 == 0:
        print(f"Processed {count}")

# ---------------- SAVE EVERYTHING ----------------
faiss.write_index(index, INDEX_FILE)

with open(ID_FILE, "wb") as f:
    pickle.dump(book_ids, f)

with open(CHECKPOINT_FILE, "wb") as f:
    pickle.dump(list(processed_ids), f)

print(f"Done. Added {count} new vectors.")