# lapbuilders.com

Statik site (Cloudflare Pages). Şimdilik:
- `/` — tek sayfalık "Yakında"
- `/indir` — arkadaşlar için test sürümü indirme sayfası (arama motorlarına kapalı)
- `/indir/LapBuilders-Windows.zip` → GitHub Releases'teki **en son** sürüme yönlenir (`_redirects`)

Yeni sürüm: oyun reposundaki `Tools/paketle.py` zip'i hazırlar; zip bu repoya yeni bir Release olarak
yüklenir ve `indir/surum.txt` güncellenir. Link hiç değişmez.
