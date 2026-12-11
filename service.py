from fastapi import HTTPException
import repository


def get_todo_or_404(db, todo_id):
    todo = repository.get_todo_info(db=db, todo_id=todo_id) 
    if todo is None:
     raise HTTPException(status_code=404, detail="Todo not found")
    return todo 

