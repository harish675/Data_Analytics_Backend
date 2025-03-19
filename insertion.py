
from src.modules.insert_table_data.insert_table_data_repository import insert_table_data_repository
from src.utility.file_utils import generate_table_name
from src.utility.logger import logger
import pandas as pd

our_data=pd.read_excel(r"/home/bharat/Pictures/b_clean_cola_data.xlsx")
def __insert_data_to_db(email="bharath100ksg@gmail.com"):
    try:
        logger.info("[CoreAM] [__insert_data_to_db] Data Insertion is Started")
        table_name = generate_table_name()
        insert_table_data_repository.data_insertion(table_name, our_data, email)
        # self.table_id=self.insert_table_data_repository.tabel_id
    except Exception as ex:
        logger.error(f"[CoreAM] [__insert_data_to_db] Error during data insertion: {ex}")

__insert_data_to_db()