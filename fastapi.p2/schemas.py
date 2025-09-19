from pydantic import BaseModel
from typing import Optional

class UserBase(BaseModel):
    name: str
    email: str
    search : Optional[str]  = None  

class UserCreate(UserBase):
    pass  # used for POST (add user)

class UserResponse(UserBase):
    id: int

    