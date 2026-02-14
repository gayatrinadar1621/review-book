from pydantic import BaseModel, EmailStr, field_validator, Field
import re
from datetime import datetime
from src.reviews.schemas import ReviewResponse
from typing import List

class SignUpUserModel(BaseModel):
    email : EmailStr
    password : str = Field(min_length=8)

    @field_validator("password")
    @classmethod
    def validate_password(cls, value:str):
        if not value.strip():
            raise ValueError("Password cannot be empty")
        if not re.search(r"[A-Z]", value):
            raise ValueError("Password should contain atleast one uppercase letter")
        if not re.search(r"[a-z]", value):
            raise ValueError("Password should contain atleast one lowercase letter")
        if not re.search(r"[0-9]", value):
            raise ValueError("Password should contain atleast one digit")
        return value

class LoginModel(BaseModel):
    email : EmailStr
    password : str

    @field_validator("password")
    @classmethod
    def validate_password(cls, value:str):
        if not value.strip():
            raise ValueError("Password cannot be empty")
        return value

class UserDetails(BaseModel):
    user_id:int
    email:EmailStr
    role:str
    created_at:datetime
    updated_at:datetime
    reviews:List[ReviewResponse]
