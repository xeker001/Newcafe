# AFIYA — Hijob & Scarf Telegram Shop

Python 3.12+, aiogram 3, SQLAlchemy async Telegram do‘koni. Mijozlarga ko‘rsatiladigan matnlar o‘zbek tilida. To‘lov bot orqali olinmaydi; buyurtma administrator tasdig‘i bilan rasmiylashtiriladi.

## Imkoniyatlar

- SQLite yoki PostgreSQL bazasida mahsulot, savatcha, sevimli, mijoz va buyurtmalar.
- 6 kategoriya avtomatik yaratiladi; admin Telegram orqali mahsulot va surat qo‘shadi.
- Savatcha, zaxira tekshiruvi, checkout, buyurtma holatlari va mijoz buyurtma tarixi.
- Admin panel: buyurtmalar, statusni o‘zgartirish, mijozlar ro‘yxati, savdo statistikasi.
- Admin ID allowlist, past zaxira hamda buyurtma bildirishnomalari.

## Lokal ishga tushirish

Python 3.12+ o‘rnating va quyidagilarni bajaring:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
cp .env.example .env
```

`.env` ichida BotFather bergan `BOT_TOKEN` va Telegram raqamli admin ID’larini (`ADMIN_IDS`) belgilang. So‘ng:

```bash
python bot.py
```

Birinchi ishga tushishda jadval va kategoriyalar yaratiladi. Telegram’da `/admin` yuborib mahsulot qo‘shing; surat so‘ralganda rasm jo‘nating yoki `/skip` yuboring.

## Railway

1. GitHub repodan Railway’da yangi loyiha yarating.
2. Railway Variables ichiga `BOT_TOKEN`, `ADMIN_IDS` qo‘shing.
3. Doimiy production ma’lumotlari uchun Railway PostgreSQL ulang va `DATABASE_URL` ni PostgreSQL connection URL ga sozlang. Lokal sinovda SQLite ishlaydi.
4. Start command `python bot.py` (`railway.toml` da sozlangan). Bir bot tokeni bilan faqat bitta polling nusxasini ishlating.
5. Deploy loglarini tekshirib, botga `/start` yuboring.

## Muhit o‘zgaruvchilari

- `BOT_TOKEN` — majburiy maxfiy bot token; hech qachon GitHub’ga yubormang.
- `ADMIN_IDS` — vergul bilan ajratilgan Telegram user ID’lari.
- `DATABASE_URL` — ixtiyoriy; standart SQLite.
- `CONTACT_USERNAME` — aloqa username’i, `@`-siz.
- `LOW_STOCK_THRESHOLD` — kam qoldiq chegarasi (standart 5).
- `LOG_LEVEL` — log darajasi.

Mijozlarning telefon va manzil ma’lumotlari shaxsiy hisoblanadi; production bazasiga kirishni cheklang va zaxira nusxalarini saqlang. Repositoryda AFIYA logosi taqdim etilmagan, rasmiy logo faylini alohida qo‘shish kerak.
