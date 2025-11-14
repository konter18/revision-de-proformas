# app/db/database.py
from sqlmodel import SQLModel, create_engine
from app.core import config  # <- usa DATABASE_URL desde config.py

engine = create_engine(
    config.DATABASE_URL,
    echo=True,  # si quieres, también puedes leer esto desde .env
    connect_args={"check_same_thread": False}
    if config.DATABASE_URL.startswith("sqlite")
    else {},
)

def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(engine)
