from fastapi import FastAPI, HTTPException, Request
import logging
from contextlib import asynccontextmanager
from fastapi.responses import JSONResponse
from pythonjsonlogger import jsonlogger
from fastapi.middleware.cors import CORSMiddleware

from .router import router
from src.config.config import ALLOWED_ORIGINS
from src.lib.db.mongodb import mongo_connection
from src.lib.db.postgresdb import postgres_connection
from src.utility.logger import logger




# Define the lifespan function
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Manage the lifespan of the application, initializing and closing resources.
    """
    logger.info("Starting application lifespan...")
    try:
        logger.info("Connecting to MongoDB...")
        mongo_connection
        
        logger.info("Connecting to PostgreSQL...")
        postgres_connection
        
        yield  
    except Exception as e:
        logger.error("Error during lifespan initialization: %s", str(e))
        raise






# Create the FastAPI app instance with the lifespan function
app = FastAPI(lifespan=lifespan, root_path="/reqease/api")


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """
    Handle all exceptions not explicitly handled elsewhere.
    """
    # Skip HTTPException to allow FastAPI's default handling
    if isinstance(exc, HTTPException):
        raise exc

    # Log the error
    logger.error("Unhandled exception: %s", str(exc), exc_info=True)
    
    return JSONResponse(
        status_code=500,
        content={"message": "An internal server error occurred. Please try again later."},
    )


app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)


if 'router' in locals() and router:
    app.include_router(router)
else:
    logger.warning("No router defined or imported. Please check the router module.")
