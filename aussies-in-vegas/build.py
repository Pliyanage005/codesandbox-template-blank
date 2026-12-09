# Aussies in Vegas (IBJJF No-Gi Worlds 2026) with bracket details: day, time, mat and first opponent for every Aussie.
#   python build.py && node shoot.js  -> export/av-1..N.png + export/overview.png
# Data: schedule.json (from the public brackets, 9 Dec 2026). Times are Las Vegas local; AEDT = +19 h.
import os, io, json, html, re, collections, datetime, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); e = html.escape
ALL = json.load(io.open(os.path.join(HERE, 'schedule.json'), encoding='utf-8'))
BELTS = ['black', 'brown', 'purple', 'blue']
BC = {'black': ('#111', '#c8102e'), 'brown': ('#6b3f1d', '#111'), 'purple': ('#5b2a86', '#111'), 'blue': ('#1f4fd1', '#111')}
FIX = {'Aaron Peter O Hare': "Aaron O'Hare", 'Victoria Eliana Gonzalez Palma': 'Victoria Gonzalez Palma', 'Sirena Alexis Allen-de Guzman': 'Sirena Allen-de Guzman',
       "Jake Francis O'driscoll": "Jake O'Driscoll", 'Karim Amgad A. Y. Karass': 'Karim Karass'}
SUFFIX = {'jr', 'jr.', 'v', 'ii', 'iii', 'filho', 'neto'}
def short(n):
    if n in FIX: return FIX[n]
    w = n.split()
    while len(w) > 2 and w[-1].lower() in SUFFIX: w.pop()
    return w[0] + ' ' + w[-1]
def div(d):
    age, sex, wt = [s.strip() for s in d.split('/')]; wt = re.sub(r'\s*\(.*\)', '', wt)
    pre = ('M' + age.split()[1] + ' ') if age.startswith('Master') else ('J' + age.split()[1] + ' ') if age.startswith('Juvenile') else ''
    return pre + wt + (' W' if sex == 'Female' else '')
GSHORT = {'Absolute MMA Australia': 'Absolute MMA', 'EJJ Australia': 'EJJ', 'Secret Kumite in the Woods': 'Secret Kumite', 'Siraj Complete Australia': 'Siraj Complete',
          'de Been 100% Jiu-Jitsu': 'de Been 100%', 'Six Blades Jiu-Jitsu': 'Six Blades', 'TCL Fortitude JJ Australia': 'TCL Fortitude', 'Gracie Barra Australia': 'Gracie Barra',
          'Randwick Alavanca Jiu-Jitsu Academy': 'Randwick Alavanca', 'Equipe Tsunami BJJ Australia': 'Equipe Tsunami', 'Gracie Barra Newcastle City': 'GB Newcastle City',
          'Gracie Barra Bondi': 'GB Bondi', 'Airlie Beach Escape Jiu-Jitsu': 'Airlie Beach Escape', 'Gracie Elite Australia': 'Gracie Elite',
          'Immersion Mixed Martial Arts': 'Immersion MMA', 'Ortiz Martial Arts Academy': 'Ortiz MA Academy', 'Arte Suave (Pty Ltd) - The Gentle Art': 'Arte Suave',
          'AJJ - Kings MMA': 'Kings MMA', 'Garra Brazilian Jiu-Jitsu - Darra - Brisbane': 'Garra BJJ Darra', 'SJJA Jiu-Jitsu Academy': 'SJJA', 'Chess Club Jiu-Jitsu': 'Chess Club JJ',
          'Corvus Grappling Collective': 'Corvus Grappling', 'Atos JJ International': 'Atos', 'Roger Gracie West Bristol': 'Roger Gracie Bristol', 'Australian Limitless Squad': 'Aus Limitless Squad'}
for x in ALL:
    x['t'] = datetime.datetime.fromisoformat(x['vegas']); x['name'] = short(x['athlete']); x['gym'] = GSHORT.get(x['team'], x['team'])
gyms = sorted(collections.Counter(x['gym'] for x in ALL).items(), key=lambda kv: (-kv[1], kv[0].lower()))
by = {b: sorted([x for x in ALL if x['belt'] == b], key=lambda x: (x['t'], x['name'])) for b in BELTS}
days = collections.Counter(x['t'].strftime('%a') for x in ALL)
def tm(t): return t.strftime('%I:%M %p').lstrip('0')
def opp(x):
    o = x['opp']
    if o.get('name'): return f"vs {e(short(o['name']))} <i>{e(o['club'])}</i>"
    return f"vs winner of {e(short(o['of'][0]).split()[-1])} / {e(short(o['of'][1]).split()[-1])}"

