from fastapi import APIRouter, HTTPException ,Request
from pydantic import BaseModel
from src.modules.session_history.session_entities import SessionCreateRequest
from src.modules.session_history.session_controller import Sessionservices

router = APIRouter()
session_services = Sessionservices()



@router.post("/create_session")
async def create_session(payload: SessionCreateRequest ,request:Request):
    user_data = request.state.user
    return session_services.create_a_session(payload.session_id, payload.query ,user_data)


@router.get("/retrive_sessions")
def retrieve_sessions(request:Request):
    user_data = request.state.user
    return session_services.retrieve_sessions(user_data)

@router.get("/load_chat_history")
def load_chat_history(session_id):
    return session_services.load_chat_history(session_id)
