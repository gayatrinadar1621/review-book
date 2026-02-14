from sqlmodel import SQLModel, Field, Column, UniqueConstraint, Relationship
import sqlalchemy.dialects.postgresql as pg
from datetime import datetime
from typing import List

class BooksModel(SQLModel, table=True):
    # define name of the table
    __tablename__ = "books"
    __table_args__ = (
        UniqueConstraint(
            "normalized_title",
            "normalized_author",
            name="uq_book_title_author"
        ),
    )

    book_id : int | None = Field(default=None, primary_key=True)
    title : str
    author : str
    pages : int
    normalized_title : str = Field(index=True)
    normalized_author : str = Field(index=True)
    created_at : datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    updated_at : datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))

    reviews : List["ReviewsModel"] = Relationship(back_populates="books", sa_relationship_kwargs={"lazy": "selectin"}) 
    # "ReviewsModel" is in quotes as that class is defined after this class, so we put quotes, which tells python T"his is a type that will be defined later. Don’t evaluate it now.” This is called a Forward Reference.


class UsersModel(SQLModel, table=True):
    __tablename__ = "users"

    user_id : int | None = Field(default=None, primary_key=True)
    email : str
    password : str
    role : str = Field(default="USER")
    created_at : datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    updated_at : datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))

    reviews : List["ReviewsModel"] = Relationship(back_populates="users", sa_relationship_kwargs={"lazy": "selectin"}) 


class ReviewsModel(SQLModel, table=True):
    __tablename__ = "reviews"

    review_id : int | None = Field(default=None, primary_key=True)
    comments : str
    rating : int = Field(ge=1, le=5)
    user_id : int = Field(foreign_key="users.user_id")
    book_id : int = Field(foreign_key="books.book_id")
    created_at : datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    updated_at : datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))

    users: UsersModel = Relationship(back_populates="reviews")
    books : BooksModel = Relationship(back_populates="reviews", sa_relationship_kwargs={"lazy": "selectin"})