# AFIYA — Hijab &amp; Scarf

Premium Uzbek hijab and accessories storefront for Telegram and mobile browsers.

## Vercel

Set the project **Root Directory** to `miniapp`. No build command is required. The static `miniapp/index.html` is served directly.

## Railway / Telegram API

Keep the Telegram bot/API on Railway. Set `MINI_APP_URL` to the Vercel production URL and `BOT_TOKEN` to the BotFather token.

For production checkout, configure the FastAPI service URL in the frontend deployment environment as `AFIYA_API_URL` or expose the API at the same origin.
