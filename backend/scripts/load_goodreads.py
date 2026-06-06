import gzip
import json

from pymongo import MongoClient

client = MongoClient(
    "mongodb://localhost:27017"
)

db = client["book_recommender"]

books_collection = db["books"]

FILE_PATH = "../data/goodreads_books.json.gz"

batch = []
seen = set()

with gzip.open(
    FILE_PATH,
    "rt",
    encoding="utf-8"
) as file:

    for line in file:

        book = json.loads(line)
        if (not book.get("description")):
            continue
        rating = book.get("average_rating")

        if not rating or float(rating) < 3.5:
            continue
        if int(book.get("ratings_count", 0)) < 50:
            continue
        desc = book.get("description", "")

        if len(desc) < 50:
            continue
        title = book.get("title")

        if not title or len(title.strip()) < 2:
            continue
        if not book.get("authors"):
            continue
        

        book_id = book.get("book_id")

        if book_id in seen:
            continue

        seen.add(book_id)

        document = {
            "book_id": book.get("book_id"),
            "title": book.get("title"),
            "description": book.get("description"),
            "authors": book.get("authors"),
            "average_rating":
                book.get("average_rating")
        }

        batch.append(document)

        if len(batch) >= 1000:

            books_collection.insert_many(
                batch
            )

            batch = []

if batch:
    books_collection.insert_many(batch)

print("Done")