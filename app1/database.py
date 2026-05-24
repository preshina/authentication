from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app1.adapter.orm import Base

DATABASE_URL = "sqlite:///C:/Users/dell/Desktop/Auth" \
    "/testing.db"

engine = create_engine(
    DATABASE_URL,
    echo=True,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)
Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
