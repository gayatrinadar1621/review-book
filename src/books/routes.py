from fastapi import APIRouter, status, Depends
from sqlalchemy.ext.asyncio.session import AsyncSession
from src.db.main import get_session
from src.db.models import BooksModel
from src.books.schemas import CreateBookModel
from src.books.services import Services
book_router = APIRouter(prefix="/books")
book_service = Services()

print("before create_book endpoint")
@book_router.post("/create", status_code=status.HTTP_201_CREATED, response_model=BooksModel)
async def create_book(book_data:CreateBookModel, session:AsyncSession=Depends(get_session)):
    print("book data from request-->", book_data)
    book = await book_service.create_book(book_data, session)
    print("book created info -->", book)
    return book

@book_router.get("/fetch", status_code=status.HTTP_200_OK, response_model=list[BooksModel])
async def get_books(session:AsyncSession=Depends(get_session)):
    allbooks = await book_service.get_books(session)
    print("books from database ==>", allbooks)
    return allbooks


