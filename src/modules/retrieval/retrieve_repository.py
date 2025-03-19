from src.modules.session_history.session_repository import SessionRepository
from src.modules.retrieval.retreive_helper import ConversationQandA


class RetrieveRepository:
    def __init__(self):
        self.conversation_q_and_a = ConversationQandA()
        self.session_repository = SessionRepository()

    def load_table(self,table_name):
        print("inside the data repositroy which is present ......")
        smart_df=self.conversation_q_and_a.smart_df_pipeline(table_name)
        print("smart_df ::::::::::",smart_df)
        return smart_df

    def llm_response(self,query):
        print("query ::::",query)
        response=self.conversation_q_and_a.db_qa(query)
        return response 

        

