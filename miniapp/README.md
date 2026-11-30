# AFIYA Telegram Mini App deployment

The Vercel project must use **`miniapp`** as its root directory.

- Framework preset: **Other**
- Build command: leave empty
- Output directory: leave empty
- Install command: leave empty

The static application is in `index.html`. It works in Telegram and in a normal mobile browser. All catalog, cart and checkout state is handled locally, while production checkout can be connected to the Railway API from `window.AFIYA_API_URL` or `API_URL` environment configuration.
