from sqlalchemy import Column, Integer, String, Text, JSON, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship


Base = declarative_base()


class DisOurDataEntity(Base):
    __tablename__="dis_our_data_entity"
    __table_args__={"schema": "master"}
    id = Column(Integer, primary_key=True, )


