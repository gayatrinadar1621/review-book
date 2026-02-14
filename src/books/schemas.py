from pydantic import BaseModel, field_validator

class CreateBookModel(BaseModel):
    title : str
    author : str
    pages : int

    @field_validator("title", "author")
    @classmethod
    def not_empty(cls, value:str):
        if not value or not value.strip():
            raise ValueError("Fields cannot be empty")
        return value.strip()
    
    @field_validator("pages")
    @classmethod
    def page_validation(cls, value:int):
        if value <= 0:
            raise ValueError("Pages must be greater than 0")
        return value
    
class BookResponse(BaseModel):
    title : str
    author : str
    pages : int
