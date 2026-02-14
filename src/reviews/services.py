from sqlalchemy.ext.asyncio.session import AsyncSession
from src.reviews.schemas import CreateReviewsModel
from src.db.models import ReviewsModel
from src.users.services import UserServices
from src.books.services import Services
from fastapi.exceptions import HTTPException
from fastapi import status

user_service = UserServices()
book_service = Services()

class ReviewServices:
    async def create_review(self, user, book_id, review_data:CreateReviewsModel, session:AsyncSession):
        book = await book_service.get_book_byid(session, book_id)
        print("fetched book for review", book)
        if not book:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found, so cannot be reviewd!")
        
        print("user",user['user'])
        fetcheduser = await user_service.is_existing_user(user["user"]["email"], session)
        if not fetcheduser:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User does not exists")
        newreview = ReviewsModel(**review_data.model_dump())
        newreview.users = fetcheduser
        newreview.books = book
        print("newreview", newreview)  # it wont show user and book, as they are relationship and they will be lazily loaded
        session.add(newreview)
        await session.commit()
        await session.refresh(newreview)
        return newreview
    