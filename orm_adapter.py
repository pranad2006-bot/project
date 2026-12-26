import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, MetaData
from sqlalchemy import insert, select, update, delete

load_dotenv()

class ORMAdapter:

    def __init__(self):
        username = os.getenv("DB_USERNAME")
        password = os.getenv("DB_PASSWORD")
        host = os.getenv("DB_HOST")
        port = int(os.getenv("DB_PORT"))
        database = os.getenv("DB_NAME")

        self.engine = create_engine(
            f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}"
        )

        self.metadata = MetaData()
        self.metadata.reflect(bind=self.engine)
        self.tables = self.metadata.tables

    
    def create(self, table_name, data):
        with self.engine.begin() as conn:
            conn.execute(insert(self.tables[table_name]).values(**data))

    
    def read(self, table_name):
        with self.engine.connect() as conn:
            return conn.execute(
                select(self.tables[table_name])
            ).mappings().all()

    
    def update(self, table_name, data, column, value):
        table = self.tables[table_name]
        with self.engine.begin() as conn:
            conn.execute(
                update(table).where(table.c[column] == value).values(**data)
            )

    
    def delete(self, table_name, column, value):
        table = self.tables[table_name]
        with self.engine.begin() as conn:
            conn.execute(
                delete(table).where(table.c[column] == value)
            )

    def close(self):
        self.engine.dispose()