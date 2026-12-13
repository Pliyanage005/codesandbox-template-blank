# Example year-wrapped slides in three candidate "bars" (visual references). Real numbers only:
# top five from ausbjjrankings.com/elo/ on 13 Dec 2026; No-Gi Worlds medals per year from ../ibjjf-scrape/history.
import io, os
HERE = os.path.dirname(os.path.abspath(__file__))
def ff(fam, file, w, st='normal'): return f"@font-face{{font-family:'{fam}'; font-weight:{w}; font-style:{st}; src:url(fonts/{file}.woff2)}}"
FONT = ''.join([ff('Archivo Black', 'archivo-black-latin-400-normal', 400), ff('Space Grotesk', 'space-grotesk-latin-500-normal', 500), ff('Space Grotesk', 'space-grotesk-latin-700-normal', 700),
    ff('Playfair', 'playfair-display-latin-700-normal', 700), ff('Playfair', 'playfair-display-latin-900-normal', 900), ff('Playfair', 'playfair-display-latin-700-italic', 700, 'italic'),
    ff('Plex Mono', 'ibm-plex-mono-latin-500-normal', 500), ff('Plex Mono', 'ibm-plex-mono-latin-700-normal', 700), ff('Archivo', 'archivo-latin-500-normal', 500), ff('Archivo', 'archivo-latin-800-normal', 800)])
