# app/core/config.py
from pathlib import Path
from dotenv import load_dotenv
import os

# Carga .env desde la raíz del repo
ENV_PATH = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=ENV_PATH)

# --- JWT / Auth ---
SECRET_KEY = os.getenv("SECRET_KEY", "change_me_in_prod")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "480"))

# --- DB ---
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./geosort_control.db")

# --- CORS (opcional, para usarlo en tu middleware) ---
CORS_ORIGINS = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:5173,http://127.0.0.1:5173,http://localhost:8081"
).split(",")
