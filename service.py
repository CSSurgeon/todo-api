from fastapi import HTTPException
import repository


def get_todo_or_404(db, todo_id):
    todo = repository.get_todo_info(db=db, todo_id=todo_id) 
    if todo is None:
     raise HTTPException(status_code=404, detail="Todo not found")
    return todo 

def update_todo(db, todo_id, todo_update):
    todo = repository.get_todo_info(db=db, todo_id=todo_id)
    if not todo:
        return None
    if todo_update.title is not None:
        todo.title = todo_update.title
    if todo_update.done is not None:
        todo.done = todo_update.done
    repository.save_todo(todo=todo, db=db)
    return todo
   
   
      