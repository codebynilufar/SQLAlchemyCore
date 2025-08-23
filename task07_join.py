import os
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, ForeignKey, select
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

    posts = Table(
        "posts",
        metadata,
        Column("id", Integer, primary_key=True, autoincrement=True),
        Column("title", String(200)),
        Column("user_id", Integer, ForeignKey("users.id"))
    )

    metadata.create_all(engine)

    with engine.begin() as conn:
        
        conn.execute(posts.insert().values(title="My first post", user_id=1))
        conn.execute(posts.insert().values(title="Second post", user_id=1))

     
        stmt = select(users.c.name, posts.c.title).join(posts, users.c.id == posts.c.user_id)
        results = conn.execute(stmt)

        for row in results:
            print(row)
