
from sqlalchemy import (
     Column, Integer, String
)
from sqlalchemy.ext.declarative import declarative_base


Base = declarative_base()

class DisUserTables(Base):
    __tablename__ = 'dis_user_tables'
    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String, nullable=False)
    table_name = Column(String, nullable=False)
