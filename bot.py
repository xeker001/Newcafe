import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from config import settings
from database import close_db, init_db
from handlers import admin, cart, catalog, favorites, orders, start

async def main():
    if not settings.bot_token:
        raise RuntimeError("BOT_TOKEN muhit o‘zgaruvchisi kiritilishi shart")
    logging.basicConfig(level=settings.log_level, format="%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    await init_db()
    bot = Bot(settings.bot_token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()
    for router in (start.router, catalog.router, cart.router, orders.router, favorites.router, admin.router):
        dp.include_router(router)
    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()
        await close_db()

if __name__ == "__main__":
    asyncio.run(main())
