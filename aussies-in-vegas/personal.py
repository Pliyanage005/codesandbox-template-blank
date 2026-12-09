# Personal watch list in Sri Lanka time (Vegas + 13.5 h), sorted by start time, same look as build.py.
#   python personal.py && node shoot.js personal.html wl  -> export/wl-1..N.png
import os, io, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
src = io.open(os.path.join(HERE, 'build.py'), encoding='utf-8').read().split('\nS = []')[0]
exec(src)
WANT = ['Hancock', 'Kade G Ryan', 'Husmek', 'Quayle', 'Tonkin', 'Angelevski', 'Justin Robert Robertson', 'El Kheir', 'Bui', 'Budd', 'Nassibli',
        'Pascoe-Carletti', 'Elhami', 'Unal', 'Puszka', 'Tuzon', 'Matilda']
L = []
for w in WANT:
    m = [x for x in ALL if w.lower() in x['athlete'].lower()]; assert len(m) == 1, w; L.append(m[0])
for x in L: x['sl'] = x['t'] + datetime.timedelta(hours=13, minutes=30)
L.sort(key=lambda x: (x['t'], x['name']))
cut = next(i for i, x in enumerate(L) if x['t'].day > 10)          # slide 1 = the first night, slide 2 = the rest
parts = [L[:cut], L[cut:]]
S = []
for p, part in enumerate(parts):
    rows, d0 = '', None
    for x in part:
        d = x['sl'].strftime('%a %d %b').replace(' 0', ' ')
        if d != d0: rows += f'<div><div class="g">{d}</div></div>'; d0 = d
        rows += (f'<div class="row"><div class="a">{e(x["name"])}<span>{tm(x["sl"])} · Mat {x["mat"]}</span></div>'
                 f'<div class="b"><em><b>{x["belt"]} · {e(div(x["division"]))}</b> · {opp(x)}</em><span>{x["t"].strftime("%a")} {tm(x["t"])} Vegas</span></div></div>')
    S.append(P(f'<div class="stack">{emblem(100)}<div class="t"><div class="h1" style="font-size:84px">Watch list</div>'
               f'<div class="h3" style="margin-top:4px">Sri Lanka time · then Vegas · {p + 1}/{len(parts)}</div></div></div><div class="sched">{rows}</div>', 30, pw=850))
io.open(os.path.join(HERE, 'personal.html'), 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
print('slides', len(S), [len(p) for p in parts])