FONT = ''.join(f"@font-face{{font-family:'Barlow Condensed'; font-weight:{w}; src:url(fonts/barlow-condensed-latin-{w}-normal.woff2)}}" for w in (500, 600, 700, 800, 900))
CSS = FONT + """
:root{--navy:#0b1f4b; --blue:#1f4fd1; --gold:#ffcf00; --gold2:#ffd83d; --white:#fff}
*{box-sizing:border-box; margin:0; padding:0} body{background:#222}
.slide{position:relative; width:1080px; height:1440px; overflow:hidden; background-size:cover; font-family:'Barlow Condensed'; color:var(--white)}
.mark{position:absolute; left:60px; top:190px; font:900 26px/1 'Barlow Condensed'; letter-spacing:.12em; color:var(--navy); text-transform:uppercase}
.ring{position:absolute; left:505px; transform:translate(-50%,-50%); border-radius:50%; border:26px solid var(--blue); opacity:.9}
.panel{position:absolute; left:505px; transform:translateX(-50%); background:var(--navy); border-radius:28px; box-shadow:0 18px 0 rgba(0,0,0,.18); text-align:center}
.em{position:relative; margin:0 auto; border-radius:50%; background:radial-gradient(circle at 50% 38%, #24449c, #0b1f4b 70%); border:10px solid var(--white); outline:14px solid var(--gold); outline-offset:6px; display:flex; flex-direction:column; align-items:center; justify-content:center}
.em b{font:900 1em/.9 'Barlow Condensed'; letter-spacing:.06em; color:var(--gold); text-transform:uppercase}
.em s{text-decoration:none; font:800 .34em/1 'Barlow Condensed'; letter-spacing:.3em; color:var(--white); text-transform:uppercase; margin-top:.3em}
.em u{text-decoration:none; color:var(--gold2); font-size:.7em; line-height:1}
.yr{position:absolute; left:50%; bottom:-24px; transform:translateX(-50%); background:var(--gold); color:var(--navy); font:900 40px/1 'Barlow Condensed'; padding:6px 18px 3px; letter-spacing:.08em}
.stack{display:flex; align-items:center; justify-content:center; gap:22px}
.t{text-align:left; text-transform:uppercase}
.h1{font:900 118px/.86 'Barlow Condensed'; letter-spacing:.01em}
.h2{font:700 76px/.9 'Barlow Condensed'; color:var(--gold)}
.h3{font:600 36px/1.1 'Barlow Condensed'; letter-spacing:.14em; margin-top:10px}
.blocks{display:flex; gap:14px; justify-content:center; margin-top:26px}
.blk{background:var(--gold); color:var(--navy); font:900 72px/1 'Barlow Condensed'; padding:12px 20px 6px; min-width:130px}
.blk small{display:block; font:800 24px/1.2 'Barlow Condensed'; letter-spacing:.14em; text-transform:uppercase}
.note{font:600 28px/1.25 'Barlow Condensed'; letter-spacing:.06em; text-transform:uppercase; margin-top:26px; color:#dfe6ff}
.corner{position:absolute; font:700 22px/1.15 'Barlow Condensed'; letter-spacing:.08em; text-transform:uppercase; color:var(--navy)}
.belt{position:relative; flex:none; border-radius:50%; border:8px solid var(--white); outline:10px solid var(--gold); outline-offset:5px; overflow:hidden}
.belt i{position:absolute; top:0; bottom:0; right:22%; width:26%}
.sched{width:790px; margin:16px auto 0; text-align:left}
.sched .g{display:inline-block; font:800 22px/1 'Barlow Condensed'; letter-spacing:.14em; color:var(--navy); background:var(--gold); padding:5px 10px 3px; margin:10px 0 2px; text-transform:uppercase}
.row{padding:5px 0 4px; border-bottom:1px solid rgba(255,255,255,.14)}
.row .a{display:flex; justify-content:space-between; align-items:baseline; font:800 31px/1.05 'Barlow Condensed'; letter-spacing:.02em; text-transform:uppercase; white-space:nowrap}
.row .a span{color:var(--gold2); font-size:27px; padding-left:12px}
.row .b{display:flex; justify-content:space-between; gap:14px; font:600 23px/1.15 'Barlow Condensed'; letter-spacing:.03em; color:#cfd8f5; white-space:nowrap}
.row .b em{font-style:normal; overflow:hidden; text-overflow:ellipsis; min-width:0}
.row .b i{font-style:normal; color:#93a3d6; font-weight:500}
.row .b span{flex:none; color:var(--white); text-transform:uppercase}
.gy{width:760px; margin:20px auto 0; text-align:left; display:grid; grid-template-columns:1fr 1fr; column-gap:30px; grid-auto-flow:column}
.gy div{display:flex; justify-content:space-between; font:700 25px/1.36 'Barlow Condensed'; letter-spacing:.02em; text-transform:uppercase; white-space:nowrap; border-bottom:1px solid rgba(255,255,255,.12)}
.gy span{color:var(--gold2); font-weight:800}
"""
PT, PW, PH, RING = 200, 700, 960, 1010
N = [0]
FOOT = ('<div class="corner" style="left:60px; bottom:190px">Unofficial · not<br>affiliated with IBJJF</div>'
        '<div class="corner" style="right:130px; bottom:190px; text-align:right">More at<br><b>ausbjjrankings.com</b></div>')