TOP = [('Josh Saunders', 'Sydney West Martial Arts', 2575), ('Josh Allsopp', 'Kumite Jiu Jitsu', 2561), ('Thalison Soares', 'The Academy Byron Bay', 2534), ('Zak Angelevski', 'Angel MMA', 2521), ('Anton Minenko', 'Garra BJJ Australia', 2514)]
YEARS = [(2013, 7), (2014, 2), (2015, 3), (2016, 13), (2017, 9), (2018, 4), (2019, 8), (2021, 2), (2022, 9), (2023, 16), (2024, 16), (2025, 16), (2026, 27)]
CSS = FONT + """
*{box-sizing:border-box; margin:0; padding:0} body{background:#222}
section.slide{width:1080px; height:1440px; position:relative; overflow:hidden; margin:0 auto 30px}
.safe{position:absolute; left:54px; top:190px; width:900px; height:1058px}
/* ---------- A: colour-pop wrapped ---------- */
.a{font-family:'Space Grotesk'; color:#111}
.a .blob{position:absolute; border-radius:50%}
.a h1{font:400 250px/.82 'Archivo Black'; letter-spacing:-.04em}
.a h2{font:400 118px/.9 'Archivo Black'; letter-spacing:-.03em; text-transform:uppercase}
.a p{font:700 40px/1.15 'Space Grotesk'}
.a .tag{display:inline-block; font:700 28px/1 'Space Grotesk'; padding:12px 20px; border-radius:40px; background:#111; color:#fff; letter-spacing:.04em; text-transform:uppercase}
.a .r{display:flex; align-items:center; gap:26px; padding:20px 0; border-bottom:4px solid #111}
.a .r b{font:400 96px/1 'Archivo Black'; width:120px}
.a .r div{flex:1} .a .r strong{display:block; font:400 48px/1.02 'Archivo Black'; text-transform:uppercase} .a .r span{font:500 27px/1.2 'Space Grotesk'}
.a .r i{font:700 44px/1 'Space Grotesk'; font-style:normal}
/* ---------- B: editorial newsprint ---------- */
.b{background:#f3efe4; color:#151412; font-family:'Playfair'}
.b .mast{display:flex; justify-content:space-between; font:800 23px/1 'Archivo'; letter-spacing:.16em; text-transform:uppercase; padding:14px 0; border-top:6px solid #151412; border-bottom:2px solid #151412}
.b .kick{font:800 26px/1 'Archivo'; letter-spacing:.2em; text-transform:uppercase; color:#c8102e}
.b h1{font:900 150px/.92 'Playfair'; letter-spacing:-.02em} .b h1 em{font:italic 700 150px/.92 'Playfair'; color:#c8102e}
.b .deck{font:500 36px/1.3 'Archivo'; color:#3a3833}
.b .big{font:900 430px/.8 'Playfair'; letter-spacing:-.04em; color:#c8102e}
.b .row{display:grid; grid-template-columns:90px 1fr auto; align-items:baseline; padding:22px 0 18px; border-bottom:2px solid #151412}
.b .row b{font:italic 700 60px/1 'Playfair'; color:#c8102e} .b .row strong{font:900 54px/1 'Playfair'} .b .row span{display:block; font:500 25px/1.3 'Archivo'; color:#5b5850; letter-spacing:.04em; text-transform:uppercase; margin-top:6px}
.b .row i{font:800 44px/1 'Archivo'; font-style:normal}
.b .foot{position:absolute; left:0; right:0; bottom:0; font:500 23px/1.3 'Archivo'; color:#5b5850; border-top:2px solid #151412; padding-top:12px; display:flex; justify-content:space-between}
/* ---------- C: dark data card ---------- */
.c{background:#0b0e13; color:#eef2f6; font-family:'Archivo'; background-image:linear-gradient(#ffffff0d 2px, transparent 2px), linear-gradient(90deg, #ffffff0d 2px, transparent 2px); background-size:90px 90px}
.c .lab{font:500 24px/1.2 'Plex Mono'; letter-spacing:.08em; text-transform:uppercase; color:#8d99a8}
.c .lab b{color:#3dffa8; font-weight:700}
.c h1{font:800 150px/.9 'Archivo'; letter-spacing:-.03em; text-transform:uppercase}
.c h2{font:800 76px/.95 'Archivo'; letter-spacing:-.02em; text-transform:uppercase}
.c .num{font:800 400px/.8 'Archivo'; letter-spacing:-.05em; color:#3dffa8}
.c .bars{display:flex; align-items:flex-end; gap:12px; height:300px; border-bottom:2px solid #8d99a8}
.c .bars div{flex:1; background:#2a3340; position:relative} .c .bars div.on{background:#3dffa8}
.c .yr{display:flex; gap:12px} .c .yr span{flex:1; text-align:center; font:500 22px/1 'Plex Mono'; color:#8d99a8; padding-top:10px}
.c .t{padding:18px 0 16px; border-bottom:2px solid #2a3340} .c .t .l{display:flex; justify-content:space-between; align-items:baseline}
.c .t strong{font:800 46px/1 'Archivo'; text-transform:uppercase} .c .t i{font:700 44px/1 'Plex Mono'; font-style:normal; color:#3dffa8}
.c .t span{font:500 23px/1.3 'Plex Mono'; color:#8d99a8; text-transform:uppercase}
.c .t .bar{height:12px; background:#2a3340; margin-top:12px} .c .t .bar u{display:block; height:12px; background:#3dffa8}
"""
S = []
def sl(cls, body, style=''): S.append(f'<section class="slide {cls}" style="{style}">{body}</section>')
# ----- A
sl('a', '<div class="blob" style="width:1300px;height:1300px;left:-420px;top:520px;background:#c6ff3a"></div><div class="blob" style="width:760px;height:760px;right:-260px;top:-240px;background:#111"></div>'
   '<div class="blob" style="width:330px;height:330px;right:150px;top:930px;background:#4b2bff"></div>'
   '<div class="safe"><span class="tag">Aus BJJ Rankings</span><h1 style="margin-top:250px">2026</h1><h2 style="margin-top:14px">Wrapped</h2><p style="margin-top:30px">Australian jiu-jitsu,<br>the year in numbers</p></div>', 'background:#ff3f8e')
sl('a', '<div class="blob" style="width:1100px;height:1100px;left:-300px;top:-380px;background:#ff3f8e"></div><div class="blob" style="width:420px;height:420px;right:-120px;top:980px;background:#111"></div>'
   '<div class="safe" style="color:#111"><span class="tag">No-Gi Worlds</span><h1 style="font-size:520px; margin-top:60px; color:#c6ff3a">27</h1><h2 style="margin-top:40px; color:#fff">Medals</h2>'
   '<p style="margin-top:26px; color:#fff">The most by Australians<br>at one No-Gi Worlds</p><p style="position:absolute; bottom:0; left:0; font-size:23px; color:#fff">Unofficial · not affiliated with IBJJF</p></div>', 'background:#4b2bff')
