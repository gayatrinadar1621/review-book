from fastapi import status
from fastapi.exceptions import HTTPException
from sqlalchemy.ext.asyncio.session import AsyncSession
from src.books.schemas import CreateBookModel
from src.db.models import BooksModel
from sqlalchemy.exc import IntegrityError
from sqlmodel import select

class Services:
    # handle creation of book
    async def create_book(self, book_data:CreateBookModel, session:AsyncSession):
        # convert to dict and map it with fields present in BooksModel
        new_book = BooksModel(**book_data.model_dump())
        new_book.normalized_title = book_data.title.lower()
        new_book.normalized_author = book_data.author.lower()
        print("received book details from request after processing -->", new_book)
        try:
            session.add(new_book)
            await session.commit()
            await session.refresh(new_book)
            print("received book details from request after storing db -->", new_book)
            return new_book
        except IntegrityError:
            await session.rollback()
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Book with same title and author already exists!")
        except Exception as e:
            await session.rollback()
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="SOmething went wrong while saving book!")
    
    # handle fetching all books
    async def get_books(self, session:AsyncSession):
        statement = select(BooksModel)
        allbooks = await session.execute(statement)
        print("allbooks ===>", allbooks)
        return allbooks.scalars().all()
    
    async def get_book_byid(self, session:AsyncSession, book_id:str):
        book_id = int(book_id)
        book = await session.get(BooksModel, book_id)
        if not book:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book does not exist!")
        print("book", book)
        return book


        