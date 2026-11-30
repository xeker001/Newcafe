from aiogram import F, Router
from aiogram.types import CallbackQuery

from database import SessionLocal
from models import Favorite, Product

router = Router(name="favorites")


@router.callback_query(F.data.startswith("fav:"))
async def favorite_actions(callback: CallbackQuery) -> None:
    action, product_id = callback.data.split(":")[1:]
    async with SessionLocal() as session:
        if action == "add":
            exists = await session.scalar(Favorite.__table__.select().where(Favorite.user_id == callback.from_user.id, Favorite.product_id == int(product_id)).limit(1))
            if not exists:
                session.add(Favorite(user_id=callback.from_user.id, product_id=int(product_id)))
                await session.commit()
            await callback.answer("Sevimlilarga qo‘shildi")
        else:
            item = await session.scalar(Favorite.__table__.select().where(Favorite.user_id == callback.from_user.id, Favorite.product_id == int(product_id)).limit(1))
            if item:
                await session.delete(item)
                await session.commit()
            await callback.answer("Sevimlilardan olib tashlandi")
