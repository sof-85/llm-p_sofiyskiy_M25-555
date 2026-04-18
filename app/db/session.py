#session.py создает асинхронный engine SQLAlchemy и фабрику сессий

from app.core.config import settings
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker


DATABASE_URL = f"sqlite+aiosqlite:///{settings.sqlite_path}"

engine = create_async_engine(
    DATABASE_URL,
    echo=False,
    future=True,
    pool_pre_ping=True,
)


AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
    autoflush=False,
)

async def get_session():
    """Фабрика сессий"""
    async with AsyncSessionLocal() as session:
        yield session