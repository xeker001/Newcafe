AFIYA visual demo uses a static frontend and a local JavaScript catalog with 100 sample products. The demo cart, favorites, search, catalog filtering and order confirmation use browser storage; no real payment or delivery service is connected.

## Vercel deployment

Set the Vercel project Root Directory to `miniapp`, Framework Preset to `Other`, and leave build/install commands empty. The page loads `catalog.js` as a static sibling file.

Images are externally served from the Unsplash image CDN in this demo. Check the image licensing and URLs before commercial use; product photos supplied by AFIYA should replace demo imagery before launch.
