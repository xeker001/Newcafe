import asyncio
import logging

from aiogram import Bot, Dispatcher

from config import settings
from database import close_db, init_db
from handlers import admin, cart, catalog, favorites, orders, start


async def main() -> None:
    logging.basicConfig(
        level=settings.log_level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
    await init_db()
    bot = Bot(settings.bot_token, parse_mode="HTML")
    dp = Dispatcher()
    dp.include_router(start.router)
    dp.include_router(catalog.router)
    dp.include_router(cart.router)
    dp.include_router(orders.router)
    dp.include_router(favorites.router)
    dp.include_router(admin.router)

    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await close_db()
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
