from fastapi import APIRouter

from src.modules.data_handling.data_handling_controller import DataHandlingController

router = APIRouter()
data_handling_controller = DataHandlingController()

@router.get("/{table_id}")
def filtering_out_response(table_id:str,first_column:str,second_column:str):
    """
       API endpoint for fetching api data details.
    """
    return data_handling_controller.filtering_data_based_on_query(table_id, first_column, second_column)


@router.get("/tabledetails/{table_id}")
def find_the_table_name(table_id:str):
    return data_handling_controller.finding_table_name(table_id)


