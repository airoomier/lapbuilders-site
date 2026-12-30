#!/usr/bin/env python3
"""lapbuilders.com — EN (/) ve TR (/tr/) sayfalarını tek şablondan üretir.
Kullanım: python3 _kaynak/build.py <site kökü>
Metinler aşağıdaki T sözlüğünde; yeni dil = yeni sözlük + LANGS'e ekle."""
import json, os, sys, html, hashlib

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
CSS = open(os.path.join(ROOT, 'site.css'), encoding='utf-8').read().replace('\n', '')  # sayfaya gömülür (ek istek yok)
SITE = 'https://lapbuilders.com'
ZIP = '/indir/LapBuilders-Windows.zip'
# 29 Ara (Gürer): sosyal hesaplar henüz açık değil → gizli.
# Açılınca satırı yorumdan çıkar; alt kısım ve JSON-LD kendiliğinden dolar (llms.txt'ye de ekle).
SOCIAL = {
    # 'YouTube': 'https://www.youtube.com/@lapbuilders',
    # 'TikTok': 'https://www.tiktok.com/@lapbuilders',
    # 'Instagram': 'https://www.instagram.com/lapbuilders/',
}
EMAIL = 'hello@lapbuilders.com'  # Cloudflare Email Routing → gurere@gmail.com (29 Ara)

LANGS = {'en': '/', 'tr': '/tr/'}

TRACKS = [  # (görsel, EN ad, TR ad, EN not, TR not)
    ('t-gp', 'Grand Prix', 'Grand Prix', '5.8 km of chicanes, hairpins, a bridge and a pit lane', '5,8 km: şikanlar, saç tokaları, köprü ve pit yolu'),
    ('t-canyon', 'Stunt Canyon', 'Akrobasi Kanyonu', 'Loops, corkscrews, jumps and three-level bridges', 'Looping, burgu, atlama ve üç katlı köprüler'),
    ('t-future', 'Future City', 'Gelecek Şehri', 'A skyway above the clouds, with a light-ring loop', 'Bulutların üstünde gökyolu ve ışıklı looping'),
    ('t-dino', 'Dino Valley', 'Dinozor Vadisi', 'Jungle dirt roads, a T-Rex and a volcano', 'Cangıl yolları, T-Rex ve yanardağ'),
    ('t-harbor', 'Harbor City', 'Liman Şehri', 'Neon streets, an opening bridge and a tsunami', 'Neon caddeler, açılır köprü ve tsunami'),
    ('t-mountain', 'Mountain Village', 'Dağ Köyü', 'Cliff roads, ice, avalanches and a ski jump', 'Uçurum yolları, buz, çığ ve kayak atlaması'),
    ('chaos-tornado', 'Flood Valley', 'Taşkın Vadisi', 'Floods, old bridges, lightning and a tornado', 'Sel, eski köprüler, yıldırım ve hortum'),
    ('t-forest', 'Forest Track', 'Orman Pisti', 'Mud, creek crossings and the odd bear', 'Çamur, dere geçitleri ve arada bir ayı'),
]

