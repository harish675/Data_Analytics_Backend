import os
from dotenv import load_dotenv, find_dotenv

load_dotenv()

class PostgresqlSettings:
    postgres_host=os.getenv("POSTGRES_HOST")
    postgres_port=os.getenv("POSTGRES_PORT")
    postgres_database=os.getenv("POSTGRES_DATABASE")
    postgres_user=os.getenv("POSTGRES_USER")
    postgres_password=os.getenv("POSTGRES_PASSWORD")
    postgres_url = os.getenv("POSTGRES_URL")

