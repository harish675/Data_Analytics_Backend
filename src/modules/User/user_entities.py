from datetime import datetime
from typing import TypedDict, Optional


class IUSer(TypedDict):
    _id: str
    email: str
    full_name:str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

