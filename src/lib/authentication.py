from fastapi import Request, HTTPException
from jose import jwt

from src.modules.User.user_controller import UserController
from src.modules.User.user_dto import User
user_controller = UserController()


async def auth(request: Request) -> None:
    authorization: str = request.headers.get("authorization")
    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Token missing from the header"
        )

    # Extract the token from the "Bearer" scheme
    token = authorization.split(" ")[1] if " " in authorization else authorization

    # Validate the token
    try:
        user = user_controller.current_user(token)
        user_details = User(email=user["email"],full_name=user["full_name"])
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=401,
            detail="Token has expired. Please log in again."
        )
    request.state.user = user_details
