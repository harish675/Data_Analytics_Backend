from pymongo import MongoClient
from src.config.mongodb_config import MongodbSettings
from src.utility.logger import logger

class MongoDBConnection:
    def __init__(self):
        try:
            self.__initialize_variables()
            self.__connect()
        except Exception as ex:
            logger.error(f"[MongoDBConnection] [__init__] Error during initialization: {ex}")

    def __initialize_variables(self):
        try:
            self.mongo_url = MongodbSettings.mongodb_url 
            self.database = MongodbSettings.db_name
            print(self.mongo_url,self.database)
        except Exception as ex:
            logger.error(f"[MongoDBConnection] [__initialize_variables] Unexpected Error: {ex}")
        
    def __connect(self):
        """Method to establish a connection and handle exceptions"""
        try:
            # MongoDB connection directly using the provided URL and DB name
            self.client = MongoClient(self.mongo_url)
            self.db = self.client[self.database]  # Access the database
            logger.info("[MongoDBConnection] [connect] Connected to MongoDB database successfully!")
        except Exception as e:
            logger.error(f"[MongoDBConnection] [connect] Error during DB connection: {e}")



mongo_connection = MongoDBConnection()
