from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str
    session_id: str = "default"  # Make session_id optional with default value

class LoadTable(BaseModel):
    table_name:str