from aiogram import F, Router
from aiogram.types import CallbackQuery

from database import SessionLocal
from models import CartItem, Product

router = Router(name="cart")


@router.callback_query(F.data.startswith("cart:"))
async def cart_actions(callback: CallbackQuery) -> None:
    parts = (callback.data or "").split(":")
    action = parts[1]
    async with SessionLocal() as session:
        if action == "add" and len(parts) == 3:
            product_id = int(parts[2])
            product = await session.get(Product, product_id)
            if not product or not product.active or product.stock < 1:
                await callback.answer("Mahsulot mavjud emas", show_alert=True)
                return
            item = await session.scalar(CartItem.__table__.select().where(CartItem.user_id == callback.from_user.id, CartItem.product_id == product_id).limit(1))
            if item:
                item.quantity = min(item.quantity + 1, product.stock)
            else:
                session.add(CartItem(user_id=callback.from_user.id, product_id=product_id, quantity=1))
            await session.commit()
            await callback.answer("Savatchaga qo‘shildi")
        elif action in {"inc", "dec", "remove"}:
            item_id = int(parts[2])
            item = await session.get(CartItem, item_id)
            if item and item.user_id == callback.from_user.id:
                if action == "remove":
                    await session.delete(item)
                elif action == "inc":
                    product = await session.get(Product, item.product_id)
                    if product and item.quantity < product.stock:
                        item.quantity += 1
                elif action == "dec":
                    if item.quantity <= 1:
                        await session.delete(item)
                    else:
                        item.quantity -= 1
                await session.commit()
    await show_cart(callback)


async def show_cart(callback: CallbackQuery) -> None:
    from keyboards.inline import cart_keyboard
    async with SessionLocal() as session:
        rows = (await session.execute(CartItem.__table__.select().where(CartItem.user_id == callback.from_user.id))).all()
        items = [r[0] for r in rows]
        total = 0
        lines = ["🛒 <b>Savatcha</b>"]
        for item in items:
            product = await session.get(Product, item.product_id)
            if product:
                subtotal = int(product.final_price) * item.quantity
                total += subtotal
                lines.append(f"• {product.name} × {item.quantity} — {subtotal:,} UZS")
        if not items:
            lines.append("Savatcha bo‘sh.")
    await callback.message.answer("\n".join(lines) + (f"\n\n<b>Jami: {total:,} UZS</b>" if items else ""), reply_markup=cart_keyboard(items, total), parse_mode="HTML")