T = {
 'en': {
  'lang': 'en', 'locale': 'en_US',
  'title': 'Lap Builders — Build tracks together. Race them in seconds.',
  'desc': 'Lap Builders is a free multiplayer racing game for Windows. Up to 8 friends build a race track together in real time, then race it in seconds — online through Steam or on your local network.',
  'nav': [('#build', 'Build'), ('#race', 'Race'), ('#tracks', 'Tracks'), ('#garage', 'Garage'), ('#faq', 'FAQ')],
  'badge': 'Free · Early test build · Coming to Steam',
  'h1a': 'Build tracks together.', 'h1b': 'Race them in seconds.',
  'lead': 'Lap Builders is a free multiplayer racing game. Up to 8 friends build one track at the same time, then jump in and race it — online through Steam or on your local network.',
  'cta': 'Download the free test build', 'cta_meta': 'Windows 64-bit · about 65 MB · always the latest version',
  'cta2': 'How to install',
  'facts': [('8', 'players online or on LAN'), ('10', 'ready-made tracks'), ('23', 'vehicles, from karts to a hovercar'), ('0', 'price: it’s free')],
  'build_k': 'Build', 'build_h': 'One track, everyone building it at once',
  'build_p': 'Host a game, press <b>Build together</b> and every player edits the same track live: roads, ramps, loops, bridges, boost pads, traps and scenery. When it looks good, one click turns it into a race.',
  'build_list': ['Click to pick a piece, click again to place it; drag to lay road', 'Multi-level roads, overpasses, loops and jumps', 'Copy, paste, mirror and a scenery brush', 'Settings from sunny fields to a city above the clouds'],
  'draw_h': 'Draw and race', 'draw_p': 'No time to build? Draw a loop with your mouse and it snaps into a track with a start line, ready to race.',
  'code_h': 'Share it with a code', 'code_p': 'Every track gets a short code like <b>LB-7K2Q</b>. Upload it to the Steam Workshop and friends can race it straight away.',
  'race_k': 'Race', 'race_h': 'Arcade racing with a lot of chaos',
  'race_p': 'Grip-and-drift arcade handling, 8 cars on the grid and bots that fill any empty seats. Every car drives the same, so the race is about skill, not what you unlocked.',
  'race_list': [('Time trial', 'Race your own ghost and the weekly Steam leaderboard.'), ('Track of the Week', 'A new featured track every week, right in the main menu.'), ('Your Turn party mode', 'Each round everyone gets 3 cards: extend the track, set traps, then race the growing track.'), ('Traps on or off', 'Pendulums, oil, tornadoes and a hungry T-Rex — or a clean race. The host decides.')],
  'chaos_h': 'Things go wrong, loudly', 'chaos_p': 'Tsunamis, avalanches, lightning, raptors and swinging traps turn every lap into a story. Turn chaos off in the lobby if you just want to race.',
  'tracks_k': 'Tracks', 'tracks_h': '10 tracks to start with', 'tracks_p': 'From a 5.8 km grand prix to a canyon full of loops. Or ignore them all and build your own.',
  'garage_k': 'Garage', 'garage_h': 'Pick a car, paint it your colour',
  'garage_p': 'Karts, coupes, sports cars, buggies, a formula car, a hovercar and a motorbike. Your car and driver are painted in your team colour. Looks never change how a car drives.',
  'drivers_cap': 'Meet the drivers',
  'glance_h': 'Lap Builders at a glance',
  'glance': [('What it is', 'A free multiplayer arcade racing game where friends build a race track together in real time, then race it.'),
             ('Developer', 'Gürer Ilgar, independent developer in Türkiye'), ('Platform', 'Windows PC (Steam page coming soon)'),
             ('Price', 'Free; every track, car and editor piece included'), ('Players', '1–8, online through Steam or on a local network (LAN), bots fill empty seats'),
             ('Modes', 'Race, Build together (co-op track editor), Time trial with ghost, Track of the Week, Your Turn party mode'),
             ('Content', '10 ready-made tracks, 23 vehicles, traps and chaos events, Steam Workshop sharing with track codes'),
             ('Languages', 'English, Turkish'), ('Status', 'Free early test build, downloadable from lapbuilders.com')],
  'faq_k': 'FAQ', 'faq_h': 'Questions',
  'faq': [
    ('What is Lap Builders?', 'Lap Builders is a free multiplayer arcade racing game for Windows by independent developer Gürer Ilgar. Up to 8 players build a race track together in real time, then race it in seconds, online through Steam or on a local network.'),
    ('Is there a racing game where you build your own tracks with friends?', 'Yes, that is the idea behind Lap Builders: an arcade racer where you and your friends design the track together in a live co-op editor, add loops, jumps and traps, then race on it straight away.'),
    ('Is Lap Builders free?', 'Yes. The game is free, with every ready-made track, car and editor piece included. Paid expansions may come later, but only with new content.'),
    ('What do I need to play?', 'A Windows 64-bit PC. To play online with friends, keep Steam running: invites go through Steam. On a local network, friends can join with an invite code.'),
    ('How many players?', 'Up to 8 in one race. Bots fill the empty seats, so you can also play alone.'),
    ('Is it on Steam?', 'Not yet. The Steam page is coming soon. Until then you can play the free early test build from this site.'),
    ('Windows says “unknown publisher”. Is it safe?', 'The test build is not code-signed yet, so Windows SmartScreen warns about it. Click “More info” → “Run anyway”. Download it only from lapbuilders.com.'),
    ('Will I lose my tracks when I update?', 'No. Delete the old folder and unzip the new one; your tracks and settings are kept.'),
  ],
  'install_h': 'Install in 3 steps',
  'install': ['<b>Unzip</b> the file into a folder (don’t run it from inside the zip).', 'Keep <b>Steam</b> running if you want to play online with friends.', 'Open <code>Lap Builders.exe</code>. If Windows warns you: <b>More info → Run anyway</b>.'],
  'final_h': 'Grab some friends and build something silly.',
  'follow': 'Follow the game', 'contact': 'Contact',
  'foot': 'Lap Builders is an independent game made in Türkiye.',
  'other': 'Türkçe', 'suggest': 'Bu sayfanın Türkçesi var.', 'suggest_btn': 'Türkçe’ye geç',
  'ver': 'version',
  'video_alt': 'Dino Valley gameplay: a T-Rex grabs a kart, baby dinos and raptors flip cars, fireballs rain on the track',
  'dev': 'Developer', 'dev_url': 'https://www.gurerilgar.com/en/',
 },
 'tr': {
  'lang': 'tr', 'locale': 'tr_TR',
  'title': 'Lap Builders — Pisti birlikte kur, saniyeler içinde yarış',
  'desc': 'Lap Builders, Windows için ücretsiz çok oyunculu bir yarış oyunu. 8 arkadaş aynı anda tek bir pist kurar, sonra saniyeler içinde o pistte yarışır: Steam üzerinden internette ya da yerel ağda.',
  'nav': [('#build', 'Kur'), ('#race', 'Yarış'), ('#tracks', 'Pistler'), ('#garage', 'Garaj'), ('#faq', 'SSS')],
  'badge': 'Ücretsiz · Erken test sürümü · Steam’de yakında',
  'h1a': 'Pisti birlikte kur.', 'h1b': 'Saniyeler içinde yarış.',
  'lead': 'Lap Builders ücretsiz, çok oyunculu bir yarış oyunu. 8 arkadaş aynı anda tek bir pist kurar, sonra arabalara atlayıp o pistte yarışır: Steam üzerinden internette ya da yerel ağda.',
  'cta': 'Ücretsiz test sürümünü indir', 'cta_meta': 'Windows 64-bit · yaklaşık 65 MB · her zaman en son sürüm',
  'cta2': 'Nasıl kurulur',
  'facts': [('8', 'oyuncu, internette ya da yerel ağda'), ('10', 'hazır pist'), ('23', 'araç: karttan hover arabaya'), ('0', 'fiyat: ücretsiz')],
  'build_k': 'Kur', 'build_h': 'Tek pist, herkes aynı anda kuruyor',
  'build_p': 'Oyun kur, <b>Birlikte kur</b>’a bas: herkes aynı pisti canlı düzenler. Yollar, rampalar, loopingler, köprüler, hız pedleri, tuzaklar ve dekor. Beğendiğinizde tek tıkla yarışa geçersiniz.',
  'build_list': ['Parçayı tıkla al, tıkla bırak; sürükleyerek yol döşe', 'Çok katlı yollar, üst geçitler, loopingler ve atlamalar', 'Kopyala, yapıştır, aynala ve dekor fırçası', 'Güneşli kırlardan bulutların üstündeki şehre ortamlar'],
  'draw_h': 'Çiz ve yarış', 'draw_p': 'Kurmaya vaktin yok mu? Fareyle bir halka çiz; çizgi start çizgisiyle birlikte pist olur, yarışa hazır.',
  'code_h': 'Kodla paylaş', 'code_p': 'Her pistin <b>LB-7K2Q</b> gibi kısa bir kodu var. Steam Workshop’a yükle, arkadaşların hemen yarışsın.',
  'race_k': 'Yarış', 'race_h': 'Bol kaoslu arcade yarış',
  'race_p': 'Tutunup drift atan arcade sürüş, gridde 8 araba ve boş yerleri dolduran botlar. Bütün arabalar aynı sürülür: yarışı kazandıran ne açtığın değil, ne kadar iyi sürdüğün.',
  'race_list': [('Zaman yarışı', 'Kendi hayaletine ve haftalık Steam sıralamasına karşı.'), ('Haftanın Pisti', 'Her hafta ana menüde yeni bir öne çıkan pist.'), ('Sıra Sende parti modu', 'Her turda herkese 3 kart: pisti uzat, tuzak kur, sonra büyüyen pistte yarış.'), ('Tuzaklar açık ya da kapalı', 'Sarkaçlar, yağ, hortumlar ve aç bir T-Rex. Ya da temiz bir yarış. Karar host’un.')],
  'chaos_h': 'İşler sesli sesli ters gider', 'chaos_p': 'Tsunami, çığ, yıldırım, raptorlar ve sallanan tuzaklar her turu bir hikâyeye çevirir. Sadece yarışmak istiyorsan lobide kaosu kapat.',
  'tracks_k': 'Pistler', 'tracks_h': 'Başlangıç için 10 pist', 'tracks_p': '5,8 km’lik bir grand prix’ten loopinglerle dolu bir kanyona. Ya da hiçbirini kullanma, kendi pistini kur.',
  'garage_k': 'Garaj', 'garage_h': 'Arabanı seç, kendi rengine boya',
  'garage_p': 'Kartlar, klasik coupe’ler, spor arabalar, buggy’ler, bir formül arabası, bir hover araba ve bir motosiklet. Araban ve sürücün takım rengine boyanır. Görünüş sürüşü hiç değiştirmez.',
  'drivers_cap': 'Sürücülerle tanış',
  'glance_h': 'Kısaca Lap Builders',
  'glance': [('Nedir', 'Arkadaşların bir yarış pistini canlı olarak birlikte kurup sonra o pistte yarıştığı ücretsiz, çok oyunculu bir arcade yarış oyunu.'),
             ('Geliştirici', 'Gürer Ilgar, Türkiye’den bağımsız geliştirici'), ('Platform', 'Windows PC (Steam sayfası yakında)'),
             ('Fiyat', 'Ücretsiz; bütün pistler, arabalar ve editör parçaları dahil'), ('Oyuncu', '1–8 kişi, Steam üzerinden internette ya da yerel ağda (LAN); boş yerleri botlar doldurur'),
             ('Modlar', 'Yarış, Birlikte kur (ortak pist editörü), hayaletli zaman yarışı, Haftanın Pisti, Sıra Sende parti modu'),
             ('İçerik', '10 hazır pist, 23 araç, tuzaklar ve kaos olayları, pist kodlarıyla Steam Workshop paylaşımı'),
             ('Diller', 'Türkçe, İngilizce'), ('Durum', 'Ücretsiz erken test sürümü, lapbuilders.com’dan indirilebilir')],
  'faq_k': 'SSS', 'faq_h': 'Sorular',
  'faq': [
    ('Lap Builders nedir?', 'Lap Builders, bağımsız geliştirici Gürer Ilgar’ın Windows için yaptığı ücretsiz, çok oyunculu bir arcade yarış oyunu. 8 oyuncuya kadar bir yarış pistini canlı olarak birlikte kurar, sonra Steam üzerinden internette ya da yerel ağda saniyeler içinde o pistte yarışır.'),
    ('Arkadaşlarla pist kurup yarışılan bir oyun var mı?', 'Evet, Lap Builders tam olarak bunun için yapıldı: arkadaşlarınla ortak bir editörde pisti birlikte kurar, looping, atlama ve tuzak eklersin, sonra hemen o pistte yarışırsınız.'),
    ('Lap Builders ücretsiz mi?', 'Evet. Oyun ücretsiz; bütün hazır pistler, arabalar ve editör parçaları dahil. İleride ücretli paketler gelebilir, ama yalnızca yeni içerikle.'),
    ('Oynamak için ne gerekiyor?', 'Windows 64-bit bir bilgisayar. Arkadaşlarla internetten oynamak için Steam açık olmalı: davetler Steam üzerinden gelir. Yerel ağda arkadaşların davet koduyla katılabilir.'),
    ('Kaç kişi oynanıyor?', 'Bir yarışta en fazla 8 kişi. Boş yerleri botlar doldurur; tek başına da oynayabilirsin.'),
    ('Steam’de var mı?', 'Henüz yok. Steam sayfası yakında açılacak. O zamana kadar ücretsiz erken test sürümünü bu siteden indirebilirsin.'),
    ('Windows “bilinmeyen yayıncı” diyor. Güvenli mi?', 'Test sürümü henüz dijital olarak imzalanmadı; bu yüzden Windows SmartScreen uyarı verir. “Ek bilgi” → “Yine de çalıştır”a bas. Oyunu yalnızca lapbuilders.com’dan indir.'),
    ('Güncelleyince pistlerim kaybolur mu?', 'Hayır. Eski klasörü silip yenisini çıkar; pistlerin ve ayarların korunur.'),
  ],
  'install_h': '3 adımda kurulum',
  'install': ['Zip’i bir klasöre <b>çıkar</b> (zip’in içinden çalıştırma).', 'Arkadaşlarla internetten oynayacaksan <b>Steam</b> açık olsun.', '<code>Lap Builders.exe</code>’yi aç. Windows uyarırsa: <b>Ek bilgi → Yine de çalıştır</b>.'],
  'final_h': 'Birkaç arkadaş topla, çılgın bir pist kurun.',
  'follow': 'Oyunu takip et', 'contact': 'İletişim',
  'foot': 'Lap Builders, Türkiye’de yapılan bağımsız bir oyun.',
  'other': 'English', 'suggest': 'This page is available in English.', 'suggest_btn': 'Switch to English',
  'ver': 'sürüm',
  'video_alt': 'Dinozor Vadisi oynanışı: T-Rex kartı kapıyor, yavru dinozorlar ve raptorlar arabaları deviriyor, piste ateş topları yağıyor',
  'dev': 'Geliştirici', 'dev_url': 'https://www.gurerilgar.com/',
 },
}

