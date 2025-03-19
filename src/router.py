from fastapi import APIRouter, Depends, Request
from fastapi.security import OAuth2PasswordBearer
from fastapi.responses import JSONResponse
from src.modules.insert_table_data.insert_table_data_router import router as insert_data_router
from src.modules.gennerated_data.gennerated_data_history_router import router as generated_data_router
from src.modules.data_handling.data_handling_router import router as data_handling_router
from src.modules.User.user_router import router as user_router
from src.modules.retrieval.retrieve_router import router as retrieve_router
from src.modules.session_history.session_router import router as session_router
from src.lib.authentication import auth
router = APIRouter()


reuseable_oauth = OAuth2PasswordBearer(
    tokenUrl="/users/login",
    scheme_name="JWT"
)

# Health-check endpoint
@router.get("/health-check")
def read_root():
    return {"message": "I am OK"}


# Include the application routes
router.include_router(insert_data_router, tags=["insert_data"], prefix="/insert_data" ,dependencies=[Depends(auth)])
router.include_router(generated_data_router, tags=["generated_data"], prefix="/generated_data",dependencies=[Depends(auth)])
router.include_router(data_handling_router, tags=["data_handling"], prefix="/data_handling",dependencies=[Depends(auth)])
router.include_router(retrieve_router, tags=["retrieve_chat"], prefix="/retrieve_chat",dependencies=[Depends(auth)])
router.include_router(session_router, tags=["session_history"], prefix="/retrieve_session_history_chat",dependencies=[Depends(auth)])


router.include_router(
    user_router,
    prefix="/users",
    tags=["users"],
)




