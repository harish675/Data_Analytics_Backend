import uuid
from datetime import datetime
from sqlalchemy import (
    create_engine, Column, Integer, String, MetaData, Table
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from src.entities.en_DisUserTables import DisUserTables
from src.lib.db.postgresdb import postgres_connection

class DataBaseUtility:
    def __init__(self):
        
        self.engine=postgres_connection.engine
        self.session=postgres_connection.session
        self.metadata=MetaData(bind=self.engine)

    def data_insertion(self,table_name,df):
        self.table = Table(
        table_name, self.metadata,
        Column('id', Integer, primary_key=True, autoincrement=True),
        *(Column(col, String) for col in df.columns))
        self.metadata.create_all(self.engine)
        with self.engine.connect() as connection:
            df.to_sql(table_name, con=connection, if_exists='append', index=False)
    
    def user_activity(self,email,table_name):
        user_table = DisUserTables(email=email, table_name=table_name)
        self.session.add(user_table)
        self.session.commit()

    def fetch_table_based_by_id(self,email,primary_key):
        user_table = self.session.query(DisUserTables).filter_by(email=email).first()
        if not user_table:
            return f"No table found for email {email}"
        table_name = user_table.table_name
        table = Table(table_name, self.metadata, autoload_with=self.engine)
        with self.engine.connect() as connection:
            self.fetched_data_from_table = connection.execute(table.select().where(table.c.id == primary_key)).fetchone()


