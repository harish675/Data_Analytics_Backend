import logging
from datetime import datetime, timezone

from pymongo import ASCENDING
from typing_extensions import Optional

from src.lib.db.mongodb import mongo_connection
from .user_entities import IUSer
from .user_model import User

logger = logging.getLogger(__name__)


class UserRepository:
    def __init__(self):
        self.users = mongo_connection.db.users
        self.users.create_index([("email", ASCENDING)], unique=True)

    def create_user(self, payload):
        logger.info(f"[UserRepository] Attempting to create user with : {payload}")
        doc = User(**payload).model_dump(exclude_none=True, by_alias=True)
        result = self.users.insert_one(doc)
        if result:
            return result.inserted_id
        return None

    def get_user_by_email(self, email: str) -> Optional[IUSer]:
        logger.info(f"[UserRepository] Attempting to get user details : {email}")
        user = self.users.find_one({"email": email})
        if user:
            return dict(**user)
        return None

    def get_all_users(self, ):
        user_list = self.user.find({})

    def update_user(self, payload, email, request):
        logger.info(f"[UserRepository] Attempting to update user details : {email, payload}")
        payload["updated_at"] = datetime.now(timezone.utc)
        payload["updated_by"] = request.state.user.email
        result = self.users.update_one({"email": email}, {"$set": payload})
        if result.matched_count > 0:
            updated_user = self.users.find_one({"email": email})
            return dict(**updated_user)
        return None

    def delete_user(self, email):
        logger.info(f"[UserRepository] Attempting to delete user details : {email}")
        result = self.users.delete_one({"email": email})
        return result.deleted_count > 0
