from passlib.context import CryptContext
from src.config import Config
import jwt
from datetime import datetime, timedelta, timezone
import uuid
import logging

#  --------- password hashing logic ----------
password_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def hash_password(password:str):
    return password_context.hash(password)

def verify_password(password:str, hash:str):
    return password_context.verify(password, hash)

#  --------- password hashing logic ----------


#  --------- JWT Token Logic ----------

def create_jwt_token(user_data:dict, expiry:timedelta=None):
    payload = {
        "user" : user_data,
        "iat" : datetime.now(tz=timezone.utc),
        "exp" : datetime.now(tz=timezone.utc) + (expiry if expiry is not None else timedelta(minutes=30)),
        "jti" : str(uuid.uuid4())
    }

    jwt_token = jwt.encode(
        payload,
        key=Config.SECRET_KEY,
        algorithm=Config.ALGORITHM
    )

    return jwt_token

def verify_jwt_token(jwt_token:str):
    try:
        token_data = jwt.decode(
            jwt_token,
            key=Config.SECRET_KEY,
            algorithms=[Config.ALGORITHM]
        )
        return token_data
    
    except jwt.PyJWTError as jwte:
        logging.exception(jwte)
        return None

    except Exception as e:
        logging.exception(e)
        return None   

#  --------- JWT Token Logic ----------
