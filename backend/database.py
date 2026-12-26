from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase

from backend.config import DATABASE_URL

engine=create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

sesion=sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

class Base(DeclarativeBase):
    pass


def get_db():
    db=sesion()

    try:
        yield db
    finally:
        db.close()