def P(inner, pad=40, foot=True, pw=PW):
    N[0] += 1
    return (f'<section class="slide" style="background-image:url(art/ground-{N[0]}.png)">'
            f'<div class="ring" style="width:{RING}px; height:{RING}px; top:{PT + PH // 2}px"></div>'
            f'<div class="panel" style="top:{PT}px; width:{pw}px; height:{PH}px; padding:{pad}px 30px">{inner}</div>' + (FOOT if foot else '') + '</section>')
def emblem(d, yr=''):
    y = f'<div class="yr">{e(yr)}</div>' if yr else ''
    return f'<div class="em" style="width:{d}px; height:{d}px; font-size:{d * .27:.0f}px"><u>★</u><b>Vegas</b>{"<s>No-Gi Worlds</s>" if d >= 250 else ""}{y}</div>'
def belt(b, d): c, bar = BC[b]; return f'<div class="belt" style="width:{d}px; height:{d}px; background:{c}"><i style="background:{bar}"></i></div>'
def title(h1, h2, h3): return f'<div class="t"><div class="h1">{e(h1)}</div><div class="h2">{e(h2)}</div><div class="h3">{e(h3)}</div></div>'

S = []
S.append(P(emblem(380, '2026') + f'<div class="stack" style="margin-top:64px">{title("Aussies", "in Vegas", "Mats · times · opponents")}</div>', foot=False))
S.append(P(emblem(220) + f'<div class="stack" style="margin-top:36px">{title(f"{len(ALL)} Aussies", "on the mats", "Las Vegas · 10–12 Dec")}</div>'
    + '<div class="blocks">' + ''.join(f'<div class="blk">{len(by[b])}<small>{b}</small></div>' for b in BELTS) + '</div>'
    + f'<div class="note">Thu {days["Thu"]} · Fri {days["Fri"]} · Sat {days["Sat"]} first matches<br>Times are Las Vegas local · add 19 hrs for AEDT</div>'))
PER = 10
DAY = {'Thu': 'Thu 10 Dec', 'Fri': 'Fri 11 Dec', 'Sat': 'Sat 12 Dec'}
for b in BELTS:
    L = by[b]; k = -(-len(L) // PER); per = -(-len(L) // k)
    for p in range(k):
        rows, d0 = '', None
        for x in L[p * per:(p + 1) * per]:
            d = x['t'].strftime('%a')
            if d != d0: rows += f'<div><div class="g">{DAY[d]}</div></div>'; d0 = d
            rows += (f'<div class="row"><div class="a">{e(x["name"])}<span>{tm(x["t"])} · Mat {x["mat"]}</span></div>'
                     f'<div class="b"><em>{opp(x)}</em><span>{e(div(x["division"]))} · {x["size"]} in bracket</span></div></div>')
        S.append(P(f'<div class="stack">{belt(b, 96)}<div class="t"><div class="h1" style="font-size:84px">{b} belts</div>'
                   f'<div class="h3" style="margin-top:4px">First match · Vegas time{f" · {p + 1}/{k}" if k > 1 else ""}</div></div></div><div class="sched">{rows}</div>', 30, pw=850))
k = -(-len(gyms) // 2)
S.append(P(f'<div class="stack">{emblem(120)}<div class="t"><div class="h1" style="font-size:84px">By gym</div><div class="h3" style="margin-top:4px">{len(gyms)} teams · {len(ALL)} Aussies</div></div></div>'
           f'<div class="gy" style="grid-template-rows:repeat({k},auto)">' + ''.join(f'<div>{e(g)}<span>{n}</span></div>' for g, n in gyms) + '</div>', 34, pw=850))
S.append(P(emblem(260) + f'<div class="stack" style="margin-top:44px">{title("Results", "after the finals", "Follow @ausbjjrankings")}</div>'
           '<div class="note">Missed an Aussie? Tag them below</div>'))
subprocess.run([sys.executable, os.path.join(HERE, 'art', 'ground.py'), str(len(S))], check=True)
io.open(os.path.join(HERE, 'slides.html'), 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
print('slides', len(S), {b: len(by[b]) for b in BELTS}, dict(days), gyms[:3], len(gyms))
