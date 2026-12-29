# lapbuilders.com

Statik site (Cloudflare Pages, derleme yok; her push otomatik yayınlanır).

- `/` — İngilizce ana sayfa, `/tr/` — Türkçe
- `/indir` — test sürümü indirme sayfası (arama motorlarına kapalı)
- `/indir/LapBuilders-Windows.zip` → GitHub Releases'teki **en son** sürüme yönlenir (`_redirects`)

## Sayfaları düzenlemek
Metinler `_kaynak/build.py` içindeki `T` sözlüğünde (EN ve TR yan yana). Değiştirdikten sonra:

    python3 _kaynak/build.py .

`index.html`, `tr/index.html` ve `sitemap.xml` yeniden yazılır. Ortak stil `site.css`, görseller `img/`
(her biri 1600 ve 800 px WebP). Yeni dil: `T`'ye sözlük, `LANGS`'e yol ekle.

## Yeni sürüm
Oyun reposundaki `Tools/paketle.py` zip'i hazırlar; zip bu repoya yeni bir Release olarak
yüklenir ve `indir/surum.txt` güncellenir. Link hiç değişmez.
