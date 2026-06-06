from fastapi import APIRouter
from database import books_collection

router = APIRouter()


@router.get("/search")
def search_books(query: str):

    books = books_collection.find(
        {
            "title": {
                "$regex": query,
                "$options": "i"
            }
        },
        {
            "_id": 0
        }
    ).limit(20)

    return list(books)