import logging
from datetime import datetime
from typing import Dict

from fastapi import HTTPException
from jose import jwt

from src.modules.User.user_repository import UserRepository
from .user_dto import UserSuccessResponse
from .user_helper import get_hashed_password, create_access_token, create_refresh_token, verify_password, ALGORITHM
from src.config.config import JWT_SECRET_KEY ,JWT_REFRESH_SECRET_KEY
from ...lib.response_handler import SuccessResponse


class UserController:

    def __init__(self):
        self.user_repo = UserRepository()
        self.logger = logging.getLogger(__name__)

    def create_user(self, payload: Dict):
        self.logger.info("Attempting to create user", extra={"payload": payload})
        try:
            email = payload.get("email")
            if not email:
                raise HTTPException(400, "Email is required.")

            # Check if the user already exists
            user = self.user_repo.get_user_by_email(email=email)
            if user:
                raise HTTPException(status_code=409, detail="User already exists.")

            # Hash the password
            password = payload.get("password")
            if not password:
                raise HTTPException(status_code=400, detail="Password is required.")
            hashed_password = get_hashed_password(password)
            payload["password"] = hashed_password

            # Create the user
            created_user = self.user_repo.create_user(payload=payload)
            if not created_user:
                raise HTTPException(status_code=500, detail="User not created.")

            user_details = self.user_repo.get_user_by_email(payload["email"])
            return UserSuccessResponse(
                status=200,
                message="User created successfully.",
                data=user_details
            )
        except HTTPException as e:
            raise e

    def update_user(self, payload, email, request):
        self.logger.info("Attempting to update user", extra={"email": email, "payload": payload})
        first_name = payload["first_name"]
        last_name = payload["last_name"]
        password = payload["password"]
        insert_data = {}
        if first_name:
            insert_data["first_name"] = first_name
        if last_name:
            insert_data["last_name"] = last_name
        user = self.user_repo.get_user_by_email(email)
        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )
        if password:
            hashed_password = get_hashed_password(password)
            insert_data["password"] = hashed_password

        result = self.user_repo.update_user(insert_data, email, request)
        if not result:
            raise HTTPException(
                status_code=400,
                detail="Bad request user not updated."
            )
        user_details = self.user_repo.get_user_by_email(email)
        return UserSuccessResponse(
            status=200,
            message="User details updated successfully.",
            data=user_details
        )

    def delete_user(self, email: str):
        self.logger.info("Attempting to delete user", extra={"email": email})
        user = self.user_repo.get_user_by_email(email)
        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )
        deleted_user = self.user_repo.delete_user(email)
        if not deleted_user:
            raise HTTPException(
                status_code=400,
                detail="Users not deleted"
            )
        return SuccessResponse(
            status=200,
            message="User deleted successfully.",
            data=[]
        )

    def get_user_by_email(self, email: str):
        self.logger.info("Attempting to getting  user details", extra={"email": email})
        user = self.user_repo.get_user_by_email(email=email)
        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )
        return UserSuccessResponse(
            status=200,
            message="User details fetch successfully.",
            data=user
        )

    def user_login(self, payload):
        email = payload.username
        password = payload.password
        user = self.user_repo.get_user_by_email(email)
        if not user:
            raise HTTPException(
                status_code=400,
                detail="Incorrect email or password"
            )
        verified_password = verify_password(password, user["password"])
        if not verified_password:
            raise HTTPException(
                status_code=400,
                detail="Incorrect email or password"
            )

        access_token = create_access_token(user["email"])
        refresh_token = create_refresh_token(user["email"])

        return {
            "access_token": access_token,
            "refresh_token": refresh_token
        }

    def current_user(self, token):
        payload = jwt.decode(
            token, JWT_SECRET_KEY, algorithms=[ALGORITHM]
        )
        token_data = dict(**payload)
        if datetime.fromtimestamp(token_data["exp"]) < datetime.now():
            raise HTTPException(
                status_code=401,
                detail="Token expired"
            )
        user = self.user_repo.get_user_by_email(email=token_data["sub"])
        if user is None:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )
        return dict(**user)
