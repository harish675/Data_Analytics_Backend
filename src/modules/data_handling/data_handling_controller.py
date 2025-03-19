from fastapi import HTTPException

from src.modules.gennerated_data.gennerated_data_history_repository import GeneratedDataHistoryRespository
from src.modules.insert_table_data.insert_table_data_repository import insert_table_data_repository


class DataHandlingController:

    def __init__(self):
        self.repo = None
        self.table_repo = GeneratedDataHistoryRespository()
        self.data_repo = insert_table_data_repository

    def filtering_data_based_on_query(self, table_id, first_column, second_column):
        # finding tables details first
        first_column = first_column.strip()
        second_column = second_column.strip()

        table_details = self.data_repo.fetch_table_details(table_id=table_id)
        if not table_details:
            raise HTTPException(
                status_code=404,
                detail="Table Details not found."
            )
        # finding or filtering data with actual
        table_name = table_details.table_name

        # finding the the values likes which is type 
        table_meta_data = insert_table_data_repository.get_column_data_types(table_name=table_name)

        if table_meta_data.get(second_column) == "VARCHAR":
            first_column, second_column = second_column, first_column


        filtering_data = insert_table_data_repository.fetching_filtering_data(table_name, first_column, second_column)
        columns_data = insert_table_data_repository.fetching_columns_data(table_name,first_column,second_column)
        

        if not filtering_data:
            raise HTTPException(
                status_code=404,
                detail="filtering data not found."
            )

        return {
            "status": 200,
            "message": "Data fetched successfully.",
            "data": {  "x_axis":first_column,
                       "y_axis":second_column,
                       "filtering_data":filtering_data,
                       "columns_data":columns_data,
                    }
        }

    def finding_table_name(self,table_id):
        table_details = self.data_repo.fetch_table_details(table_id=table_id)
        if not table_details :
            raise HTTPException(
                status_code=400,
                detail="Table details not found"
            )

        return  {
            "status":200,
             "message":"Tables details fetched successfully.",
              "data" :table_details
         }

    