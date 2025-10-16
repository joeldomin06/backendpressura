"""App Schemas"""
from typing import Optional
from pydantic import BaseModel, EmailStr

class User(BaseModel):
    name: Optional[str] = None
    mail: Optional[EmailStr] = None
    is_active: Optional[bool] = None

class CreateUser(User):
    password: str

class UpdateUser(CreateUser):
    password: Optional[str] = None

class UserRead(User):
    id: int
    class Config:
        orm_mode = True