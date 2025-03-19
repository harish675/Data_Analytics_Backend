from datetime import datetime, timezone
from typing import Optional

from bson import ObjectId
from pydantic import BaseModel, Field



class Session(BaseModel):
    id: str = Field(default_factory=lambda: str(ObjectId()), alias='_id')
    session_id:str
    name:str
    email: str
    created_at: Optional[datetime] = Field(default_factory=lambda: datetime.now(timezone.utc))