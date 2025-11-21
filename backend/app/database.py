import os
import urllib.parse
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Read DATABASE_URL from environment; try to auto-build a Postgres URL from POSTGRES_* vars;
# fall back to a local SQLite file for development if nothing Postgres-related is provided.
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    pg_user = os.getenv("POSTGRES_USER")
    pg_db = os.getenv("POSTGRES_DB")
    if pg_user and pg_db:
        pg_pass = os.getenv("POSTGRES_PASSWORD", "")
        pg_host = os.getenv("POSTGRES_HOST", "localhost")
        pg_port = os.getenv("POSTGRES_PORT", "5432")
        user = urllib.parse.quote_plus(pg_user)
        pwd = urllib.parse.quote_plus(pg_pass)
        if pg_pass:
            DATABASE_URL = f"postgresql://{user}:{pwd}@{pg_host}:{pg_port}/{pg_db}"
        else:
            DATABASE_URL = f"postgresql://{user}@{pg_host}:{pg_port}/{pg_db}"
    else:
        DATABASE_URL = "sqlite:///./dev.db"

# psycopg URL compatibility fix (if you use Heroku-style 'postgres://')
if isinstance(DATABASE_URL, str) and DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

# sqlite needs check_same_thread
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

# create engine; pool_pre_ping avoids stale connections for Postgres
engine = create_engine(DATABASE_URL, connect_args=connect_args, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dependency for FastAPI endpoints
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# convenience to create tables (dev only; use migrations for prod)
def init_db():
    Base.metadata.create_all(bind=engine)
