from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.config import settings
from app.core.logging import get_logger

logger = get_logger(__name__)


engine = create_engine(
    settings.database_url,
    pool_size=settings.DB_POOL_SIZE,
    max_overflow=settings.DB_MAX_OVERFLOW,
    pool_timeout=settings.DB_POOL_TIMEOUT,
    pool_recycle=settings.DB_POOL_RECYCLE,
    pool_pre_ping=True,
    echo=settings.DB_ECHO,
)


SessionLocal = sessionmaker(
    bind=engine,
    class_=Session,
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
)


def get_db() -> Generator[Session, None, None]:
    """
    FastAPI dependency that provides a database session.

    A new session is created for each request and closed afterward.

    Example:
        @router.get("/repositories")
        def get_repositories(db: Session = Depends(get_db)):
            ...
    """

    db = SessionLocal()

    try:
        yield db

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def check_database_connection() -> bool:
    """
    Check whether PostgreSQL is reachable.

    Useful for health checks and application startup validation.
    """

    from sqlalchemy import text

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return True

    except Exception:
        logger.exception("database_connection_failed")
        return False


def close_database_connection() -> None:
    """
    Dispose of the SQLAlchemy connection pool.

    Call during application shutdown.
    """
    engine.dispose()
    logger.info("database_connection_pool_disposed")