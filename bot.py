import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, WebAppInfo

from config import settings
from database import init_db, close_db

logging.basicConfig(level=settings.log_level)


def menu_keyboard():
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text="🛍 Do‘kon")],
        [KeyboardButton(text="📦 Kategoriyalar")],
        [KeyboardButton(text="🛒 Savatcha")],
        [KeyboardButton(text="📋 Buyurtmalarim")],
        [KeyboardButton(text="📞 Aloqa")],
        [KeyboardButton(text="ℹ️ Biz haqimizda")],
    ], resize_keyboard=True)


async def start(message: Message):
    rows = [[KeyboardButton(text="🛍 Do‘kon", web_app=WebAppInfo(url=settings.mini_app_url))]] if settings.mini_app_url else []
    await message.answer(
        "Assalomu alaykum! <b>AFIYA – HIJAB &amp; SCARF</b> do‘koniga xush kelibsiz.\n\n"
        "Elegance in every detail.",
        reply_markup=ReplyKeyboardMarkup(keyboard=rows + menu_keyboard().keyboard, resize_keyboard=True) if rows else menu_keyboard()
    )


async def main_menu(message: Message):
    text = (message.text or "").strip()
    responses = {
        "🛍 Do‘kon": "Do‘konni ochish uchun Mini App tugmasini bosing.",
        "📦 Kategoriyalar": "Hijoblar • Sharf va ro‘mollar • Magnitli hijob qisqichlari • Hijob ignalari • Hijob aksessuarlari",
        "🛒 Savatcha": "Savatchani ko‘rish uchun AFIYA Mini Appni oching.",
        "📋 Buyurtmalarim": "Buyurtmalar tarixi Mini App profilida ko‘rinadi.",
        "📞 Aloqa": f"@{settings.contact_username}" if settings.contact_username else "Administrator bilan bog‘lanish",
        "ℹ️ Biz haqimizda": "AFIYA – zamonaviy, nafis hijob va aksessuarlar do‘koni. Elegance in every detail.",
    }
    await message.answer(responses.get(text, "Iltimos, menyudan bo‘limni tanlang."))


async def run():
    if not settings.bot_token:
        raise RuntimeError("BOT_TOKEN muhit o‘zgaruvchisida sozlanmagan")
    await init_db()
    bot = Bot(settings.bot_token)
    dp = Dispatcher()
    dp.message.register(start, CommandStart())
    dp.message.register(main_menu, F.text)
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
        await close_db()


if __name__ == "__main__":
    asyncio.run(run())
