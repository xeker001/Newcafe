# AFIYA — Hijab & Scarf Telegram Shop

AFIYA uchun Telegram bot, Mini App, FastAPI, PostgreSQL/SQLite va administrator API.

## Lokal ishga tushirish

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python bot.py
```

FastAPI/APIni alohida terminalda ishga tushirish:

```bash
uvicorn main:app --host 0.0.0.0 --port 8080
```

## Muhit o‘zgaruvchilari

- `BOT_TOKEN` — majburiy BotFather tokeni.
- `ADMIN_IDS` — vergul bilan ajratilgan Telegram admin IDlari.
- `ADMIN_API_TOKEN` — admin API so‘rovlari uchun uzun tasodifiy token.
- `DATABASE_URL` — PostgreSQL yoki SQLite URL.
- `MINI_APP_URL` — Mini App HTTPS manzili.
- `CONTACT_USERNAME` — aloqa username’i, @-siz.

## Railway

1. PostgreSQL servisini loyiha bilan ulang.
2. Railway Variables ichiga environment qiymatlarini kiriting.
3. Web servis start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
4. Botni Worker servisida `python bot.py` orqali ishga tushiring.
5. Bir token uchun faqat bitta bot polling nusxasi bo‘lishi kerak.

## API

- `GET /api/categories`
- `GET /api/products`
- `GET /api/products/{id}`
- `POST /api/cart`
- `GET /api/cart?user_id=...`
- `DELETE /api/cart/{product_id}?user_id=...`
- `POST /api/orders`
- `GET /api/orders?user_id=...`

Administrator endpointlari `X-Admin-Token` sarlavhasini talab qiladi.

## Xavfsizlik

Telegram `initData` imzosi backendda tekshiriladi. Narxlar va qoldiq ma’lumotlar bazasidan olinadi; mijoz kiritgan narx buyurtma jami sifatida ishlatilmaydi. Tokenlar repositoryga kiritilmadi.
