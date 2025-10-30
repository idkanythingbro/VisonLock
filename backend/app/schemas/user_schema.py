from pydantic import BaseModel, StringConstraints
from typing import Annotated

class UserCreate(BaseModel):
    username: str
    password: Annotated[str, StringConstraints(min_length=8, max_length=64)]

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
