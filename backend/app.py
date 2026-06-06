from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.books import router as books_router
from routes.recommend import router as recommend_router

app = FastAPI(
    title="Book Recommendation API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(
    books_router,
    prefix="/books",
    tags=["Books"]
)

app.include_router(
    recommend_router,
    prefix="/recommend",
    tags=["Recommendations"]
)


@app.get("/")
def root():
    return {
        "message":
        "Book Recommendation API Running"
    }