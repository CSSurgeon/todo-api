from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base, get_db
from dependencies import get_current_user
from repository import get_todo_info, get_todos, create_new_todo, remove_todo
from schemas import TodoCreate, Todo, TodoUpdate, Token, UserCreate, UserOut
import models
import schemas
from service import get_todo_or_404, update_todo
import service 

Base.metadata.create_all(bind = engine)
app = FastAPI()


@app.get("/todos")
def get_all_todos(db: Session = Depends(get_db),current_user: models.User = Depends(get_current_user)):
    return get_todos(db=db, user_id=current_user.id)

@app.post("/todos", response_model=Todo, status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db),current_user: models.User = Depends(get_current_user)):
    return create_new_todo(todo=todo, db=db, user_id=current_user.id)

@app.get("/todos/{todo_id}")
def get_todo(todo_id:int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return get_todo_or_404(db=db, todo_id=todo_id, user_id=current_user.id)
     

@app.patch("/todos/{todo_id}", response_model=Todo)
def change_todo(todo_id: int, todo_update: TodoUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user) ):
    return update_todo(db=db,todo_update=todo_update,todo_id=todo_id,user_id=current_user.id)
    

@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    todo = get_todo_or_404(db=db, todo_id=todo_id,user_id=current_user.id)
    remove_todo(todo, db)

@app.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    return service.register_user(db, user_data)


@app.post("/login", response_model=Token,status_code=status.HTTP_200_OK)
def login(user_in: schemas.LoginRequest, db: Session = Depends(get_db)):
    return service.login_user(db,user_in.username,user_in.password)

@app.get("/me", response_model=UserOut)
def get_me(current_user: models.User = Depends(get_current_user)):
    return current_user 








        
            

        
