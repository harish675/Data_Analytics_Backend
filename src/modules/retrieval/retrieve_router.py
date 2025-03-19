from fastapi import APIRouter, Query,File, Form, Request, UploadFile, HTTPException, status ,Body
from typing import List
from src.modules.retrieval.retrieve_entities import ChatRequest, LoadTable
from src.modules.retrieval.retrive_controller import RetrieveServices


router = APIRouter()

retrieve_services=RetrieveServices()
@router.post("/chat")
async def chat_post(request: ChatRequest):
    print("method is called proper way::::::::::::::")
    return retrieve_services.llm_response(request.session_id,request.message)


@router.post("/load_table")
async def load_table(payload:LoadTable):
    payload_data = payload.model_dump()
    table_name = payload_data.get("table_name")
    print("table_name::::",table_name)
    return retrieve_services.load_table(table_name)
