from fastapi import APIRouter, Request
from fastapi.params import Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

from src.modules.User.user_controller import UserController
from src.modules.User.user_dto import CreateUser, UpdateUser

router = APIRouter()
user_controller = UserController()

reuseable_oauth = OAuth2PasswordBearer(
    tokenUrl="/users/login",
    scheme_name="JWT"
)


@router.post("/login")
def user_login(payload: OAuth2PasswordRequestForm = Depends()):
    return user_controller.user_login(payload=payload)


@router.post("")
def create_user(payload: CreateUser):
    return user_controller.create_user(payload.model_dump())


@router.put("{email_id}")
def update_user(email_id: str, payload: UpdateUser, request: Request):
    return user_controller.update_user(payload=payload.model_dump(), email=email_id, request=request)


@router.delete("{email_id}")
def remove_user(email_id: str):
    return user_controller.delete_user(email=email_id)


@router.get("{email_id}")
def get_user_details(email_id: str):
    return user_controller.get_user_by_email(email=email_id)


@router.get("/me")
def get_current_user_details(token: str = Depends(reuseable_oauth)) -> dict:
    return user_controller.current_user(token)
