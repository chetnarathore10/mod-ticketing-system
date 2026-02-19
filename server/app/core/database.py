from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

# Ensure psycopg2 returns UUID columns as python uuid.UUID (not str) so composite keys
# like (project_id, user_id) match and "sentinel values" error is avoided
try:
    import psycopg2.extras
    psycopg2.extras.register_uuid()
except Exception:
    pass

engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

from app.models.base import Base
