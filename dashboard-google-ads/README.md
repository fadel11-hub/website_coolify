# Dashboard Google Ads (data dummy)

Lokal: `python -m http.server -d public 8000`

## Deploy ke Coolify
1. Push folder ini ke repository Git.
2. Coolify: New Resource, pilih repository, Build Pack **Dockerfile**.
3. Ports Exposes: **80**, lalu Deploy.

Data: `public/data.js` (dipakai dashboard) dan `google_ads_daily.csv`.
Buat ulang dengan `python generate.py`.
