from sqlalchemy.ext.asyncio.session import AsyncSession
from src.users.schemas import SignUpUserModel, LoginModel
from src.db.models import UsersModel
from sqlmodel import select
from fastapi import status
from fastapi.exceptions import HTTPException
from src.users.utils import hash_password, verify_password, create_jwt_token
from src.users.dependencies import required_role


class UserServices:
    async def is_existing_user(self, email:str, session:AsyncSession):
        statement = select(UsersModel).where(UsersModel.email == email)
        user = await session.execute(statement)
        return user.scalar_one_or_none()

    async def user_signup(self, user_details:SignUpUserModel, session:AsyncSession):
        user_exists = await self.is_existing_user(user_details.email, session)
        if user_exists:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already exists")
        
        newuser = UsersModel(**user_details.model_dump())
        print("user details from request ==>", newuser)
        print("password", user_details.password)
        newuser.password = hash_password(user_details.password)
        # newuser.role = "ADMIN"
        session.add(newuser)
        await session.commit()
        await session.refresh(newuser)
        print("user details saved on the database ==>", newuser)
        return newuser

    async def user_login(self, user_details:LoginModel, session:AsyncSession):
        user_exists = await self.is_existing_user(user_details.email, session)
        if not user_exists:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Sorry, User does not exist!")
        print("user_details", user_details)
        print("password from request", user_details.password)
        print("password from database", user_exists.password)
        user_verified = verify_password(user_details.password, user_exists.password)
        if not user_verified:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Sorry, authentication failed!")
        
        # authentication success, so proceeding to create jwt token
        access_token = create_jwt_token(user_data={
            "user_id":user_exists.user_id, 
            "email":user_exists.email,
            "role":user_exists.role
        })

        return {
            "message":"Login successful",
            "access_token" : access_token,
            "user_details" : {"user_id":user_exists.user_id, "email":user_exists.email, "role":user_exists.role}
        }
    
    async def fetchdetails(self, user_id:str, session:AsyncSession):
        userdetail = await session.get(UsersModel, user_id)
        return userdetail
