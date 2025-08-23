import os
from sqlalchemy import create_engine, MetaData, Table, update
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
        stmt = update(users).where(users.c.name == "Ali").values(name="Ali Updated")
        conn.execute(stmt)
        print("Ma’lumot yangilandi!")
