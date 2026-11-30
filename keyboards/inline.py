from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
CATEGORIES=[("klassik_hijoblar","Klassik hijoblar"),("premium_hijoblar","Premium hijoblar"),("ipak_romollar","Ipak ro‘mollar"),("sharf_va_sharflar","Sharf va sharflar"),("kundalik_romollar","Kundalik ro‘mollar"),("aksessuarlar","Aksessuarlar")]
def catalog_categories_keyboard(): return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=f"👑 {name}",callback_data=f"cat:{slug}")] for slug,name in CATEGORIES])
def cart_keyboard(items,total): return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="✅ Buyurtma berish",callback_data="cart:checkout")],[InlineKeyboardButton(text="🧹 Savatchani tozalash",callback_data="cart:clear")]])
