import os
from sqlalchemy import create_engine, MetaData, Table, select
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
    engine = get_connection()
    metadata = MetaData()
    users = Table("users", metadata, autoload_with=engine)

    with engine.connect() as conn:
        result = conn.execute(select(users))
        for row in result:
            print(row)
