"""Configuração do banco de dados."""
from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import sessionmaker, Session
from typing import AsyncGenerator, Iterator

from config.settings import settings


# Engine síncrono para SQLite
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {},
    echo=False
)

# Session factory síncrona
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Iterator[Session]:
    """Retorna uma sessão do banco de dados síncrona."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Para evolução futura com async
async_engine = None
AsyncSessionLocal = None

if "sqlite+aiosqlite" in settings.DATABASE_URL or "postgresql+asyncpg" in settings.DATABASE_URL:
    async_engine = create_async_engine(
        settings.DATABASE_URL.replace("sqlite://", "sqlite+aiosqlite://"),
        echo=False
    )
    AsyncSessionLocal = async_sessionmaker(
        async_engine, class_=AsyncSession, expire_on_commit=False
    )


async def get_async_db() -> AsyncGenerator[AsyncSession, None]:
    """Retorna uma sessão do banco de dados assíncrona."""
    if AsyncSessionLocal is None:
        raise RuntimeError("Async database não configurado")
    async with AsyncSessionLocal() as session:
        yield session

