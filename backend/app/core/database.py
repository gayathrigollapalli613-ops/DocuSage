from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import declarative_base, sessionmaker

from app.core.config import settings


# Create the database connection URL safely
DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=settings.TIDB_USER,
    password=settings.TIDB_PASSWORD,
    host=settings.TIDB_HOST,
    port=settings.TIDB_PORT,
    database=settings.TIDB_DATABASE
)


# Create the SQLAlchemy engine
engine = create_engine(
    DATABASE_URL,
    connect_args={
        "ssl_verify_cert": True,
        "ssl_verify_identity": True
    },
    pool_pre_ping=True,
    pool_recycle=300,
    echo=settings.DB_ECHO
)


# Create database sessions
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Base class for future database models
Base = declarative_base()


def get_db():
    """Provide a database session for each API request."""

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()