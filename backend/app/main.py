import os
import warnings
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import users, properties
from app.database import init_db

# suppress the known pydantic v2 config-name warning emitted during imports
warnings.filterwarnings(
    "ignore",
    message=r".*Valid config keys have changed in V2.*",
    category=UserWarning,
    module=r"pydantic\._internal\._config",
)

# load .env from project root (c:\backend/.env)
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)

app = FastAPI()

# allow a single origin or comma-separated list via .env FRONTEND_ORIGINS
_frontend_env = os.getenv(
    "FRONTEND_ORIGINS",
    "https://ashinity-real-estate-frontend-web.vercel.app",
)
# support comma-separated list
origins = [o.strip() for o in _frontend_env.split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router, prefix="/api")
app.include_router(properties.router, prefix="/api")

@app.on_event("startup")
def on_startup():
    # create tables if they don't exist (development). Use Alembic for production migrations.
    init_db()

@app.get("/api/health")
def health():
    return {"status": "ok"}
