from fastapi.security import HTTPBearer
from fastapi import status, Depends
from src.users.utils import verify_jwt_token
from fastapi.exceptions import HTTPException

security_scheme = HTTPBearer()

def get_current_user(credentials=Depends(security_scheme)):
    print("Credentials fetched ==>", credentials)
    access_token = credentials.credentials
    print("Access token from request ==>", access_token)
    user_details = verify_jwt_token(access_token)

    if not user_details:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired Token")
    return user_details

def required_role(role:list):
    def check_role_match(user=Depends(get_current_user)):
        print("user accessed from decoding token", user)
        role_from_request = user["user"]["role"]
        if role_from_request not in role:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not privileged to access this endpoint")
        return user
    return check_role_match