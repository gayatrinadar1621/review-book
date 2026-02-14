from fastapi import APIRouter, status, Depends
from sqlalchemy.ext.asyncio.session import AsyncSession
from src.users.services import UserServices
from src.users.schemas import SignUpUserModel, LoginModel, UserDetails
from src.db.main import get_session
from src.db.models import UsersModel
from src.users.dependencies import required_role

user_router = APIRouter(prefix="/user")
user_service = UserServices()

@user_router.post("/signup", status_code=status.HTTP_201_CREATED, response_model=UsersModel)
async def user_signup(user_details:SignUpUserModel, session:AsyncSession=Depends(get_session)):
    user = await user_service.user_signup(user_details, session)
    return user

@user_router.post("/login", status_code=status.HTTP_200_OK)
async def user_login(user_details:LoginModel, session:AsyncSession=Depends(get_session)):
    user = await user_service.user_login(user_details, session)
    return user

@user_router.get("/fetchdetails", status_code=status.HTTP_200_OK, response_model=UserDetails)
async def fetchdetails(session:AsyncSession=Depends(get_session), user=Depends(required_role(["USER", "ADMIN"]))):
    user_id = user["user"]["user_id"]
    print("user_id of current logged in user", user_id)
    details = await user_service.fetchdetails(user_id, session)
    return details