ICON = {
 'YouTube': '<path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .6 12 31 31 0 0 0 1 16.8a3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .4-4.8 31 31 0 0 0-.4-4.8ZM9.7 15V9l5.8 3-5.8 3Z"/>',
 'TikTok': '<path d="M16.6 2h-3.4v13.4a2.9 2.9 0 1 1-2.9-2.9c.3 0 .6 0 .9.1V9.2a6.3 6.3 0 1 0 5.4 6.2V8.6a8 8 0 0 0 4.6 1.5V6.7a4.6 4.6 0 0 1-4.6-4.7Z"/>',
 'Instagram': '<path d="M12 7.3A4.7 4.7 0 1 0 16.7 12 4.7 4.7 0 0 0 12 7.3Zm0 7.7a3 3 0 1 1 3-3 3 3 0 0 1-3 3Zm6-7.9a1.1 1.1 0 1 1-1.1-1.1A1.1 1.1 0 0 1 18 7.1ZM21.9 8a5.4 5.4 0 0 0-1.5-3.9A5.5 5.5 0 0 0 16.6 2.6C15 2.5 9 2.5 7.4 2.6a5.5 5.5 0 0 0-3.9 1.5A5.4 5.4 0 0 0 2 8c-.1 1.6-.1 6.4 0 8a5.4 5.4 0 0 0 1.5 3.9 5.5 5.5 0 0 0 3.9 1.5c1.6.1 7.6.1 9.2 0a5.4 5.4 0 0 0 3.9-1.5 5.5 5.5 0 0 0 1.5-3.9c.1-1.6.1-6.4 0-8Zm-2 9.7a3.1 3.1 0 0 1-1.8 1.8c-1.2.5-4.1.4-5.5.4s-4.3.1-5.5-.4a3.1 3.1 0 0 1-1.8-1.8c-.5-1.2-.4-4.1-.4-5.5s-.1-4.3.4-5.5A3.1 3.1 0 0 1 6.5 4.5c1.2-.5 4.1-.4 5.5-.4s4.3-.1 5.5.4a3.1 3.1 0 0 1 1.8 1.8c.5 1.2.4 4.1.4 5.5s.1 4.3-.4 5.5Z"/>',
 'mail': '<path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1Zm1 2.4V17h16V7.4l-8 5.3-8-5.3ZM5.6 7l6.4 4.2L18.4 7H5.6Z"/>',
}


