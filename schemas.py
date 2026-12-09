from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class TaskCreate(BaseModel):

    title: str = Field(min_length=3, max_length=150)

    description: Optional[str] = None

    completed: bool = False

    priority: str = "Medium"



class TaskUpdate(BaseModel):
    title: str = Field(min_length=3, max_length=150)
    description: Optional[str] = None
    completed: bool = False
    priority: str = "Medium"

class TaskResponse(BaseModel):

    id: int

    title: str

    description: Optional[str] = None

    completed: bool

    priority: str

    created_at: datetime

    model_config = {
        "from_attributes": True
    }    