from fastapi import FastAPI, HTTPException, status, Depends 
from sqlalchemy.orm import Session
from database import get_db
import models
from models import User
from schemas import TodoCreate, Todo, TodoUpdate


app = FastAPI()

def get_todos(db,user_id):
    return db.query(models.Todo).filter(models.Todo.user_id==user_id).all()

def create_new_todo(todo: TodoCreate, user_id: int ,db: Session):
    db_todo = models.Todo(title=todo.title,user_id=user_id)

    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)

    return db_todo


def get_todo_info(todo_id: int, user_id: int,db: Session):
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id, models.Todo.user_id == user_id).first()
    return todo


def remove_todo(todo: models.Todo , db: Session ):

    db.delete(todo)
    db.commit()
    return 
def save_todo(todo: TodoUpdate , db: Session):
      
      db.commit()
      db.refresh(todo)
      return todo 

def get_user_by_username(db, username):
    return db.query(User).filter(User.username==username).first()

def create_user(db, username, hashed_password):
    db_user = User(username=username, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user 

def get_user_by_id(db, user_id):
    user = db.get(models.User,user_id)
    return user
