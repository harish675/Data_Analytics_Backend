from fastapi import APIRouter, Query,File, Form, Request, UploadFile, HTTPException, status ,Request
from typing import List
from src.modules.gennerated_data.gennerated_data_history_controller import GeneratedDataHistoryServices


router = APIRouter()
generated_data_history_services=GeneratedDataHistoryServices()

@router.get("/get_chat_history")
async def fetch_table_by_id(id,request:Request):
    return generated_data_history_services.fetch_chat_history_based_on_table_id(id)

