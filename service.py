import token

from fastapi import HTTPException
from pytest import Session
import models
import repository
from schemas import TodoUpdate
from security import DUMMY_HASH, create_access_token, hash_password, verify_password


def get_todo_or_404(db: Session, todo_id: int, user_id: int) -> models.Todo:
    todo = repository.get_todo_info(db=db, todo_id=todo_id, user_id=user_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

def update_todo(db: Session, todo_id: int, todo_update: TodoUpdate, user_id: int) -> models.Todo:
    todo = get_todo_or_404(db=db, todo_id=todo_id, user_id=user_id)

    if todo_update.title is not None:
        todo.title = todo_update.title
    if todo_update.done is not None:
        todo.done = todo_update.done

    repository.save_todo(todo=todo, db=db)
    return todo

def register_user(db, user_data):
    user = repository.get_user_by_username(db,user_data.username)
    if  user:
        raise HTTPException(status_code=409,detail="Username already taken")
    
    hashed_pw = hash_password(user_data.password)
    return repository.create_user(db, username=user_data.username, hashed_password=hashed_pw)
def login_user(db, username, password):
    user = repository.get_user_by_username(db, username)
    if not user:
        verify_password(password, DUMMY_HASH)
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    if not verify_password(password, user.hashed_password):
        raise  HTTPException(status_code=401, detail="Incorrect username or password")
    access_token=create_access_token({"sub": str(user.id)})
    return {"access_token": access_token, "token_type": "bearer"}
    
    