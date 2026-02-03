from dependency_injector import containers, providers
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from app.core.config import settings


class DatabaseContainer(containers.DeclarativeContainer):
    engine = providers.Singleton(
        create_async_engine,
        url=f"postgresql+asyncpg://{settings.DATABASE_USER}:{settings.DATABASE_PASSWORD}@{settings.DATABASE_ADDRESS}/{settings.DATABASE_NAME}",
        pool_size=20,
        max_overflow=10,
        pool_timeout=30,
        pool_recycle=3600,
        pool_pre_ping=True,
    )

    session_factory = providers.Singleton(
        async_sessionmaker, bind=engine, expire_on_commit=False, autoflush=False
    )
