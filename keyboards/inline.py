from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from models import CartItem


def catalog_categories_keyboard() -> InlineKeyboardMarkup:
    categories = [
        ("klassik_hijoblar", "Klassik hijoblar"),
        ("premium_hijoblar", "Premium hijoblar"),
        ("ipak_romollar", "Ipak ro‘mollar"),
        ("sharf_va_sharflar", "Sharf va sharflar"),
        ("kundalik_romollar", "Kundalik ro‘mollar"),
        ("aksessuarlar", "Aksessuarlar"),
    ]
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"👑 {name}", callback_data=f"cat:{slug}")] for slug, name in categories
    ])


def cart_keyboard(items: list[CartItem], total: int) -> InlineKeyboardMarkup:
    rows = []
    for item in items:
        rows.append([
            InlineKeyboardButton(text="➖", callback_data=f"cart:dec:{item.id}"),
            InlineKeyboardButton(text=f"#{item.id}", callback_data="noop"),
            InlineKeyboardButton(text="➕", callback_data=f"cart:inc:{item.id}"),
            InlineKeyboardButton(text="🗑", callback_data=f"cart:remove:{item.id}"),
        ])
    rows.append([InlineKeyboardButton(text="✅ Rasmiylashtirish", callback_data="cart:checkout")])
    rows.append([InlineKeyboardButton(text="🧹 Savatchani tozalash", callback_data="cart:clear")])
    return InlineKeyboardMarkup(inline_keyboard=rows)
