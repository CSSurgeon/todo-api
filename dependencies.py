from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from database import get_db
from repository import get_user_by_id
from security import decode_access_token


bearer = HTTPBearer()


def get_current_user(
   credentials: HTTPAuthorizationCredentials =Depends(bearer) ,
   db: Session = Depends(get_db)
):
   token = credentials.credentials
   user_id = decode_access_token(token)
   user = get_user_by_id(db, user_id)

   if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )
   return user

