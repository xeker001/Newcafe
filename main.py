import asyncio
import hashlib
import hmac
import os
import secrets
from decimal import Decimal
from pathlib import Path
from urllib.parse import parse_qs

from aiogram import Bot, Dispatcher
from aiogram.types import WebAppInfo, KeyboardButton, ReplyKeyboardMarkup
from fastapi import FastAPI, Header, HTTPException, Request, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import select, func

from config import settings
from database import init_db, close_db, SessionLocal
from models import Category, Product, ProductImage, CartItem, Order, OrderItem, Customer

BASE = Path(__file__).resolve().parent
app = FastAPI(title="AFIYA API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.mount("/assets", StaticFiles(directory=BASE / "assets"), name="assets")


@app.on_event("startup")
async def startup():
    await init_db()


@app.on_event("shutdown")
async def shutdown():
    await close_db()


@app.get("/", include_in_schema=False)
async def miniapp():
    return FileResponse(BASE / "index.html")


@app.get("/health")
async def health():
    return {"status": "ok", "brand": "AFIYA"}


def verify_init_data(init_data: str) -> dict:
    if not settings.bot_token:
        raise HTTPException(401, "Telegram bot token sozlanmagan")
    parsed = parse_qs(init_data, keep_blank_values=True)
    received_hash = parsed.pop("hash", [""])[0]
    data_check = "\n".join(sorted(f"{key}={values[0]}" for key, values in parsed.items()))
    secret = hmac.new(b"WebAppData", settings.bot_token.encode(), hashlib.sha256).digest()
    calculated = hmac.new(secret, data_check.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(received_hash, calculated):
        raise HTTPException(401, "Telegram ma'lumotlari tasdiqlanmadi")
    import json
    try:
        return json.loads(parsed.get("user", ["{}"])[0])
    except json.JSONDecodeError:
        raise HTTPException(401, "Foydalanuvchi ma'lumoti noto'g'ri")


def admin_authorized(x_admin_token: str | None):
    if not settings.admin_api_token or not x_admin_token or not secrets.compare_digest(x_admin_token, settings.admin_api_token):
        raise HTTPException(401, "Administrator ruxsati yo'q")


@app.get("/api/categories")
async def categories():
    async with SessionLocal() as session:
        rows = (await session.execute(select(Category).where(Category.active == True).order_by(Category.id))).scalars().all()
        return [{"id": r.id, "slug": r.slug, "name": r.name} for r in rows]


@app.get("/api/products")
async def products(category: str | None = None):
    async with SessionLocal() as session:
        stmt = select(Product).where(Product.active == True)
        if category:
            stmt = stmt.join(Category).where(Category.slug == category)
        rows = (await session.execute(stmt.order_by(Product.id))).scalars().all()
        result = []
        for p in rows:
            images = (await session.execute(select(ProductImage).where(ProductImage.product_id == p.id).order_by(ProductImage.sort_order))).scalars().all()
            result.append({"id": p.id, "name": p.name, "description": p.description, "details": p.details,
                           "price": int(p.final_price), "old_price": int(p.price) if p.discount_percent else None,
                           "colors": p.colors, "stock": p.stock,
                           "images": [i.url for i in images], "category_id": p.category_id})
        return result


@app.get("/api/products/{product_id}")
async def product_detail(product_id: int):
    async with SessionLocal() as session:
        p = await session.get(Product, product_id)
        if not p or not p.active:
            raise HTTPException(404, "Mahsulot topilmadi")
        images = (await session.execute(select(ProductImage).where(ProductImage.product_id == p.id).order_by(ProductImage.sort_order))).scalars().all()
        return {"id": p.id, "name": p.name, "description": p.description, "details": p.details,
                "price": int(p.final_price), "colors": p.colors, "stock": p.stock,
                "images": [i.url for i in images]}


@app.post("/api/cart")
async def cart_add(payload: dict, x_telegram_init_data: str = Header(default="")):
    user = verify_init_data(x_telegram_init_data) if x_telegram_init_data else None
    user_id = int(user["id"]) if user else int(payload.get("user_id", 0))
    if not user_id:
        raise HTTPException(400, "Foydalanuvchi aniqlanmadi")
    product_id = int(payload["product_id"])
    quantity = max(1, min(int(payload.get("quantity", 1)), 99))
    async with SessionLocal() as session:
        p = await session.get(Product, product_id)
        if not p or not p.active:
            raise HTTPException(404, "Mahsulot topilmadi")
        item = await session.scalar(select(CartItem).where(CartItem.user_id == user_id, CartItem.product_id == product_id))
        if item:
            item.quantity = min(quantity + item.quantity, p.stock, 99)
        else:
            item = CartItem(user_id=user_id, product_id=product_id, quantity=min(quantity, p.stock))
            session.add(item)
        await session.commit()
        return {"ok": True}


@app.get("/api/cart")
async def cart_get(user_id: int):
    async with SessionLocal() as session:
        rows = (await session.execute(select(CartItem).where(CartItem.user_id == user_id))).scalars().all()
        output, total = [], 0
        for item in rows:
            p = await session.get(Product, item.product_id)
            if p:
                price = int(p.final_price)
                output.append({"product_id": p.id, "name": p.name, "price": price, "quantity": item.quantity, "images": []})
                total += price * item.quantity
        return {"items": output, "total": total}


@app.delete("/api/cart/{product_id}")
async def cart_delete(product_id: int, user_id: int):
    async with SessionLocal() as session:
        item = await session.scalar(select(CartItem).where(CartItem.user_id == user_id, CartItem.product_id == product_id))
        if item:
            await session.delete(item)
            await session.commit()
        return {"ok": True}


@app.post("/api/orders")
async def create_order(payload: dict, x_telegram_init_data: str = Header(default="")):
    user = verify_init_data(x_telegram_init_data) if x_telegram_init_data else None
    user_id = int(payload.get("user_id") or (user or {}).get("id") or 0)
    if not user_id:
        raise HTTPException(400, "Foydalanuvchi aniqlanmadi")
    required = ("full_name", "phone", "region", "district", "address")
    if any(not str(payload.get(k, "")).strip() for k in required):
        raise HTTPException(400, "Majburiy manzil ma'lumotlarini to'ldiring")

    async with SessionLocal() as session:
        rows = (await session.execute(select(CartItem).where(CartItem.user_id == user_id))).scalars().all()
        if not rows:
            raise HTTPException(400, "Savatcha bo‘sh")
        total = Decimal("0")
        snapshots = []
        for item in rows:
            p = await session.get(Product, item.product_id)
            if not p or not p.active or p.stock < item.quantity:
                raise HTTPException(409, f"{p.name if p else 'Mahsulot'} zaxirasi yetarli emas")
            price = p.final_price
            total += price * item.quantity
            snapshots.append((p, item.quantity, price, item))

        number = f"AF-{secrets.token_hex(4).upper()}"
        order = Order(order_number=number, user_id=user_id,
                      customer_name=payload["full_name"].strip(), phone=payload["phone"].strip(),
                      region=payload["region"].strip(), district=payload["district"].strip(),
                      address=payload["address"].strip(), comment=str(payload.get("notes", "")).strip(),
                      payment_method="Naqd", status="Yangi", total=total)
        session.add(order)
        await session.flush()
        for p, qty, price, item in snapshots:
            session.add(OrderItem(order_id=order.id, product_id=p.id, product_name=p.name, quantity=qty, price=price))
            p.stock -= qty
            await session.delete(item)
        customer = await session.scalar(select(Customer).where(Customer.telegram_id == user_id))
        if customer:
            customer.name = payload["full_name"].strip()
            customer.phone = payload["phone"].strip()
        else:
            session.add(Customer(telegram_id=user_id, name=payload["full_name"].strip(), phone=payload["phone"].strip()))
        await session.commit()
        return {"ok": True, "order_number": number, "status": "Yangi", "total": int(total)}


@app.get("/api/orders")
async def user_orders(user_id: int):
    async with SessionLocal() as session:
        rows = (await session.execute(select(Order).where(Order.user_id == user_id).order_by(Order.created_at.desc()))).scalars().all()
        return [{"id": r.id, "order_number": r.order_number, "status": r.status, "total": int(r.total), "created_at": r.created_at.isoformat()} for r in rows]


@app.post("/api/admin/categories")
async def admin_category(payload: dict, x_admin_token: str = Header(default="")):
    admin_authorized(x_admin_token)
    async with SessionLocal() as session:
        existing = await session.scalar(select(Category).where(Category.slug == payload["slug"]))
        if existing:
            raise HTTPException(409, "Kategoriya mavjud")
        session.add(Category(slug=payload["slug"], name=payload["name"]))
        await session.commit()
        return {"ok": True}


@app.post("/api/admin/products")
async def admin_product(payload: dict, x_admin_token: str = Header(default="")):
    admin_authorized(x_admin_token)
    async with SessionLocal() as session:
        category = await session.get(Category, int(payload["category_id"]))
        if not category:
            raise HTTPException(404, "Kategoriya topilmadi")
        p = Product(category_id=category.id, name=payload["name"], description=payload.get("description", ""),
                    details=payload.get("details", ""), price=Decimal(str(payload["price"])),
                    discount_percent=int(payload.get("discount_percent", 0)), colors=payload.get("colors", ""),
                    stock=int(payload.get("stock", 0)), active=bool(payload.get("active", True)))
        session.add(p)
        await session.flush()
        for index, url in enumerate(payload.get("images", [])):
            session.add(ProductImage(product_id=p.id, url=url, sort_order=index))
        await session.commit()
        return {"ok": True, "id": p.id}


@app.patch("/api/admin/products/{product_id}")
async def admin_product_update(product_id: int, payload: dict, x_admin_token: str = Header(default="")):
    admin_authorized(x_admin_token)
    async with SessionLocal() as session:
        p = await session.get(Product, product_id)
        if not p:
            raise HTTPException(404, "Mahsulot topilmadi")
        for field in ("name", "description", "details", "colors", "category_id", "stock", "discount_percent", "active"):
            if field in payload:
                setattr(p, field, payload[field])
        if "price" in payload:
            p.price = Decimal(str(payload["price"]))
        await session.commit()
        return {"ok": True}


@app.patch("/api/admin/orders/{order_id}/status")
async def admin_order_status(order_id: int, payload: dict, x_admin_token: str = Header(default="")):
    admin_authorized(x_admin_token)
    statuses = {"Yangi", "Tasdiqlandi", "Tayyorlanmoqda", "Yetkazilmoqda", "Yetkazildi", "Bekor qilindi"}
    status = payload.get("status")
    if status not in statuses:
        raise HTTPException(400, "Noto'g'ri holat")
    async with SessionLocal() as session:
        order = await session.get(Order, order_id)
        if not order:
            raise HTTPException(404, "Buyurtma topilmadi")
        order.status = status
        await session.commit()
        return {"ok": True, "status": status}


@app.get("/api/admin/orders")
async def admin_orders(x_admin_token: str = Header(default="")):
    admin_authorized(x_admin_token)
    async with SessionLocal() as session:
        rows = (await session.execute(select(Order).order_by(Order.created_at.desc()))).scalars().all()
        return [{"id": r.id, "order_number": r.order_number, "customer_name": r.customer_name,
                 "phone": r.phone, "region": r.region, "district": r.district, "address": r.address,
                 "status": r.status, "total": int(r.total)} for r in rows]


@app.get("/api/admin/stats")
async def admin_stats(x_admin_token: str = Header(default="")):
    admin_authorized(x_admin_token)
    async with SessionLocal() as session:
        products = await session.scalar(select(func.count()).select_from(Product))
        orders = await session.scalar(select(func.count()).select_from(Order))
        revenue = await session.scalar(select(func.coalesce(func.sum(Order.total), 0)).where(Order.status == "Yetkazildi"))
        return {"products": products or 0, "orders": orders or 0, "delivered_revenue": int(revenue or 0)}
