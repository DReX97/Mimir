from .database import Base, engine
from . import models


#Create the PostgreSQL tables from SQLAlchemy models.
def init_db():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("Database tables created successfully.")