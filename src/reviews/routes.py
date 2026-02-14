from fastapi import APIRouter, Depends, status
from fastapi.exceptions import HTTPException
from src.reviews.schemas import CreateReviewsModel
from sqlalchemy.ext.asyncio.session import AsyncSession
from src.db.main import get_session
from src.reviews.services import ReviewServices
from src.users.dependencies import required_role

reviews_router = APIRouter(prefix="/review")
review_service = ReviewServices()

@reviews_router.post("/create/{book_id}", status_code=status.HTTP_201_CREATED)
async def create_review(
    book_id:str, review_data:CreateReviewsModel, session:AsyncSession=Depends(get_session), user=Depends(required_role(["USER"]))
):
    print("book_id", book_id)
    print("review_data", review_data)
    print("user ==>", user)
    review = await review_service.create_review(user, book_id, review_data, session)
    print("review final ==>", review)
    return review


