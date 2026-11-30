from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from config import settings
from models import Base, Category, Product, ProductImage

url = settings.database_url
if url.startswith("postgres://"):
    url = url.replace("postgres://", "postgresql+asyncpg://", 1)
elif url.startswith("postgresql://"):
    url = url.replace("postgresql://", "postgresql+asyncpg://", 1)

engine = create_async_engine(url, echo=False, pool_pre_ping=True)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

CATEGORIES = [
    ("hijoblar", "Hijoblar"),
    ("sharf-va-romollar", "Sharf va ro‘mollar"),
    ("magnitli-hijob-qisqichlari", "Magnitli hijob qisqichlari"),
    ("hijob-iginalari", "Hijob ignalari"),
    ("hijob-aksessuarlari", "Hijob aksessuarlari"),
    ("yangi-kolleksiya", "Yangi kolleksiya"),
    ("chegirmalar", "Chegirmalar"),
]

SEED_PRODUCTS = [
    ("magnitli-hijob-qisqichlari", "Magnitli hijob qisqichlari", "O‘rashni kuchlamaydigan, kiyimga iz qoldirmaydigan magnitli qisqichlar.", 49000, "Qora, bej, oltin", "/assets/magnetic-hijab-pins.svg", 25),
    ("hijob-iginalari", "Hijob ignalari", "Shaffof qutida tartibli, qiyinchliksiz kiyish uchun nozik ignalar.", 29000, "Shaffof, qora, tilla", "/assets/hijab-sewing-pins.svg", 40),
    ("hijoblar", "Zamonaviy qora hijob", "Silliq matodan tayyorlangan, kundalik kiyim uchun qulay qora hijob.", 189000, "Qora", "/assets/black-hijab-fashion.svg", 18),
]


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    async with SessionLocal() as session:
        category_map = {}
        for slug, name in CATEGORIES:
            category = await session.scalar(select(Category).where(Category.slug == slug))
            if category is None:
                category = Category(slug=slug, name=name)
                session.add(category)
                await session.flush()
            category_map[slug] = category
        for cat_slug, name, description, price, colors, image, stock in SEED_PRODUCTS:
            existing = await session.scalar(select(Product).where(Product.name == name))
            if existing is None:
                product = Product(category_id=category_map[cat_slug].id, name=name, description=description,
                                  details="Zamonaviy, qulay va aksessuarlar bilan moslashtirilgan.", price=price,
                                  discount_percent=0, colors=colors, stock=stock)
                session.add(product)
                await session.flush()
                session.add(ProductImage(product_id=product.id, url=image, sort_order=0))
        await session.commit()


async def close_db():
    await engine.dispose()
