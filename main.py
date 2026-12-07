from fastapi import FastAPI, HTTPException, status, Depends
from pytest import Session
from database import SessionLocal, engine, Base
from schemas import TodoCreate, Todo, TodoUpdate
import models 

Base.metadata.create_all(bind = engine)
app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
    
@app.get("/todos")
def get_all_todos(db: Session = Depends(get_db)):
    return db.query(models.Todo).all()

@app.post("/todos", response_model=Todo, status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    db_todo = models.Todo(title = todo.title)

    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)

    return db_todo


@app.get("/todos/{todo_id}")
def get_todo(todo_id:int, db: Session = Depends(get_db)):
    todo = db.get(models.Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    return todo

@app.patch("/todos/{todo_id}", response_model=Todo)
def change_todo(todo_id: int, todo_update: TodoUpdate, db: Session = Depends(get_db)):
    todo = db.get(models.Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    if todo_update.title is not None:
       todo.title = todo_update.title
    if todo_update.done is not None: 
       todo.done = todo_update.done

    db.commit()
    db.refresh(todo) 
    return todo

    

@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.get(models.Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")

    db.delete(todo)
    db.commit()
    return 




        
            

        
