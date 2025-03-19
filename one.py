from sqlalchemy import create_engine
from src.config.postgres_config import PostgresqlSettings
from src.utility.logger import logger
from sqlalchemy.orm import sessionmaker


class PostgresConnection:
    def __init__(self):
        try:
            self.__initialize_variables()
            self.__create_db_url()
            self.__connect()
        except Exception as ex:
            logger.error(f"[PostgresConnection] [__init__] Error during intializtion: {ex}")


    def __initialize_variables(self):
        try:
            self.host = PostgresqlSettings.postgres_host
            self.port = PostgresqlSettings.postgres_port
            self.database = PostgresqlSettings.postgres_database
            self.user = PostgresqlSettings.postgres_user
            self.password = PostgresqlSettings.postgres_password
        except Exception as ex:
            logger.error(f"[PostgresConnection] [__initialize_variables] Unexpected Error: {ex}")

    def __create_db_url(self):
        try:
            self.DATABASE_URL = f"postgresql+psycopg2://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}"
        except Exception as ex:
            logger.error(f"[PostgresConnection] [__create_db_url] Unexpected Error During create DB Url : {ex}")


    def __connect(self):
        """Method to establish a connection and handle exceptions"""
        try:
            print("DATABASEURL::::",self.DATABASE_URL)
            self.engine = create_engine(self.DATABASE_URL)
            SessionLocal = sessionmaker(bind=self.engine)
            self.session = SessionLocal()
            with self.engine.connect() as connection:
                logger.error("[PostgresConnection] [connect] Connected to PostgreSQL database successfully!")
        except Exception as e:
            logger.error(f"[PostgresConnection] [connect] Error during DB connection: {e}")



postgres_connection = PostgresConnection()

