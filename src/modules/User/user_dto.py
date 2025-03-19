from datetime import datetime
from typing import Optional, Union, List

from pydantic import BaseModel

from src.lib.response_handler import SuccessResponse


class CreateUser(BaseModel):
    full_name:str
    email: str
    password: str
    confirm_password:str

class User(BaseModel):
    full_name:str
    email:str


class UpdateUser(BaseModel):
    full_name:str
    password: Optional[str] = None


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    _id: str
    email: str
    full_name:str
    created_at: datetime
    updated_at: datetime


class UserSuccessResponse(SuccessResponse):
    data: Union[UserResponse, List[UserResponse]]
