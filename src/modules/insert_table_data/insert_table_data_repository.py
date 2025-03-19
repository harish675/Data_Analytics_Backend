# from bson import ObjectID
import pandas as pd
from sqlalchemy import (
    MetaData, Table, UniqueConstraint
)
from sqlalchemy import inspect
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.types import Float, Boolean

from src.entities.en_DisUserTables import DisUserTables
from src.lib.db.postgresdb import postgres_connection
from src.utility.logger import logger

Base = declarative_base()

from sqlalchemy import Column, String, Integer, DateTime
from datetime import datetime
from bson.objectid import ObjectId
from sqlalchemy import text


class DisUserTables(Base):
    __tablename__ = 'dis_user_tables'

    id = Column(Integer, primary_key=True, autoincrement=True)
    table_id = Column(String, unique=True, nullable=False,
                      default=lambda: str(ObjectId()))  # Use str(ObjectId()) as default
    email = Column(String, nullable=False)
    table_name = Column(String, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)  # Use datetime.utcnow as default

    __table_args__ = (UniqueConstraint('email', 'table_name', name='uix_email_table_name'),)


class InsertTableDataRepository:
    def __init__(self):
        self.__initialize_variables()
        self.__postgres_connection()
        self.__ensure_user_table_exists()

    def __postgres_connection(self):
        self.engine = postgres_connection.engine
        self.session = postgres_connection.session
        self.metadata = MetaData()

    def __initialize_variables(self):
        self.fetched_data_from_table = None
        self.all_table_id = None

    def data_insertion(self, table_name, df, email=None):
        try:
            if email:
                table = Table(
                    table_name,
                    self.metadata,
                    Column('id', Integer, primary_key=True, autoincrement=True),
                    Column('table_ref_id', String, nullable=False),  # table_ref_id will use string ObjectId
                    *(Column(col, self.__infer_sqlalchemy_type(df[col])) for col in df.columns)
                )

                user_table = DisUserTables(
                    email=email,
                    table_name=table_name
                )
                self.session.add(user_table)
                self.session.flush()

                df['table_ref_id'] = user_table.table_id  # Use the string ObjectId from user_table.table_id
            else:
                table = Table(
                    table_name,
                    self.metadata,
                    Column('id', Integer, primary_key=True, autoincrement=True),
                    *(Column(col, self.__infer_sqlalchemy_type(df[col])) for col in df.columns)
                )

            self.metadata.create_all(self.engine)

            # Insert the data
            with self.engine.connect() as connection:
                df.to_sql(table_name, con=connection, if_exists='append', index=False)

            self.tabel_id = user_table.table_id
            if email:
                self.session.commit()
                return user_table.table_id

            return None

        except Exception as ex:
            if email:
                self.session.rollback()
            logger.error(f"[InsertTableDataRepository] [data_insertion] Error: {ex}")
            raise

    def __infer_sqlalchemy_type(self, series):
        """
        Infers the SQLAlchemy type based on the pandas series dtype.
        """
        if pd.api.types.is_integer_dtype(series):
            return Float
        elif pd.api.types.is_float_dtype(series):
            return Float
        elif pd.api.types.is_bool_dtype(series):
            return Boolean
        elif pd.api.types.is_datetime64_any_dtype(series):
            return DateTime
        else:
            return String

    def __ensure_user_table_exists(self):
        try:
            Base.metadata.create_all(self.engine)
            logger.info("[InsertTableDataRepository] Database schema updated successfully.")
        except SQLAlchemyError as ex:
            logger.error(f"[InsertTableDataRepository] [__ensure_user_table_exists] Error: {ex}")
            raise

    def get_user_tables(self, email):
        try:
            return self.session.query(DisUserTables).filter_by(email=email).all()
        except SQLAlchemyError as ex:
            logger.error(f"[InsertTableDataRepository] [get_user_tables] Error: {ex}")
            return []

    def fetch_table_data(self, table_id):
        try:
            user_table = self.session.query(DisUserTables).filter_by(
                table_id=table_id
            ).first()

            if not user_table:
                return None

            table = Table(user_table.table_name, self.metadata, autoload_with=self.engine)
            print("----------------------------------------------------", table)
            with self.engine.connect() as connection:
                table_data = connection.execute(
                    table.select().where(table.c.table_ref_id == table_id)
                ).fetchall()
            df = pd.DataFrame(table_data)
            print("data::::", df)
            all_table_data = df.to_dict()
            return all_table_data

        except Exception as ex:
            logger.error(f"[InsertTableDataRepository] [fetch_table_data] Error: {ex}")
            return None

    def fetch_all_table_by_mail(self, email):
        try:
            print("*******************************************", email)
            results = (
                self.session.query(DisUserTables.table_id, DisUserTables.table_name, DisUserTables.created_at)
                .filter_by(email=email)
                .all()
            )
            # Convert results into a list of dictionaries
            output = [
                {
                    "id": result[0],
                    "table_name": result[1],
                    "created_at": result[2].isoformat()
                }
                for result in results
            ]
            return output
        except Exception as ex:
            logger.error(f"[InsertTableDataRepository] [fetch_all_table_by_mail] Error: {ex}")
            return []

    def fetch_table_details(self, table_id):
        """
          we are fetching tables details from userTableInfo
        """
        user_table = self.session.query(DisUserTables).filter_by(
            table_id=table_id
        ).first()
        if user_table:
            return user_table
        return None
    

    def get_column_data_types(self,table_name: str):
         # Fetch table metadata using SQLAlchemy inspector
        inspector = inspect(self.session.bind)
        columns_info = inspector.get_columns(table_name)

        if not columns_info:
            logger.warning(f"No columns found for table: {table_name}")
            return None

        # Convert result to a dictionary {column_name: data_type}
        output = {col["name"]: str(col["type"]) for col in columns_info}

        return output

    def fetching_filtering_data(self, table_name, first_column, second_column):
        filtering_query = text(f"""
            SELECT "{first_column}", SUM("{second_column}") AS total_sum
            FROM {table_name}  
            GROUP BY "{first_column}"
            ORDER BY total_sum DESC;
        """)
        print("query :::::",filtering_query)
        with self.engine.connect() as connection:
            result = connection.execute(filtering_query)
            filtered_data = result.fetchall()
        response_data = dict(filtered_data)
        if response_data:
            return response_data
        return None
    
    def fetching_columns_data(self, table_name, first_column, second_column):
        data_query = text(f"""
            SELECT "{first_column}", "{second_column}"
            FROM {table_name}  
        """)
        print("query:::::", data_query)

        with self.engine.connect() as connection:
            result = connection.execute(data_query)
            columns_data = result.fetchall()

        # Convert result to a list of dictionaries
        response_data = [{first_column: row[0], second_column: row[1]} for row in columns_data]

        return response_data if response_data else None



insert_table_data_repository = InsertTableDataRepository()
