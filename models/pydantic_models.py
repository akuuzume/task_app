from pydantic import BaseModel, Field
from typing import Optional

class Task(BaseModel):
    title:str=Field(...,min_length=3,max_length=50)
    description:Optional[str]=Field(None,max_length=200)
    priority:int=Field(...,ge=-1 ,le=5)
