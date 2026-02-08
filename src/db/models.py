from sqlmodel import SQLModel, Field, Column, UniqueConstraint
import sqlalchemy.dialects.postgresql as pg
from datetime import datetime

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





