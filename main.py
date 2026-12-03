from fastapi import FastAPI, HTTPException, status
from schemas import TodoCreate, Todo, TodoUpdate

app = FastAPI()
todos = []
next_id = 1

@app.get("/todos")
def get_all_todos():
    return todos

@app.post("/todos", response_model=Todo, status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate):
    global next_id
    new_todo = {
        "id": next_id,
        "title": todo.title,
        "done": False
    }
    todos.append(new_todo)
    next_id += 1
    return new_todo 


@app.get("/todos/{todo_id}")
def get_todo(todo_id:int):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo id is not found")

@app.patch("/todos/{todo_id}", response_model=Todo)
def change_todo(todo_id: int, todo_update: TodoUpdate):
    for todo in todos:
        if todo["id"] == todo_id:
            if todo_update.title is not None:
                todo["title"] = todo_update.title
            if todo_update.done is not None:
                todo["done"] = todo_update.done
            return todo
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")

@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            todos.remove(todo)
            return todo
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")





        
            

        
