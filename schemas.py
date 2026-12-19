from pydantic import BaseModel, Field


class TodoCreate(BaseModel):
    title: str =Field(min_length=1, max_length=100)


class Todo(BaseModel):
    model_config = {"from_attributes": True}

    id: int
    title: str 
    done: bool = False

class TodoUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    done: bool | None = Field(default=None)
 




