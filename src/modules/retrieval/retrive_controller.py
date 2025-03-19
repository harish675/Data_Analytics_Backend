

from src.lib.response_handler import SuccessResponse
from src.modules.session_history.session_repository import SessionRepository
from src.modules.retrieval.retrieve_repository import RetrieveRepository
from fastapi import HTTPException,status



class RetrieveServices:
    def __init__(self):
        self.retreive_repository = RetrieveRepository()
        self.session_repository = SessionRepository()


    def llm_response(self, session_id, question):
        print("question::::",question)
        try:
            response=self.retreive_repository.llm_response(question)
            print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++",response)
            # if not response:
            #     pass
            self.session_repository.insert_session_history(session_id, question, response)
            return {
                "status": 200,
                "message": "Chat response generated successfully.",
                "data": {
                    "response":response,
                    "data" :session_id
                }
            }

        except Exception as ex:
            raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Response failed")

    def load_table(self,table_name):
        try:
            self.retreive_repository.load_table(table_name)
            # if smart_df:
            return SuccessResponse(
                message="Generation poster successfully", status=200, data=["Data loaded"])
        except Exception as ex:
            print("===================================================================",ex)
            raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Data Loading is Failed")

