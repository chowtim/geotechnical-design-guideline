# Suggested Design Guideline

A non-official reading note for a young engineer in Hong Kong. The page is the static files in this folder: `index.html`, `styles.css`, `app.js`, and `content/guide.js`. It is not Geotechnical Engineering Office, Civil Engineering and Development Department, or Buildings Department guidance.

The three controls in the top bar open Desk study, ELS, and Soil nail design.

## Public page

https://chowtim.github.io/geotechnical-design-guideline/

## Open the note

From this folder, start a local server.

```powershell
python -m http.server 4173 --bind 127.0.0.1
```

Open `http://127.0.0.1:4173/`. The title of the draft appears at the top of the page.

You can also open `index.html` directly. The page uses plain scripts, so it does not need a build step.

## Cached styles and scripts

GitHub Pages can keep an old copy of `styles.css`, `content/guide.js`, and `app.js`. Those three tags in `index.html` share one `?v=` token. After editing any of them, bump the token from the repo root:

```powershell
python scripts/bump-asset-version.py
```

Use `python3` when the `python` command is not installed.

## What the page will not do

Wall friction is taken from Geoguide 1 Tables 14 and 15. The page links to that document and does not restate a wall-friction value of its own.
