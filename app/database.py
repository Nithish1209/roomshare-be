import os
from collections.abc import Generator
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_HOST = os.getenv("RDSHOST") or os.getenv(
    "DATABASE_HOST", "roomshare-db.cfyoqk4sk2w6.eu-north-1.rds.amazonaws.com"
)
DATABASE_PORT = os.getenv("DATABASE_PORT", "5432")
DATABASE_NAME = os.getenv("DATABASE_NAME", "postgres")
DATABASE_USER = os.getenv("DATABASE_USER", "postgres")
DATABASE_PASSWORD = os.getenv("DATABASE_PASSWORD", "room1234")
SSL_ROOT_CERT = os.getenv(
    "DATABASE_SSL_ROOT_CERT", str(BASE_DIR / "global-bundle.pem")
)


def _build_database_url() -> str:
    return (
        f"postgresql+psycopg2://{DATABASE_USER}:{DATABASE_PASSWORD}"
        f"@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}"
    )


engine = create_engine(
    _build_database_url(),
    connect_args={
        "sslmode": "verify-full",
        "sslrootcert": SSL_ROOT_CERT,
    },
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
