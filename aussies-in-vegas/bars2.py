# "Matches of the year" (2026 wrapped) sample slides in three unused bars from the owner's bar library.
# Made-up names, same as the owner's layout sample. Bars: Juventus social rebrand (@garnervisuals),
# Smash padel branding (@orixcreative), Spurs social rebrand (@lagochris.design).
import io, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'bars.py'), encoding='utf-8').read().split('TOP = [')[0])
FONT += ''.join(f"@font-face{{font-family:'Barlow Condensed'; font-weight:{w}; src:url(fonts/barlow-condensed-latin-{w}-normal.woff2)}}" for w in (600, 800, 900))
BELT = {'White': '#f4f1ea', 'Blue': '#1f4fd1', 'Purple': '#6b3fa0', 'Brown': '#7a4a24', 'Black': '#141414'}
SUBS = [('White', 'John Smith', 'Rear naked choke · North Gym', '0:11'), ('Blue', 'Sam Lee', 'Triangle · Coast BJJ', '0:09'), ('Purple', 'Jane Doe', 'Armbar · Example BJJ', '0:07'),
        ('Brown', 'Alex Brown', 'Kneebar · City MMA', '0:13'), ('Black', 'Chris Black', 'Guillotine · Summit JJ', '0:15')]
CSS = FONT + """
*{box-sizing:border-box; margin:0; padding:0} body{background:#222}
section.slide{width:1080px; height:1440px; position:relative; overflow:hidden; margin:0 auto 30px}
.safe{position:absolute; left:54px; top:190px; width:900px; height:1058px}
.top{display:flex; justify-content:space-between; font-weight:800; font-size:24px; letter-spacing:.2em; text-transform:uppercase}
.smp{position:absolute; right:0; bottom:0; font-size:22px; font-weight:800; letter-spacing:.16em; text-transform:uppercase}
.sw{display:inline-block; width:54px; height:54px; border-radius:8px; flex:none}
.rows .r{display:grid; grid-template-columns:70px 140px 1fr auto; align-items:center; gap:12px; padding:17px 0}
.trio{display:grid; grid-template-columns:repeat(3,1fr); gap:16px}
/* ---- J: black and white, light streaks, wide caps ---- */
.j{background:#0c0c0e; color:#fff; font-family:'Archivo'}
.j:before,.j:after{content:''; position:absolute; top:0; bottom:0; width:250px; background:repeating-linear-gradient(90deg,#fff 0 3px,transparent 3px 26px); opacity:.5}
.j:before{left:0; -webkit-mask-image:linear-gradient(90deg,#000,transparent),linear-gradient(#0000 0,#000 45%,#0000 100%); -webkit-mask-composite:source-in; mask-composite:intersect}
.j:after{right:0; -webkit-mask-image:linear-gradient(270deg,#000,transparent),linear-gradient(#0000 0,#000 55%,#0000 100%); -webkit-mask-composite:source-in; mask-composite:intersect}
.j h1{font:400 118px/.95 'Archivo Black'; text-transform:uppercase; letter-spacing:.01em}
.j .ln{width:4px; background:#e5007d}
.j .sub{font:500 30px/1.3 'Archivo'; color:#b9b9c0}
.j .hero{border:3px solid #fff; padding:30px 34px; display:flex; justify-content:space-between; align-items:center}
.j .hero b{font:400 54px/1 'Archivo Black'; text-transform:uppercase; display:block} .j .hero i{font:400 150px/.9 'Archivo Black'; font-style:normal}
.j .k{font:800 23px/1 'Archivo'; letter-spacing:.2em; text-transform:uppercase; color:#e5007d}
.j .r{border-bottom:2px solid #3a3a40} .j .r em{font:800 22px/1 'Archivo'; letter-spacing:.16em; text-transform:uppercase; font-style:normal; color:#b9b9c0}
.j .r strong{font:400 38px/1 'Archivo Black'; text-transform:uppercase; display:block} .j .r span{font:500 23px/1.3 'Archivo'; color:#b9b9c0} .j .r i{font:400 50px/1 'Archivo Black'; font-style:normal}
.j .sw{border:2px solid #fff} .j .box{border:2px solid #fff; padding:22px 24px} .j .box b{font:400 64px/1 'Archivo Black'; display:block} .j .smp{color:#b9b9c0}
/* ---- S: clay red, lime, court green ---- */
.s{background:#b4553d; color:#f4eedd; font-family:'Archivo'}
.s .mark{position:absolute; border:110px solid #efe54f; border-radius:50% 50% 50% 0; width:760px; height:760px}
.s h1{font:900 190px/.84 'Barlow Condensed'; text-transform:uppercase; color:#efe54f}
.s .sub{font:800 32px/1.25 'Archivo'}
.s .card{background:#1e4d3a; border-radius:34px; padding:30px 34px}
.s .hero{display:flex; justify-content:space-between; align-items:center} .s .hero b{font:900 84px/.9 'Barlow Condensed'; text-transform:uppercase; display:block} .s .hero i{font:900 190px/.8 'Barlow Condensed'; font-style:normal; color:#efe54f}
.s .k{font:800 23px/1 'Archivo'; letter-spacing:.16em; text-transform:uppercase; color:#efe54f}
.s .rows{background:#f4eedd; color:#1e4d3a; border-radius:34px; padding:8px 30px} .s .r{border-bottom:3px solid #1e4d3a22} .s .r:last-child{border:0}
.s .r em{font:800 22px/1 'Archivo'; letter-spacing:.14em; text-transform:uppercase; font-style:normal} .s .r strong{font:900 50px/.95 'Barlow Condensed'; text-transform:uppercase; display:block} .s .r span{font:500 23px/1.3 'Archivo'}
.s .r i{font:900 62px/1 'Barlow Condensed'; font-style:normal; color:#b4553d} .s .sw{border-radius:50%; border:3px solid #1e4d3a}
.s .box{background:#efe54f; color:#1e4d3a; border-radius:26px; padding:20px 24px} .s .box b{font:900 86px/.9 'Barlow Condensed'; display:block; text-transform:uppercase} .s .top{color:#f4eedd}
.s .pill{display:inline-block; background:#efe54f; color:#1e4d3a; border-radius:50px; padding:12px 26px; font:800 30px/1.1 'Archivo'}
/* ---- P: white, pastel pixel blocks ---- */
.p{background:#fff; color:#111; font-family:'Space Grotesk'}
.p .px{position:absolute}
.p h1{font:700 128px/.92 'Space Grotesk'; letter-spacing:-.04em}
.p h1 u{text-decoration:none; background:linear-gradient(90deg,#ff5fa2,#ff9a3d 50%,#2fd0c8); -webkit-background-clip:text; color:transparent}
.p .sub{font:500 32px/1.25 'Space Grotesk'; color:#444}
.p .hero{background:#111; color:#fff; padding:30px 34px; display:flex; justify-content:space-between; align-items:center} .p .hero b{font:700 64px/1 'Space Grotesk'; letter-spacing:-.03em; display:block}
.p .hero i{font:700 140px/.9 'Plex Mono'; font-style:normal; color:#ff9a3d; letter-spacing:-.06em}
.p .hero .sub{color:#cfcfcf}
.p .k{font:700 23px/1 'Plex Mono'; letter-spacing:.1em; text-transform:uppercase; color:#ff5fa2}
.p .r{border-bottom:3px solid #111} .p .r em{font:700 22px/1 'Plex Mono'; text-transform:uppercase; font-style:normal} .p .r strong{font:700 40px/1 'Space Grotesk'; letter-spacing:-.02em; display:block} .p .r span{font:500 23px/1.3 'Space Grotesk'; color:#444}
.p .r i{font:700 50px/1 'Plex Mono'; font-style:normal; letter-spacing:-.05em} .p .sw{border-radius:0; border:3px solid #111}
.p .box{padding:20px 24px; color:#111} .p .box b{font:700 70px/1 'Plex Mono'; letter-spacing:-.05em; display:block}
"""
def pixels(seed, x0, y0, cols, rows, size=60, flip=False):
    random.seed(seed); o = []; pal = ['#ff5fa2', '#ff86b8', '#ff9a3d', '#ffc27a', '#2fd0c8', '#8ae6e1']
    for c in range(cols):
        for r in range(rows):
            edge = (cols - c) if flip else c
            if random.random() < .95 - edge * (.9 / cols) - r * .03: o.append(f'<i class="px" style="left:{x0 + c * size}px;top:{y0 + r * size}px;width:{size}px;height:{size}px;background:{pal[(c * 2 + r + random.randint(0, 1)) % 6]}"></i>')
    return ''.join(o)
