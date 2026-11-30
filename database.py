from pathlib import Path
from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from config import settings
from models import Base, Category, Product

DATABASE_URL = settings.database_url
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql+asyncpg://", 1)
elif DATABASE_URL.startswith("postgresql://"):
    DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://", 1)

engine = create_async_engine(DATABASE_URL, echo=False, pool_pre_ping=True)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with SessionLocal() as session:
        yield session


async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with SessionLocal() as session:
        seed = [
            ("klassik_hijoblar", "Klassik hijoblar"),
            ("premium_hijoblar", "Premium hijoblar"),
            ("ipak_romollar", "Ipak ro‘mollar"),
            ("sharf_va_sharflar", "Sharf va sharflar"),
            ("kundalik_romollar", "Kundalik ro‘mollar"),
            ("aksessuarlar", "Aksessuarlar"),
        ]
        for slug, name in seed:
            if not await session.scalar(Category.__table__.select().where(Category.slug == slug).limit(1)):
                session.add(Category(slug=slug, name=name))
        await session.commit()
