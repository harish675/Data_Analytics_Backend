from pydantic import BaseModel
from fastapi.responses import JSONResponse
from typing import Optional, Union


class ResponseData(BaseModel):
    records: list = []
    totalCount: int = 0
    page: int = 1
    pageSize: int = 10


class SuccessResponse(BaseModel):
    status: int
    message: str
    data: Optional[Union[dict, list]] = None


class FailureResponse(BaseModel):
    status: int
    message: str
    error_data: Optional[Union[dict, list]] = None

    @staticmethod
    def from_exception(exception: Exception, status: int = 500):
        return JSONResponse(
            content={
                "status": status,
                "message": str(exception),
            },
            status_code=status,
        )
