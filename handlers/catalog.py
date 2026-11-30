from aiogram import F, Router
from aiogram.types import CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, InputMediaPhoto

from database import SessionLocal
from models import Category, Product

router = Router(name="catalog")


@router.callback_query(F.data.startswith("cat:"))
async def show_category(callback: CallbackQuery) -> None:
    slug = callback.data.split(":", 1)[1]
    async with SessionLocal() as session:
        category = await session.scalar(Category.__table__.select().where(Category.slug == slug).limit(1))
        if category is None:
            await callback.answer("Kategoriya topilmadi", show_alert=True)
            return
        products = (await session.execute(Product.__table__.select().where(Product.category_id == category.id, Product.active == True).limit(50))).all()
    if not products:
        await callback.answer("Hozircha mahsulot yo‘q", show_alert=True)
        return
    for row in products:
        product = await resolve_product(row)
        await send_product_card(callback, product)


async def resolve_product(row):
    return row[0]


async def send_product_card(callback: CallbackQuery, product: Product) -> None:
    price = int(product.final_price)
    old = f"\n<del>{int(product.price):,}</del> UZS" if product.discount_percent else ""
    text = (
        f"<b>{product.name}</b>\n"
        f"{product.description}\n"
        f"💰 {price:,} UZS{old}\n"
        f"🎨 Ranglar: {product.colors or 'Ko‘rsatilmagan'}\n"
        f"📏 O‘lchamlar: {product.sizes or 'Bir o‘lcham'}\n"
        f"🧵 Material: {product.material or 'Ko‘rsatilmagan'}\n"
        f"📦 Qoldiq: {product.stock}\n"
        f"🆔 Mahsulot #{product.id}"
    )
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Savatchaga", callback_data=f"cart:add:{product.id}"),
         InlineKeyboardButton(text="❤️ Sevimlilar", callback_data=f"fav:add:{product.id}")],
        [InlineKeyboardButton(text="⬅️ Katalogga qaytish", callback_data="catalog:back")]
    ])
    if product.photo_file_id:
        await callback.message.answer_photo(product.photo_file_id, caption=text, reply_markup=keyboard)
    else:
        await callback.message.answer(text, reply_markup=keyboard)


@router.callback_query(F.data == "catalog:back")
async def back(callback: CallbackQuery) -> None:
    from keyboards.inline import catalog_categories_keyboard
    await callback.message.answer("📚 Bo‘limni tanlang:", reply_markup=catalog_categories_keyboard())
