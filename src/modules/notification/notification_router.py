from fastapi import APIRouter

router = APIRouter()

@router.get("")
def send_otp():
    pass


@router.get("")
def verify_otp():
    pass
