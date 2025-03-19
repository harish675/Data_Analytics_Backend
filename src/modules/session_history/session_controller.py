

from fastapi import HTTPException,status
from src.lib.response_handler import SuccessResponse
from src.modules.session_history.session_repository import SessionRepository


class Sessionservices:
    def __init__(self):
        self.session_repository=SessionRepository()

    def create_a_session(self,session_id, query ,user_data):
        try:
            session_details =  self.session_repository.create_session(session_id, query ,user_data)
            if not session_details:
                raise HTTPException(
                    status_code=400,
                    detail="session not created."
                )
            return SuccessResponse(
                status=200,
                message="session created successfully.",
                data = session_details
            )
        except Exception as ex:
            print(f"[GeneratedContentServices] [generate_content_by_ids] {ex}")
            raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Create Session ID failed")

    def retrieve_sessions(self,user_data):
        try:
            retrieve_session_data=self.session_repository.retrieve_sessions(user_data)
            if not retrieve_session_data:
                raise HTTPException(
                    status_code=400,
                    detail="sessions data not found."
                )
            return SuccessResponse(
            message="Generation poster successfully", status=200, data=retrieve_session_data)
        except Exception as ex:
            raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Retrieve Session ID failed")

    
    def load_chat_history(self,session_id):
        try:
            loaded_chat_history=self.session_repository.load_chat_history(session_id)
            return SuccessResponse(
            message="Generation poster successfully", status=200, data=loaded_chat_history)
        except Exception as ex:
            raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Loading chat history failed")