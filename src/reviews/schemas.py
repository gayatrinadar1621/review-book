from pydantic import BaseModel, Field
from src.books.schemas import BookResponse

class CreateReviewsModel(BaseModel):
    comments : str
    rating : int = Field(ge=1, le=5)

class ReviewResponse(BaseModel):
    comments : str
    rating : int
    books: BookResponse
