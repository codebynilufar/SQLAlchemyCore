import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

# Connecting to database

def get_connection():
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST") 
    port = os.getenv("DB_PORT")
    database = os.getenv("DB_NAME")
    return create_engine(
        f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}"
    )


if __name__ == "__main__":
    try:
        engine = get_connection()
        print("Connection successful!")
    except Exception :
        print("Connection failed:", Exception)
