from src.modules.gennerated_data.gennerated_data_history_repository import GeneratedDataHistoryRespository
from src.utility.logger import logger

class GeneratedDataHistoryServices:
    def __init__(self):
        self.generated_data_history_repository=GeneratedDataHistoryRespository()
    

    def fetch_chat_history_based_on_table_id(self,id):
        try:
            self.generated_history=self.generated_data_history_repository.fetch_generated_data_by_id(id)
            return self.generated_history
        except Exception as ex:
            logger.error(f"[GeneratedDataHistoryServices] [fetch_chat_history_based_on_table_id] Exception as {ex}")


