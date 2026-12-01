AFIYA visual demo uses a static frontend and a local JavaScript catalog with 100 sample products. The demo cart, favorites, search, catalog filtering and order confirmation use browser storage; no real payment or delivery service is connected.

## Uploaded hijab images

The 25-photo customer upload is stored at repository root as `AFIYA_25_Hijab_Images.zip` on the default branch. The Mini App loads and extracts image entries client-side, preserving their archive paths and showing all entries as separate hijab products. Images are served from the original upload via browser blob URLs; they are not copied/extracted as individual repository image files by this app.

The archive is currently JPEG content (filenames in it use `.jpg`), although the request referred to PNG. To use these images, allow access to the default-branch raw archive URL and the JSZip CDN. If Vercel is deployed from this feature branch and has no access to the archive URL, copy/extract the archive into the feature branch before deploying.

## Vercel deployment

Set the Vercel project Root Directory to `miniapp`, Framework Preset to `Other`, and leave build/install commands empty. The page loads `catalog.js` as a static sibling file.
