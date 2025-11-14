# app/core/config.py
from pathlib import Path
from dotenv import load_dotenv
import os

# === .env ===
ENV_PATH = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=ENV_PATH)

# === Base dirs ===
REPO_ROOT = Path(__file__).resolve().parents[2]
DB_DIR = REPO_ROOT / "app" / "database"          # <- carpeta para la DB
DB_DIR.mkdir(parents=True, exist_ok=True)        # crea si no existe

# === Auth ===
SECRET_KEY = os.getenv("SECRET_KEY", "change_me_in_prod")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "480"))

# === Database URL ===
# Si viene de .env la usamos tal cual; si no, construimos una ruta ABSOLUTA dentro de app/database/
DEFAULT_SQLITE_PATH = (DB_DIR / "geosort_control.db").as_posix()
DATABASE_URL = os.getenv("DATABASE_URL") or f"sqlite:///{DEFAULT_SQLITE_PATH}"

# === CORS (opcional) ===
CORS_ORIGINS = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:5173,http://127.0.0.1:5173,http://localhost:8081"
).split(",")
