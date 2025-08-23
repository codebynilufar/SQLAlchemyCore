import os
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, DateTime, func
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    database = os.getenv("DB_NAME")
    return create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}")

if __name__ == "__main__":
    try:
        engine = get_connection()
        metadata = MetaData()

        users = Table(
            "users",
            metadata,
            Column("id", Integer, primary_key=True, autoincrement=True),
            Column("name", String(100), nullable=False),
            Column("email", String(100), unique=True, nullable=False),
            Column("created_at", DateTime, server_default=func.now())
        )

        metadata.create_all(engine)
        print("'users' table created!")
    except Exception as ex:
        print("Error:", ex)
