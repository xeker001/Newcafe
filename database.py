from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from config import settings
from models import Base, Category
url=settings.database_url
if url.startswith("postgres://"): url=url.replace("postgres://", "postgresql+asyncpg://", 1)
elif url.startswith("postgresql://"): url=url.replace("postgresql://", "postgresql+asyncpg://", 1)
engine=create_async_engine(url, echo=False, pool_pre_ping=True)
SessionLocal=async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

async def init_db():
    async with engine.begin() as conn: await conn.run_sync(Base.metadata.create_all)
    async with SessionLocal() as session:
        for slug,name in [("klassik_hijoblar","Klassik hijoblar"),("premium_hijoblar","Premium hijoblar"),("ipak_romollar","Ipak ro‘mollar"),("sharf_va_sharflar","Sharf va sharflar"),("kundalik_romollar","Kundalik ro‘mollar"),("aksessuarlar","Aksessuarlar")]:
            if not await session.scalar(select(Category.id).where(Category.slug==slug)): session.add(Category(slug=slug,name=name))
        await session.commit()
async def close_db(): await engine.dispose()
