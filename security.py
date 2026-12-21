from fastapi import HTTPException, status
from pwdlib import PasswordHash
from datetime import datetime, timedelta,timezone
import jwt

password_hash = PasswordHash.recommended()
SECRET_KEY="7e24a3a7e1315576429e4c46ce9b6f73cf2df23bd27e1ab0c61659f35fdd08cf"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30 
DUMMY_HASH = password_hash.hash("dummypassword")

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
    