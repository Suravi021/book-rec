# services/recommendation.py

import pickle

import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

from database import books_collection

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

index = faiss.read_index(
    "data/books.index"
)

with open(
    "data/book_ids.pkl",
    "rb"
) as f:
    book_ids = pickle.load(f)


def build_user_vector(
    liked,
    disliked
):
    liked_vecs = []

    for title in liked:
        liked_vecs.append(
            model.encode(title)
        )

    disliked_vecs = []

    for title in disliked:
        disliked_vecs.append(
            model.encode(title)
        )

    liked_mean = (
        np.mean(
            liked_vecs,
            axis=0
        )
        if liked_vecs
        else 0
    )

    disliked_mean = (
        np.mean(
            disliked_vecs,
            axis=0
        )
        if disliked_vecs
        else 0
    )

    return liked_mean - disliked_mean
    
def recommend_books(
    liked,
    disliked,
    k=20
):
    user_vector = build_user_vector(
        liked,
        disliked
    )

    user_vector = np.array(
        [user_vector],
        dtype=np.float32
    )

    faiss.normalize_L2(
        user_vector
    )

    scores, indices = index.search(
        user_vector,
        k
    )

    results = []

    for idx in indices[0]:

        book_id = book_ids[idx]

        book = books_collection.find_one(
            {"book_id": book_id},
            {"_id": 0}
        )

        if book:
            results.append(book)

    return results