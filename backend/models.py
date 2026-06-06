from pydantic import BaseModel
from typing import List


class RecommendationRequest(BaseModel):
    liked: List[str]
    disliked: List[str]


class BookResponse(BaseModel):
    title: str
    author: str
    description: str
    genres: List[str]