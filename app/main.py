from fastapi import FastAPI
from app.db.database import create_db_and_tables
from app.api.routes import auth, users  # cuando creemos users.py

app = FastAPI(title="Geosort Control API")

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(auth.router, prefix="", tags=["Auth"])
app.include_router(users.router, prefix="/users", tags=["Users"])
