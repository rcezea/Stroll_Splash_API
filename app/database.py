from dotenv import load_dotenv
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv()

DB: str | None = os.getenv("DATABASE_URL")


class Base(DeclarativeBase):
    pass


engine = create_engine(DB)

Session = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)


def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()
