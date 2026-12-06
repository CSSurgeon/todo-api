from pydantic import BaseModel


class TodoCreate(BaseModel):
    title: str


class Todo(BaseModel):
    model_config = {"from_attributes": True}

    id: int
    title: str
    done: bool = False

class TodoUpdate(BaseModel):
    title: str | None = None
    done: bool = False




