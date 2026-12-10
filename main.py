from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base, get_db
from repository import get_todo_info, get_todos, create_new_todo, remove_todo, update_todo
from schemas import TodoCreate, Todo, TodoUpdate
import models 

Base.metadata.create_all(bind = engine)
app = FastAPI()



@app.get("/todos")
def get_all_todos(db: Session = Depends(get_db)):
    return get_todos(db)



@app.post("/todos", response_model=Todo, status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    return create_new_todo(todo, db)

@app.get("/todos/{todo_id}")
def get_todo(todo_id:int, db: Session = Depends(get_db)):
    todo = get_todo_info(todo_id, db)
    if not todo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    return todo

@app.patch("/todos/{todo_id}", response_model=Todo)
def change_todo(todo_id: int, todo_update: TodoUpdate, db: Session = Depends(get_db)):
    todo = update_todo(todo_id, todo_update, db)
    if not todo:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    return todo


@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = get_todo_info(todo_id, db)
    if not todo:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    remove_todo(todo, db)
    return 








        
            

        