S = []
def sl(cls, body, pre=''): S.append(f'<section class="slide {cls}">{pre}<div class="safe">{body}<div class="smp">Sample · names made up</div></div></section>')
def top(): return '<div class="top"><span>2026 wrapped</span><span>Matches</span></div>'
def rows(): return '<div class="rows">' + ''.join(f'<div class="r"><span class="sw" style="background:{BELT[b]}"></span><em>{b}</em><div><strong>{n}</strong><span>{d}</span></div><i>{t}</i></div>' for b, n, d, t in SUBS) + '</div>'
def hero(): return f'<div class="hero card"><div><div class="k">Number one · purple belt</div><b style="margin:12px 0 8px">Jane Doe</b><span class="sub" style="font-size:26px">Armbar · Example BJJ</span></div><i>0:07</i></div>'
def riv(): return ('<div class="hero card" style="align-items:flex-start"><div><b>Owen Price</b><span class="sub" style="font-size:26px">City MMA</span><i style="display:block; margin-top:24px">3</i></div>'
                   '<div class="k" style="align-self:center; font-size:40px">v</div><div style="text-align:right"><b>Leo Wright</b><span class="sub" style="font-size:26px">Summit JJ</span><i style="display:block; margin-top:24px">2</i></div></div>')
def trio(colors=None): return '<div class="trio" style="margin-top:18px">' + ''.join(f'<div class="box" style="{"background:" + colors[i] if colors else ""}"><b>{a}</b><span class="k" style="color:inherit">{b}</span></div>' for i, (a, b) in enumerate((('5', 'Meetings'), ('3', 'Subs'), ('Nov', 'Decider')))) + '</div>'
# J
sl('j', '<div class="top"><span>Aus BJJ Rankings</span><span>2026</span></div><div style="display:flex; gap:34px; margin-top:330px"><div class="ln"></div><div><h1>Matches<br>of the<br>year</h1></div></div><div class="sub" style="margin-top:34px">The ones you’ll still talk about</div>')
sl('j', top() + '<h1 style="font-size:104px; margin-top:44px">Fastest sub</h1><div class="sub" style="margin:10px 0 26px">Quickest tap of 2026, and the best at every belt</div>' + hero() + '<div style="height:8px"></div>' + rows())
sl('j', top() + '<h1 style="font-size:96px; margin-top:44px">Rivalry of<br>the year</h1><div class="sub" style="margin:10px 0 30px">They met more than anyone else in 2026</div>' + riv() + trio() + '<div class="sub" style="margin-top:30px; color:#fff">Price won the fifth one to close the year 3–2.</div>')
# S
sl('s', '<div class="top"><span>Aus BJJ Rankings</span><span>2026</span></div><h1 style="margin-top:300px">Matches<br>of the<br>year</h1><div class="pill" style="margin-top:30px">the ones you’ll still talk about</div>', '<div class="mark" style="right:-260px; top:-380px; opacity:.9; transform:rotate(-45deg)"></div>')
sl('s', top() + '<h1 style="font-size:150px; margin-top:36px">Fastest sub</h1><div class="sub" style="margin:8px 0 22px">Quickest tap of 2026, and the best at every belt</div>' + hero() + '<div style="height:18px"></div>' + rows())
sl('s', top() + '<h1 style="font-size:140px; margin-top:36px">Rivalry of<br>the year</h1><div class="sub" style="margin:8px 0 24px">They met more than anyone else in 2026</div>' + riv() + trio() + '<div class="sub" style="margin-top:28px">Price won the fifth one to close the year 3–2.</div>')
# P
sl('p', '<div class="top"><span>Aus BJJ Rankings</span><span>2026</span></div><h1 style="margin-top:330px">Matches<br>of the <u>year</u></h1><div class="sub" style="margin-top:26px">The ones you’ll still talk about</div>', pixels(1, 0, 0, 18, 3) + pixels(2, 0, 1260, 18, 3, flip=True))
sl('p', top() + '<h1 style="font-size:108px; margin-top:40px">Fastest <u>sub</u></h1><div class="sub" style="margin:8px 0 24px">Quickest tap of 2026, and the best at every belt</div>' + hero() + '<div style="height:6px"></div>' + rows(), pixels(3, 0, 0, 18, 2) + pixels(4, 0, 1320, 18, 2, flip=True))
sl('p', top() + '<h1 style="font-size:104px; margin-top:40px">Rivalry of<br>the <u>year</u></h1><div class="sub" style="margin:8px 0 26px">They met more than anyone else in 2026</div>' + riv() + trio(['#ff86b8', '#ffc27a', '#8ae6e1']) + '<div class="sub" style="margin-top:28px; color:#111">Price won the fifth one to close the year 3–2.</div>', pixels(5, 0, 0, 18, 2) + pixels(6, 0, 1320, 18, 2, flip=True))
io.open(os.path.join(HERE, 'bars2.html'), 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
print('slides', len(S))
