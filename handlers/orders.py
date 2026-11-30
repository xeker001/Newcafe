from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message

from database import SessionLocal
from models import CartItem, Customer, Order, OrderItem, Product
from services.notifications import notify_admins
from utils.validators import validate_name, validate_phone

router = Router(name="orders")


class Checkout(StatesGroup):
    name = State()
    phone = State()
    address = State()
    region = State()
    comment = State()


@router.callback_query(F.data == "cart:checkout")
async def start_checkout(callback: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await state.set_state(Checkout.name)
    await callback.message.answer("👤 Buyurtma egasining ism-familiyasini kiriting:")


@router.message(Checkout.name)
async def checkout_name(message: Message, state: FSMContext) -> None:
    if not validate_name(message.text):
        await message.answer("Iltimos, ism-familiyani 3 belgidan kam bo‘lmagan qilib kiriting.")
        return
    await state.update_data(name=message.text.strip())
    await state.set_state(Checkout.phone)
    await message.answer("📱 Telefon raqamingizni kiriting (masalan: +998901234567):")


@router.message(Checkout.phone)
async def checkout_phone(message: Message, state: FSMContext) -> None:
    if not validate_phone(message.text):
        await message.answer("Telefon raqami noto‘g‘ri. Namuna: +998901234567")
        return
    await state.update_data(phone=message.text.strip())
    await state.set_state(Checkout.address)
    await message.answer("📍 Yetkazib berish manzilini kiriting:")


@router.message(Checkout.address)
async def checkout_address(message: Message, state: FSMContext) -> None:
    if not message.text or len(message.text.strip()) < 5:
        await message.answer("Manzilni batafsil kiriting.")
        return
    await state.update_data(address=message.text.strip())
    await state.set_state(Checkout.region)
    await message.answer("🏙 Hudud/shaharni kiriting:")


@router.message(Checkout.region)
async def checkout_region(message: Message, state: FSMContext) -> None:
    if not message.text or len(message.text.strip()) < 2:
        await message.answer("Hudud yoki shahar nomini kiriting.")
        return
    await state.update_data(region=message.text.strip())
    await state.set_state(Checkout.comment)
    await message.answer("✍️ Qo‘shimcha izoh (yo‘q bo‘lsa “yo‘q” deb yozing):")


@router.message(Checkout.comment)
async def checkout_finish(message: Message, state: FSMContext) -> None:
    data = await state.get_data()
    comment = "" if (message.text or "").strip().lower() in {"yo'q", "yoq", "yox", "no"} else (message.text or "").strip()
    async with SessionLocal() as session:
        cart_rows = (await session.execute(CartItem.__table__.select().where(CartItem.user_id == message.from_user.id))).all()
        cart_items = [r[0] for r in cart_rows]
        if not cart_items:
            await message.answer("Savatcha bo‘sh.")
            await state.clear()
            return
        total = 0
        snapshots = []
        for item in cart_items:
            product = await session.get(Product, item.product_id)
            if not product or not product.active or product.stock < item.quantity:
                await message.answer(f"“{product.name if product else 'Mahsulot'}” zaxirasi yetarli emas.")
                await state.clear()
                return
            price = int(product.final_price)
            total += price * item.quantity
            snapshots.append((product, item.quantity, price))

        import secrets, datetime
        order_number = f"AF-{datetime.datetime.utcnow():%Y%m%d}-" + secrets.token_hex(3).upper()
        order = Order(order_number=order_number, user_id=message.from_user.id,
                      customer_name=data["name"], phone=data["phone"], address=data["address"],
                      region=data["region"], comment=comment, status="New", total=total)
        session.add(order)
        await session.flush()
        for product, qty, price in snapshots:
            session.add(OrderItem(order_id=order.id, product_id=product.id, product_name=product.name, quantity=qty, price=price))
            product.stock -= qty
        for item in cart_items:
            await session.delete(item)
        await session.commit()

        customer = await session.scalar(Customer.__table__.select().where(Customer.telegram_id == message.from_user.id).limit(1))
        if customer:
            customer.name = data["name"]
            customer.phone = data["phone"]
            await session.commit()

    await state.clear()
    await message.answer(f"✅ Buyurtma qabul qilindi!\n🧾 Buyurtma raqami: <b>{order_number}</b>
Holat: Yangi")
    await notify_admins(message.bot, f"🆕 Yangi buyurtma <b>{order_number}</b>\nJami: {total:,} UZS\nMijoz: {data['name']}\nTelefon: {data['phone']}\nManzil: {data['region']}, {data['address']}")