sl('a', '<div class="blob" style="width:520px;height:520px;right:-200px;top:-200px;background:#ff3f8e"></div>'
   '<div class="safe"><span class="tag">Top rated · 13 Dec</span><h2 style="margin:26px 0 14px">Your<br>top five</h2>' + ''.join(
   f'<div class="r"><b>{i}</b><div><strong>{n}</strong><span>{g}</span></div><i>{r}</i></div>' for i, (n, g, r) in enumerate(TOP, 1)) + '</div>', 'background:#c6ff3a')
# ----- B
mast = '<div class="mast"><span>Aus BJJ Rankings</span><span>Year in review</span><span>2026</span></div>'
sl('b', f'<div class="safe">{mast}<div class="kick" style="margin-top:210px">The annual</div><h1 style="margin-top:22px">The year<br>in <em>jiu-jitsu</em></h1>'
   '<div class="deck" style="margin-top:40px; max-width:760px">Every match counted, every gym ranked: who rose, who ruled and who surprised us in 2026.</div></div>')
sl('b', f'<div class="safe">{mast}<div class="kick" style="margin-top:60px">No-Gi Worlds · Las Vegas</div><div class="big" style="margin-top:50px">27</div>'
   '<h1 style="font-size:84px; margin-top:44px">A record haul <em style="font-size:84px">in Vegas</em></h1><div class="deck" style="margin-top:24px">Five gold, five silver, 17 bronze. The previous best for Australians at one No-Gi Worlds was 16.</div>'
   '<div class="foot"><span>Unofficial · not affiliated with IBJJF</span><span>ausbjjrankings.com</span></div></div>')
sl('b', f'<div class="safe">{mast}<div class="kick" style="margin-top:50px">The ratings · 13 December</div><h1 style="font-size:100px; margin:18px 0 20px">Top of <em style="font-size:100px">the table</em></h1>' + ''.join(
   f'<div class="row"><b>{i}</b><div><strong>{n}</strong><span>{g}</span></div><i>{r}</i></div>' for i, (n, g, r) in enumerate(TOP, 1)) + '<div class="foot"><span>Adult and masters, every weight</span><span>ausbjjrankings.com</span></div></div>')
# ----- C
sl('c', '<div class="safe"><div class="lab"><b>AUSBJJ</b> / season report / 2026</div><h1 style="margin-top:300px">Year<br>in<br><span style="color:#3dffa8">review</span></h1>'
   '<div class="lab" style="margin-top:40px">Australian jiu-jitsu · every match counted</div></div>')
mx = max(v for _, v in YEARS)
sl('c', '<div class="safe"><div class="lab"><b>01</b> / No-Gi Worlds / Australian medals</div><div class="num" style="margin-top:70px">27</div><h2 style="margin-top:36px">Record year</h2>'
   '<div class="lab" style="margin:14px 0 40px">Previous best 16 · 2023, 2024, 2025</div><div class="bars">' + ''.join(f'<div class="{"on" if y == 2026 else ""}" style="height:{v / mx * 100:.0f}%"></div>' for y, v in YEARS)
   + '</div><div class="yr">' + ''.join(f"<span>{str(y)[2:]}</span>" for y, _ in YEARS) + '</div><div class="lab" style="position:absolute; bottom:0">Unofficial · not affiliated with IBJJF</div></div>')
sl('c', '<div class="safe"><div class="lab"><b>02</b> / rating / top five / 13 Dec</div><h2 style="margin:30px 0 20px">Top rated</h2>' + ''.join(
   f'<div class="t"><div class="l"><strong>{i}. {n}</strong><i>{r}</i></div><span>{g}</span><div class="bar"><u style="width:{(r - 2400) / 200 * 100:.0f}%"></u></div></div>' for i, (n, g, r) in enumerate(TOP, 1))
   + '<div class="lab" style="position:absolute; bottom:0">Adult and masters · every weight · ausbjjrankings.com</div></div>')
io.open(os.path.join(HERE, 'bars.html'), 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
print('slides', len(S))
