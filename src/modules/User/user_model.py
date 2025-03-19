from datetime import datetime, timezone
from typing import Optional

from bson import ObjectId
from pydantic import BaseModel, Field



class User(BaseModel):
    id: str = Field(default_factory=lambda: str(ObjectId()), alias='_id')
    email: str
    full_name:str
    password: str
    created_at: Optional[datetime] = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: Optional[datetime] = Field(default_factory=lambda: datetime.now(timezone.utc))

