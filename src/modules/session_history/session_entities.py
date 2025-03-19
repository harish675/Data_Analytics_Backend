from pydantic import BaseModel
from typing import TypedDict

class SessionCreateRequest(BaseModel):
    session_id: str
    query: str

class ISession(TypedDict):
    session_id:str
