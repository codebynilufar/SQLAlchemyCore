import os
from sqlalchemy import create_engine, MetaData, Table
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

    with engine.begin() as conn:
        conn.execute(users.insert().values(name="Vali", email="vali@example.com"))
        conn.execute(users.insert().values(name="Ali", email="ali@example.com"))
        print("Ma’lumotlar qo‘shildi!")