BIG = ('hero', 'drivers')  # 2560 ve 3840 px sürümleri de var (-l, -xl)


def V(path):  # önbellek kırıcı: dosya değişince adres değişir
    return f'{path}?v=' + hashlib.md5(open(os.path.join(ROOT, path.lstrip('/')), 'rb').read()).hexdigest()[:8]


def srcset(name):
    s = f'{V(f"/img/{name}-s.webp")} 800w, {V(f"/img/{name}.webp")} 1600w'
    if name in BIG: s += f', {V(f"/img/{name}-l.webp")} 2560w, {V(f"/img/{name}-xl.webp")} 3840w'
    return s


def pic(name, alt, cls='', eager=False, sizes='(max-width: 800px) 100vw, 50vw'):
    load = 'eager" fetchpriority="high' if eager else 'lazy'
    return (f'<img class="{cls}" src="{V(f'/img/{name}.webp')}" srcset="{srcset(name)}" '
            f'sizes="{sizes}" alt="{html.escape(alt)}" loading="{load}" decoding="async" width="1600" height="900">')


def page(code):
    t = T[code]
    other = 'tr' if code == 'en' else 'en'
    path = LANGS[code]
    tr_ = code == 'tr'
    nav = ''.join(f'<a href="{h}">{n}</a>' for h, n in t['nav'])
    facts = ''.join(f'<div class="fact"><b>{n}</b><span>{l}</span></div>' for n, l in t['facts'])
    build_list = ''.join(f'<li>{x}</li>' for x in t['build_list'])
    race_list = ''.join(f'<div class="mini"><h3>{a}</h3><p>{b}</p></div>' for a, b in t['race_list'])
    tracks = ''.join(
        f'<figure class="track">{pic(img, (tn if tr_ else en), sizes="(max-width: 700px) 100vw, (max-width: 1100px) 50vw, 25vw")}'
        f'<figcaption><b>{tn if tr_ else en}</b><span>{dt if tr_ else de}</span></figcaption></figure>'
        for img, en, tn, de, dt in TRACKS)
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    glance = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in t['glance'])
    install = ''.join(f'<li>{x}</li>' for x in t['install'])
    social = ''.join(
        f'<a class="soc" href="{u}" rel="me noopener" target="_blank" aria-label="{n}"><svg viewBox="0 0 24 24" aria-hidden="true">{ICON[n]}</svg><span>{n}</span></a>'
        for n, u in SOCIAL.items())
    mail = f'<a class="soc" href="mailto:{EMAIL}"><svg viewBox="0 0 24 24" aria-hidden="true">{ICON["mail"]}</svg><span>{EMAIL}</span></a>'
    links = (f'<div class="links"><p>{t["follow"]}</p>{social}</div>' if SOCIAL else '') + (f'<div class="links"><p>{t["contact"]}</p>{mail}</div>' if EMAIL else '')
    alts = ''.join(f'<link rel="alternate" hreflang="{c}" href="{SITE}{p}">' for c, p in LANGS.items())
    alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}/">'
    faq_ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in t['faq']]}
    game_ld = {'@context': 'https://schema.org', '@type': 'VideoGame', 'name': 'Lap Builders', 'url': SITE + path,
               'description': t['desc'], 'inLanguage': ['en', 'tr'], 'gamePlatform': 'PC', 'operatingSystem': 'Windows',
               'applicationCategory': 'Game', 'genre': ['Racing', 'Arcade', 'Party'],
               'playMode': ['MultiPlayer', 'SinglePlayer'], 'numberOfPlayers': {'@type': 'QuantitativeValue', 'minValue': 1, 'maxValue': 8},
               'image': SITE + '/img/og.jpg', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
               'author': {'@type': 'Person', 'name': 'Gürer Ilgar', 'url': t['dev_url']}}
    game_ld['screenshot'] = [SITE + f'/img/{n}.webp' for n in ('hero', 'editor', 'garage-all', 't-dino', 't-canyon')]
    game_ld['trailer'] = {'@type': 'VideoObject', 'name': t['video_alt'], 'description': t['video_alt'],
                          'thumbnailUrl': SITE + '/vid/dino-poster.jpg', 'contentUrl': SITE + '/vid/dino-kaos-720-h264.mp4',
                          'uploadDate': '2026-12-29T16:36:22+03:00', 'duration': 'PT14S'}
    game_ld['publisher'] = {'@type': 'Organization', 'name': 'Lap Builders', 'url': SITE + '/', 'logo': SITE + '/img/logo-512.png'}
    if EMAIL: game_ld['publisher']['email'] = EMAIL
    if SOCIAL: game_ld['sameAs'] = list(SOCIAL.values())
    site_ld = {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Lap Builders', 'url': SITE + path, 'inLanguage': t['lang']}
    ld = json.dumps(site_ld, ensure_ascii=False) + '</script><script type="application/ld+json">' + json.dumps(game_ld, ensure_ascii=False) + '</script><script type="application/ld+json">' + json.dumps(faq_ld, ensure_ascii=False)

    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{html.escape(t['desc'])}">
<link rel="canonical" href="{SITE}{path}">
{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Lap Builders">
<meta property="og:title" content="{html.escape(t['title'])}">
<meta property="og:description" content="{html.escape(t['desc'])}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{t['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(t['title'])}">
<meta name="twitter:description" content="{html.escape(t['desc'])}">
<meta name="twitter:image" content="{SITE}/img/og.jpg">
<meta name="yandex-verification" content="6fc568afeda262c9">
<meta name="author" content="Gürer Ilgar">
<meta name="robots" content="index, follow, max-image-preview:large, max-video-preview:-1">
<link rel="apple-touch-icon" href="/img/logo-180.png">
<meta name="theme-color" content="#111318">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" as="font" type="font/woff" href="/fonts/barlowc-700.woff" crossorigin>
<link rel="preload" as="font" type="font/woff" href="/fonts/barlow-400.woff" crossorigin>
<link rel="preload" as="font" type="font/woff" href="/fonts/barlow-500.woff" crossorigin>
<link rel="preload" as="font" type="font/woff" href="/fonts/barlow-600.woff" crossorigin>
<link rel="preload" as="image" fetchpriority="high" href="{V('/img/hero.webp')}" imagesrcset="{srcset('hero')}" imagesizes="100vw">
<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<div id="suggest" class="suggest" hidden><span>{t['suggest']}</span><a href="{LANGS[other]}" hreflang="{other}">{t['suggest_btn']}</a><button type="button" aria-label="Close">×</button></div>
<header class="top">
  <a class="logo" href="{path}">LAP <span>BUILDERS</span></a>
  <nav>{nav}</nav>
  <a class="lang" href="{LANGS[other]}" hreflang="{other}" lang="{other}">{t['other']}</a>
  <a class="btn sm" href="{ZIP}">{'İndir' if tr_ else 'Download'}</a>
</header>

<main>
<section class="hero">
  {pic('hero', 'Lap Builders', 'bg', eager=True, sizes='100vw')}
  <div class="hero-in">
    <p class="badge">{t['badge']}</p>
    <h1>{t['h1a']}<br><em>{t['h1b']}</em></h1>
    <p class="lead">{t['lead']}</p>
    <div class="ctas">
      <a class="btn" href="{ZIP}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v11m0 0 4.5-4.5M12 14l-4.5-4.5M4 17v3h16v-3" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>{t['cta']}</a>
      <a class="btn ghost" href="#install">{t['cta2']}</a>
    </div>
    <p class="meta">{t['cta_meta']}<span class="ver"></span></p>
  </div>
</section>
<div class="stripe" aria-hidden="true"></div>

<section class="facts">{facts}</section>

<section id="build" class="block">
  <div class="split">
    <div class="txt">
      <p class="kicker">{t['build_k']}</p>
      <h2>{t['build_h']}</h2>
      <p>{t['build_p']}</p>
      <ul class="ticks">{build_list}</ul>
    </div>
    <div class="shot">{pic('editor', t['build_h'])}</div>
  </div>
  <div class="pair">
    <div class="card">{pic('draw', t['draw_h'])}<h3>{t['draw_h']}</h3><p>{t['draw_p']}</p></div>
    <div class="card code"><div class="codebox"><span>LB-7K2Q</span></div><h3>{t['code_h']}</h3><p>{t['code_p']}</p></div>
  </div>
</section>

<section id="race" class="block alt">
  <div class="split rev">
    <div class="txt">
      <p class="kicker">{t['race_k']}</p>
      <h2>{t['race_h']}</h2>
      <p>{t['race_p']}</p>
    </div>
    <div class="shot"><video class="vid" muted loop playsinline preload="none" width="1280" height="720" poster="{V('/vid/dino-poster.webp')}" aria-label="{t['video_alt']}" data-src="{V('/vid/dino-kaos-1080.mp4')}" data-kucuk="{V('/vid/dino-kaos-720.mp4')}" data-h264="{V('/vid/dino-kaos-720-h264.mp4')}"></video></div>
  </div>
  <div class="minis">{race_list}</div>
  <div class="chaos">
    <div class="chaos-txt"><h3>{t['chaos_h']}</h3><p>{t['chaos_p']}</p></div>
    <div class="mosaic">
      {pic('chaos-trex', 'T-Rex', 'm1', sizes='(max-width: 800px) 100vw, 40vw')}
      {pic('chaos-wave', 'Tsunami', 'm2', sizes='(max-width: 800px) 50vw, 20vw')}
      {pic('chaos-flip', 'Crash', 'm3', sizes='(max-width: 800px) 50vw, 20vw')}
      {pic('chaos-trap', 'Trap', 'm4', sizes='(max-width: 800px) 50vw, 20vw')}
      {pic('race-kart', 'Kart', 'm5', sizes='(max-width: 800px) 50vw, 20vw')}
    </div>
  </div>
</section>

<section id="tracks" class="block">
  <div class="head"><p class="kicker">{t['tracks_k']}</p><h2>{t['tracks_h']}</h2><p>{t['tracks_p']}</p></div>
  <div class="tracks">{tracks}</div>
</section>

<section id="garage" class="block alt">
  <div class="head"><p class="kicker">{t['garage_k']}</p><h2>{t['garage_h']}</h2><p>{t['garage_p']}</p></div>
  <div class="garage">
    {pic('garage-gt', 'Spark GT', 'g1', sizes='(max-width: 800px) 100vw, 33vw')}
    {pic('garage-buggy', 'Buggy', 'g2', sizes='(max-width: 800px) 100vw, 33vw')}
    {pic('garage-all', 'Cars', 'g3', sizes='(max-width: 800px) 100vw, 33vw')}
  </div>
  <figure class="drivers">{pic('drivers', t['drivers_cap'], sizes='(max-width: 1100px) 100vw, 1100px')}<figcaption>{t['drivers_cap']}</figcaption></figure>
</section>

<section id="faq" class="block">
  <div class="faqwrap">
    <h2 class="glance-h">{t['glance_h']}</h2>
    <dl class="glance">{glance}</dl>
    <div class="head"><p class="kicker">{t['faq_k']}</p><h2>{t['faq_h']}</h2></div>
    <div class="faq">{faq}</div>
  </div>
</section>

<section id="install" class="final">
  <h2>{t['final_h']}</h2>
  <a class="btn big" href="{ZIP}">{t['cta']}</a>
  <p class="meta">{t['cta_meta']}<span class="ver"></span></p>
  <div class="install"><h3>{t['install_h']}</h3><ol>{install}</ol></div>
</section>

</main>
<footer class="foot{(" duo" if not SOCIAL else "") if links else " solo"}">
  {links}
  <div class="small"><a class="logo" href="{path}">LAP <span>BUILDERS</span></a><p>{t['foot']}</p>
  <p class="dev">{t['dev']}: <a href="{t['dev_url']}" rel="author">Gürer Ilgar</a></p>
  <p><a href="/" hreflang="en" lang="en">English</a> · <a href="/tr/" hreflang="tr" lang="tr">Türkçe</a></p><p>© 2026 Lap Builders</p></div>
</footer>
<script>
(function(){{
  var vid=document.querySelector('video[data-src]');
  if(vid){{var av1=vid.canPlayType('video/mp4; codecs="av01.0.09M.10"');
    if(!av1) vid.dataset.src=vid.dataset.h264; else if(vid.clientWidth*(window.devicePixelRatio||1)<1300) vid.dataset.src=vid.dataset.kucuk}}
  if(vid&&'IntersectionObserver' in window){{new IntersectionObserver(function(es,o){{es.forEach(function(e){{if(e.isIntersecting){{vid.src=vid.dataset.src;vid.play().catch(function(){{}});o.disconnect()}}}})}},{{rootMargin:'200px'}}).observe(vid)}}else if(vid){{vid.src=vid.dataset.src;vid.autoplay=true}}
  var v=document.querySelectorAll('.ver');
  fetch('/indir/surum.txt',{{cache:'no-store'}}).then(function(r){{return r.ok?r.text():''}}).then(function(s){{
    s=(s||'').trim().split(' · ')[0]; if(s&&s.length<30) v.forEach(function(e){{e.textContent=' · {t['ver']} '+s}});
  }}).catch(function(){{}});
  try{{
    var other='{other}', nav=(navigator.languages||[navigator.language||'']).join(',').toLowerCase();
    var want = other==='tr' ? /(^|,)tr/.test(nav) : !/(^|,)tr/.test(nav);
    if(want && !localStorage.getItem('lb-lang-dismiss')){{
      var b=document.getElementById('suggest'); b.hidden=false;
      b.querySelector('button').onclick=function(){{b.hidden=true; try{{localStorage.setItem('lb-lang-dismiss','1')}}catch(e){{}}}};
    }}
  }}catch(e){{}}
}})();
</script>
</body>
</html>
'''


for code, p in LANGS.items():
    d = os.path.join(ROOT, p.strip('/'))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page(code))

with open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
    alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{SITE}{q}"/>' for c, q in LANGS.items())
    import datetime
    today = datetime.date.today().isoformat()
    urls = ''.join(f'<url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod>{alts}<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/"/></url>' for p in LANGS.values())
    f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n')
print('ok')
