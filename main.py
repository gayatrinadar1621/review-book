from fastapi import FastAPI
from src.books.routes import book_router
from src.users.routes import user_router
from src.reviews.routes import reviews_router

app = FastAPI()
print("in main :)")
app.include_router(book_router)
app.include_router(user_router)
app.include_router(reviews_router)