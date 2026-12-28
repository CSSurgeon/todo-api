from fastapi import HTTPException, status
from pwdlib import PasswordHash
from datetime import datetime, timedelta,timezone
import jwt
import os 
from dotenv import load_dotenv


password_hash = PasswordHash.recommended()
load_dotenv()
SECRET_KEY= os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY is not set. Add it to .env")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30 
DUMMY_HASH = password_hash.hash("dummypassword")

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL","sqlite:///./todo.db")

def hash_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(password: str, hashed: str) -> bool:
    return password_hash.verify(password, hashed)

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) +timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode["exp"] = expire
    encode_jwt = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encode_jwt 

def decode_access_token(token: str) -> int:
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        sub = payload.get("sub")

        if sub is None:
           raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid or expired token")
        return int(sub)
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid or expired token")
    