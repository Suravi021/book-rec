from fastapi import APIRouter
from models import RecommendationRequest
from services.recommendation import recommend_books

router = APIRouter()


@router.post("/")
def recommend(
    request: RecommendationRequest
):

    return recommend_books(
        request.liked,
        request.disliked
    )