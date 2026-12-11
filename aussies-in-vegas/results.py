# Aussie medals so far at No-Gi Worlds 2026, from ../ibjjf-scrape (aussie_results.json + latest raw scrape).
#   python results.py && node shoot.js results.html res  -> export/res-1..N.png
import os, io, json, glob
HERE = os.path.dirname(os.path.abspath(__file__))
exec(io.open(os.path.join(HERE, 'build.py'), encoding='utf-8').read().split('\nS = []')[0])
SC = os.path.join(HERE, '..', 'ibjjf-scrape')
R = json.load(io.open(os.path.join(SC, 'aussie_results.json'), encoding='utf-8'))
RAW = json.load(io.open(sorted(glob.glob(os.path.join(SC, 'raw', '3033_*.json')))[-1], encoding='utf-8'))['categories']
BY = {x['athlete']: x for x in ALL}
def final_opp(name, division):
    for c in RAW.values():
        if c['card'] == division:
            for m in c['matches']:
                if m['final'] and any(k['name'] == name for k in m['comps']): return next(k['name'] for k in m['comps'] if k['name'] != name)
def dv(card):                      # "Adult BROWN Open Class" -> "Open Class", "Master 2 PURPLE Feather" -> "M2 Feather"
    w = card.split(); i = next(i for i, t in enumerate(w) if t.isupper() and len(t) > 2)
    age = ' '.join(w[:i]); pre = ('M' + age.split()[1] + ' ') if age.startswith('Master') else ('J' + age.split()[1] + ' ') if age.startswith('Juvenile') else ''
    return pre + ' '.join(w[i + 1:])
fought = [r for r in R if r['w'] + r['l']]
med = [r for r in fought if r['medal']]; ORDER = ['gold', 'silver', 'bronze']
med.sort(key=lambda r: (ORDER.index(r['medal']), -r['w'], r['name']))
cnt = {m: sum(1 for r in med if r['medal'] == m) for m in ORDER}
people = sorted({r['name'] for r in fought})
CSS += """
.g.gold{background:#ffcf00} .g.silver{background:#d9dde6} .g.bronze{background:#d98a4a}
.rec{width:760px; margin:20px auto 0; text-align:left; display:grid; grid-template-columns:1fr 1fr; column-gap:30px; grid-auto-flow:column}
.rec div{display:flex; justify-content:space-between; font:700 25px/1.36 'Barlow Condensed'; letter-spacing:.02em; text-transform:uppercase; white-space:nowrap; border-bottom:1px solid rgba(255,255,255,.12)}
.rec span{color:var(--gold2); font-weight:800}
"""
S = []
S.append(P(emblem(380) + f'<div class="stack" style="margin-top:64px">{title("Aussie medals", "No-Gi Worlds", "Day one · Las Vegas")}</div>', foot=False))
S.append(P(emblem(220) + f'<div class="stack" style="margin-top:36px">{title(f"{len(med)} medals", "after day one", f"{len(set(r['name'] for r in med))} Aussies on the podium")}</div>'
    + '<div class="blocks">' + ''.join(f'<div class="blk">{cnt[m]}<small>{m}</small></div>' for m in ORDER) + '</div>'
    + f'<div class="note">{len(people)} Aussies fought on Thursday · Black belts Friday<br>Purple belts and juveniles Saturday</div>'))
rows, m0 = '', None
for r in med:
    if r['medal'] != m0: rows += f'<div><div class="g {r["medal"]}">{r["medal"]}</div></div>'; m0 = r['medal']
    x = BY[r['name']]
    if r['medal'] == 'gold': how = f"beat {e(short(final_opp(r['name'], r['division'])))} in the final"
    elif r['medal'] == 'silver': how = f"lost the final to {e(short(r['lost_to']))}"
    else: how = f"lost to {e(short(r['lost_to']))} in the semi-final"
    rows += (f'<div class="row"><div class="a">{e(x["name"])}<span>{e(dv(r["division"]))}</span></div>'
             f'<div class="b"><em><b>{x["belt"]} belt</b> · {how}</em><span>{e(x["gym"])} · {r["w"]}-{r["l"]}</span></div></div>')
S.append(P(f'<div class="stack">{emblem(100)}<div class="t"><div class="h1" style="font-size:84px">Podium</div>'
           f'<div class="h3" style="margin-top:4px">Aussie medals · day one</div></div></div><div class="sched">{rows}</div>', 30, pw=850))
rest = {}
for r in fought:
    if r['name'] in {m['name'] for m in med}: continue
    a = rest.setdefault(r['name'], [0, 0]); a[0] += r['w']; a[1] += r['l']
rl = sorted(rest.items(), key=lambda kv: (-kv[1][0], kv[1][1], BY[kv[0]]['name']))
k = -(-len(rl) // 2)
S.append(P(f'<div class="stack">{emblem(100)}<div class="t"><div class="h1" style="font-size:84px">Day one</div>'
           f'<div class="h3" style="margin-top:4px">The rest · wins – losses</div></div></div>'
           f'<div class="rec" style="grid-template-rows:repeat({k},auto)">' + ''.join(f'<div>{e(BY[n]["name"])}<span>{w}–{l}</span></div>' for n, (w, l) in rl) + '</div>', 34, pw=850))
S.append(P(emblem(260) + f'<div class="stack" style="margin-top:44px">{title("More to come", "two days left", "Follow @ausbjjrankings")}</div>'
           '<div class="note">Black belts Friday<br>Purple belts and juveniles Saturday</div>'))
io.open(os.path.join(HERE, 'results.html'), 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
print('slides', len(S), cnt, len(people), len(rl))
