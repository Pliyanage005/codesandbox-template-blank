# One Instagram story (1080x1920) per Aussie medallist at No-Gi Worlds 2026.
#   python story.py && node shoot.js story.html story 1920  -> export/story-1..N.png
import os, io, json, glob, re
HERE = os.path.dirname(os.path.abspath(__file__))
exec(io.open(os.path.join(HERE, 'build.py'), encoding='utf-8').read().split('\nS = []')[0])
gsrc = io.open(os.path.join(HERE, 'art', 'ground.py')).read().split('here = ')[0].replace('1440', '1920')
G = {}; exec(gsrc, G)
SC = os.path.join(HERE, '..', 'ibjjf-scrape')
R = [r for r in json.load(io.open(os.path.join(SC, 'aussie_results.json'), encoding='utf-8')) if r['medal']]
RAW = json.load(io.open(sorted(glob.glob(os.path.join(SC, 'raw', '3033_*.json')))[-1], encoding='utf-8'))['categories']
BY = {x['athlete']: x for x in ALL}; ORDER = ['gold', 'silver', 'bronze']
def final_opp(name, division):
    for c in RAW.values():
        if c['card'] == division:
            for m in c['matches']:
                if m['final'] and any(k['name'] == name for k in m['comps']): return next(k['name'] for k in m['comps'] if k['name'] != name)
def dv(card):
    w = card.split(); i = next(i for i, t in enumerate(w) if t.isupper() and len(t) > 2)
    age = ' '.join(w[:i]); pre = (age + ' ') if age != 'Adult' else ''
    return pre + ' '.join(w[i + 1:])
people = {}
for r in R: people.setdefault(r['name'], []).append(r)
order = sorted(people, key=lambda n: (min(ORDER.index(r['medal']) for r in people[n]), -len(people[n]), n))
CSS += """
.slide.story{height:1920px}
.story .panel{left:540px; border-radius:36px}
.story .ring{left:540px}
.story .mark2{position:absolute; left:0; right:0; top:270px; text-align:center; font:900 30px/1 'Barlow Condensed'; letter-spacing:.2em; color:var(--navy); text-transform:uppercase}
.story .foot{position:absolute; left:0; right:0; bottom:360px; text-align:center; font:700 24px/1.25 'Barlow Condensed'; letter-spacing:.1em; color:var(--navy); text-transform:uppercase}
.nm{font:900 124px/.88 'Barlow Condensed'; text-transform:uppercase; margin-top:44px}
.gymb{font:700 40px/1.1 'Barlow Condensed'; letter-spacing:.12em; text-transform:uppercase; color:var(--gold); margin-top:14px}
.md{display:flex; align-items:center; gap:24px; text-align:left; margin:30px 30px 0; padding-top:26px; border-top:2px solid rgba(255,255,255,.16)}
.md .c{flex:none; width:112px; height:112px; border-radius:50%; display:flex; align-items:center; justify-content:center; font:900 25px/1 'Barlow Condensed'; letter-spacing:.04em; color:var(--navy); text-transform:uppercase; border:6px solid var(--white)}
.md .c.gold{background:#ffcf00} .md .c.silver{background:#d9dde6} .md .c.bronze{background:#d98a4a}
.md .d{font:800 50px/1 'Barlow Condensed'; text-transform:uppercase}
.md .s{font:600 30px/1.2 'Barlow Condensed'; letter-spacing:.03em; color:#cfd8f5; margin-top:6px}
"""
S = []
for i, n in enumerate(order, 1):
    G['ground'](i * 31).save(os.path.join(HERE, 'art', f'sground-{i}.png'))
    x = BY[n]; ms = sorted(people[n], key=lambda r: ORDER.index(r['medal'])); rows = ''
    for r in ms:
        if r['medal'] == 'gold': how = f"Beat {e(short(final_opp(n, r['division'])))} in the final"
        elif r['medal'] == 'silver': how = f"Lost the final to {e(short(r['lost_to']))}"
        else: how = f"Semi-final · lost to {e(short(r['lost_to']))}"
        rows += f'<div class="md"><div class="c {r["medal"]}">{r["medal"]}</div><div><div class="d">{e(dv(r["division"]))}</div><div class="s">{how} · {r["w"]}–{r["l"]}</div></div></div>'
    best = ms[0]['medal']; head = {'gold': 'World champion', 'silver': 'Silver medal', 'bronze': 'Bronze medal'}[best] if len(ms) == 1 else (
        'World champion' if best == 'gold' else f'Double {best}')
    S.append(f'<section class="slide story" style="background-image:url(art/sground-{i}.png)"><div class="mark2">No-Gi Worlds 2026 · Aussie medals</div>'
             f'<div class="ring" style="width:1010px; height:1010px; top:860px"></div>'
             f'<div class="panel" style="top:340px; width:860px; padding:50px 30px 60px">{emblem(250)}'
             f'<div class="nm">{e(x["name"].split(" ", 1)[0])}<br>{e(x["name"].split(" ", 1)[1])}</div>'
             f'<div class="gymb">{e(head)} · {x["belt"]} belt</div><div class="s" style="font:600 32px/1.3 \'Barlow Condensed\'; letter-spacing:.1em; text-transform:uppercase; color:#cfd8f5; margin-top:8px">{e(x["gym"])}</div>{rows}</div>'
             f'<div class="foot">Unofficial · not affiliated with IBJJF<br><b>ausbjjrankings.com</b></div></section>')
io.open(os.path.join(HERE, 'story.html'), 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
print('stories', len(S), order)
