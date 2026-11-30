import logging

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

from database import SessionLocal
from models import Customer

router = Router(name="start")


def main_menu() -> ReplyKeyboardMarkup:
    buttons = [
        [KeyboardButton(text="🛍 Katalog")],
        [KeyboardButton(text="✨ Yangi kolleksiya")],
        [KeyboardButton(text="🔥 Chegirmalar")],
        [KeyboardButton(text="🛒 Savatcha")],
        [KeyboardButton(text="📦 Buyurtmalarim")],
        [KeyboardButton(text="❤️ Sevimlilar")],
        [KeyboardButton(text="📞 Aloqa")],
        [KeyboardButton(text="ℹ️ Biz haqimizda")],
    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)


WELCOME = """Assalomu alaykum! AFIYA olamiga xush kelibsiz.

Siz uchun nafislik, sifat va qulaylikni birlashtirgan hijob va ro‘mollar kolleksiyasi.

AFIYA – har bir nafislikning o‘z tarixi bor."""


@router.message(CommandStart())
async def start(message: Message) -> None:
    async with SessionLocal() as session:
        customer = await session.scalar(Customer.__table__.select().where(Customer.telegram_id == message.from_user.id).limit(1))
        if customer is None:
            session.add(Customer(telegram_id=message.from_user.id, username=message.from_user.username))
            await session.commit()
    await message.answer(WELCOME, reply_markup=main_menu())


@router.message()
async def main_menu_router(message: Message) -> None:
    text = (message.text or "").strip()
    if text == "🛍 Katalog":
        await message.answer("📚 AFIYA katalogi", reply_markup=catalog_main_keyboard())
    elif text == "✨ Yangi kolleksiya":
        await message.answer("✨ Yangi kolleksiya tez orada yangilanadi.")
    elif text == "🔥 Chegirmalar":
        await message.answer("🔥 Joriy chegirmalar katalogda ko‘rsatiladi.")
    elif text == "📞 Aloqa":
        await message.answer("📞 Aloqa: admin @afiyaa_support")
    elif text == "ℹ️ Biz haqimizda":
        await message.answer("AFIYA — nafislik, sifat va zamonaviylik uyg‘unligi.")


def catalog_main_keyboard():
    from keyboards.inline import catalog_categories_keyboard
    return catalog_categories_keyboard()
