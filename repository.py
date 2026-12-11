from fastapi import FastAPI, HTTPException, status, Depends 
from sqlalchemy.orm import Session
from database import get_db
import models
from schemas import TodoCreate, Todo, TodoUpdate


app = FastAPI()

def get_todos(db):
    return db.query(models.Todo).all()

def create_new_todo(todo: TodoCreate, db: Session):
    db_todo = models.Todo(title=todo.title)

    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)

    return db_todo

def get_todo_info(todo_id: int, db: Session):
    todo = db.get(models.Todo, todo_id)
    return todo

def update_todo(todo_id: int, todo_update: TodoUpdate, db: Session):
    todo = db.get(models.Todo, todo_id)
    if not todo:
        return None
    if todo_update.title is not None:
               todo.title = todo_update.title
    if todo_update.done is not None: 
               todo.done = todo_update.done

    db.commit()
    db.refresh(todo) 
    return todo


def remove_todo(todo: models.Todo , db: Session ):

    db.delete(todo)
    db.commit()
    return 
