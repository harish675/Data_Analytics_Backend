import os
from dotenv import load_dotenv, find_dotenv

load_dotenv()


class MongodbSettings:
    mongodb_url=os.getenv("MONGODB_URL")
    db_name=os.getenv("MONGODB_NAME")




