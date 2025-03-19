from fastapi import APIRouter, Query,File, Form, Request, UploadFile, HTTPException, status
from typing import List
from src.modules.insert_table_data.insert_table_data_controller import InsertTableDataServices


router = APIRouter()
insert_table_data_services=InsertTableDataServices()

@router.post("/upload")
async def upload_files(
    request:Request,
    your_data: UploadFile = File(...), 
    competitor_data: UploadFile = File(...)):
    return await insert_table_data_services.upload_the_file(your_data,competitor_data,request)


@router.get("/get_table")
async def fetch_table_by_id(id):
    return insert_table_data_services.fetch_table_based_on_id(id)


@router.get("/get_table_id")
async def fetch_all_table_id_by_mail(email):
    print(email)
    return insert_table_data_services.fetch_all_table_by_mail(email)



