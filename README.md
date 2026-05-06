# Ledger

Personal finance tracker for UK ISA / Trading 212 holdings. Single-page React app, all dependencies inlined, runs offline.

**Live:** https://billyzhonguom.github.io/ledger/

## Add to iPhone home screen

1. Open the live URL in **Safari** on iPhone (not Chrome — only Safari supports proper home-screen install on iOS).
2. Tap the **Share** button → **Add to Home Screen** → name it `Ledger` → **Add**.
3. Launch from the home-screen icon. The app runs fullscreen with no browser chrome and works offline after the first load.

## Data

All data is stored locally in your browser's `localStorage` under the key `fin-app:v3`. There is **no backend, no sync, no account**. If you clear Safari website data the app data is wiped — back up by exporting from the app's settings if it offers that.

## Tech

- Vanilla React + Babel transpiled in-browser, no build step.
- Service worker (`sw.js`) caches the app shell for offline use; cache version bumps invalidate stale assets on each deploy.
- Web App Manifest (`manifest.webmanifest`) declares the app name, icons, and standalone display mode.

## Files

```
index.html              # the app (bundled SPA)
manifest.webmanifest    # PWA manifest
sw.js                   # service worker
icon-192.png            # PWA icon (Android etc.)
icon-512.png            # PWA icon (large)
apple-touch-icon.png    # iOS home-screen icon (180x180)
_make_icons.py          # regenerates icons; not served
```

## Updating

After editing `index.html`:

1. Bump `CACHE_VERSION` in `sw.js` to a new timestamp string.
2. Commit and push to `main`. GitHub Pages rebuilds in 1-3 minutes.
3. On iPhone, the new version loads on the next launch (the SW activates the new cache and reloads).
