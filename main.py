from fastapi import FastAPI
from src.books.routes import book_router

app = FastAPI()
print("in main :)")
app.include_router(book_router)