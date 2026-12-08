import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import DeclarativeBase, sessionmaker


#Load environment variables from the project root.
ENV_PATH = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(ENV_PATH)


#Configure the PostgreSQL connection.
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    host="127.0.0.1",
    port=5432,
    database=os.environ["POSTGRES_DB"]
)


#Create the database engine.
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)


#Configure database sessions.
SessionLocal = sessionmaker(bind=engine)


#Base class for SQLAlchemy models.
class Base(DeclarativeBase):
    pass


#Provide and close database sessions.
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()