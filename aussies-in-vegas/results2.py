# Aussie medals after day two at No-Gi Worlds 2026, from ../ibjjf-scrape (aussie_results.json + latest raw scrape).
#   python results2.py && node shoot.js results2.html res2  -> export/res2-1..N.png
import os, io, json, glob
HERE = os.path.dirname(os.path.abspath(__file__))
exec(io.open(os.path.join(HERE, 'build.py'), encoding='utf-8').read().split('\nS = []')[0])
SC = os.path.join(HERE, '..', 'ibjjf-scrape')
R = json.load(io.open(os.path.join(SC, 'aussie_results.json'), encoding='utf-8'))
RAW = json.load(io.open(sorted(glob.glob(os.path.join(SC, 'raw', '3033_*.json')))[-1], encoding='utf-8'))['categories']
BY = {x['athlete']: x for x in ALL}; ORDER = ['gold', 'silver', 'bronze']
def final_opp(name, division):
    for c in RAW.values():
        if c['card'] == division:
            for m in c['matches']:
                if m['final'] and any(k['name'] == name for k in m['comps']): return next(k['name'] for k in m['comps'] if k['name'] != name)
def dv(card):
    w = card.split(); i = next(i for i, t in enumerate(w) if t.isupper() and len(t) > 2)
    age = ' '.join(w[:i]); pre = ('M' + age.split()[1] + ' ') if age.startswith('Master') else ('J' + age.split()[1] + ' ') if age.startswith('Juvenile') else ''
    return pre + ' '.join(w[i + 1:])
fought = [r for r in R if r['w'] + r['l']]
med = sorted([r for r in fought if r['medal']], key=lambda r: (ORDER.index(r['medal']), -r['w'], r['name']))
fri = [r for r in fought if r['day'] == 'Fri']; mfri = [r for r in med if r['day'] == 'Fri']
cnt = {m: sum(1 for r in med if r['medal'] == m) for m in ORDER}
alive = [r for r in fought if r['next'] and not r['medal']]
CSS += """
.g.gold{background:#ffcf00} .g.silver{background:#d9dde6} .g.bronze{background:#d98a4a}
.rec{width:760px; margin:20px auto 0; text-align:left; display:grid; grid-template-columns:1fr 1fr; column-gap:30px; grid-auto-flow:column}
.rec div{display:flex; justify-content:space-between; font:700 25px/1.36 'Barlow Condensed'; letter-spacing:.02em; text-transform:uppercase; white-space:nowrap; border-bottom:1px solid rgba(255,255,255,.12)}
.rec span{color:var(--gold2); font-weight:800}
.tal{width:780px; margin:22px auto 0; text-align:left}
.tal div{display:flex; align-items:center; gap:16px; font:800 34px/1.5 'Barlow Condensed'; letter-spacing:.02em; text-transform:uppercase; white-space:nowrap; border-bottom:1px solid rgba(255,255,255,.12)}
.tal i{flex:none; width:24px; height:24px; border-radius:50%; border:3px solid #fff}
.tal span{margin-left:auto; font:600 26px/1 'Barlow Condensed'; color:#cfd8f5; letter-spacing:.03em}
"""
def aedt_of(when):
    import datetime, re
    g = re.match(r'\w+ (\d+)/(\d+) at (\d+):(\d+) (AM|PM)', when)
    t = datetime.datetime(2026, int(g[1]), int(g[2]), int(g[3]) % 12 + (12 if g[5] == 'PM' else 0), int(g[4])) + datetime.timedelta(hours=19)
    return t.strftime('%I:%M %p').lstrip('0')
COL = {'gold': '#ffcf00', 'silver': '#d9dde6', 'bronze': '#d98a4a'}
def head(a, b): return f'<div class="stack">{emblem(100)}<div class="t"><div class="h1" style="font-size:84px">{a}</div><div class="h3" style="margin-top:4px">{b}</div></div></div>'
def podium(rs):
    rows, m0 = '', None
    for r in rs:
        if r['medal'] != m0: rows += f'<div><div class="g {r["medal"]}">{r["medal"]}</div></div>'; m0 = r['medal']
        x = BY[r['name']]
        if r['medal'] == 'gold': how = f"beat {e(short(final_opp(r['name'], r['division'])))} in the final"
        elif r['medal'] == 'silver': how = f"lost the final to {e(short(r['lost_to']))}"
        else: how = f"lost to {e(short(r['lost_to']))} in the semis"
        rows += (f'<div class="row"><div class="a">{e(x["name"])}<span>{e(dv(r["division"]))}</span></div>'
                 f'<div class="b"><em><b>{x["belt"]} belt</b> · {how}</em><span>{e(x["gym"])} · {r["w"]}-{r["l"]}</span></div></div>')
    z = 1.12 if len(rs) <= 8 else 1
    return f'<div class="sched" style="zoom:{z}; width:{int(790 / z)}px">{rows}</div>'
S = []
S.append(P(emblem(380) + f'<div class="stack" style="margin-top:64px">{title("Aussie medals", "No-Gi Worlds", "Day two · Las Vegas")}</div>', foot=False))
S.append(P(emblem(220) + f'<div class="stack" style="margin-top:36px">{title(f"{len(med)} medals", "after two days", f"{len(set(r['name'] for r in med))} Aussies on the podium")}</div>'
    + '<div class="blocks">' + ''.join(f'<div class="blk">{cnt[m]}<small>{m}</small></div>' for m in ORDER) + '</div>'
    + f'<div class="note">{len(mfri)} new medals on Friday from {len(set(r["name"] for r in fri))} Aussies on the mats<br>Purple belts and juveniles Saturday</div>'))
for r in alive:
    x = BY[r['name']]; nx = r['next']; w = nx['when'].split(' at ')
    if nx['final']:
        S.append(P(emblem(220) + f'<div class="stack" style="margin-top:36px">{title(x["name"], "in the final", f"{x['belt']} belt · adult {dv(r['division'])}")}</div>'
            + f'<div class="note" style="font-size:34px; line-height:1.35">vs {e(short(nx["opp"]))}<br>Saturday {w[1].lstrip("0")} Las Vegas · Mat {nx["mat"]}<br>Sunday {aedt_of(nx["when"])} Sydney / Melbourne</div>'
            + f'<div class="note">{e(x["gym"])} · {r["w"]}–{r["l"]} so far · silver at worst</div>'))
S.append(P(head('Day two', 'Friday medals') + podium(mfri), 30, pw=850))
S.append(P(head('Medal table', 'Every Aussie medal so far') + '<div class="tal">' + ''.join(
    f'<div><i style="background:{COL[r["medal"]]}"></i>{e(BY[r["name"]]["name"])}<span>{BY[r["name"]]["belt"]} · {e(dv(r["division"]))}</span></div>' for r in med) + '</div>', 34, pw=880))
rest = {}
for r in fri:
    if r['medal'] or r in alive: continue
    a = rest.setdefault(r['name'], [0, 0]); a[0] += r['w']; a[1] += r['l']
for n in {r['name'] for r in mfri} | {r['name'] for r in alive}: rest.pop(n, None)
rl = sorted(rest.items(), key=lambda kv: (-kv[1][0], kv[1][1], BY[kv[0]]['name'])); k = -(-len(rl) // 2)
S.append(P(head('Day two', 'The rest · wins – losses') + f'<div class="rec" style="grid-template-columns:1fr; grid-auto-flow:row; zoom:1.26; width:600px">'
           + ''.join(f'<div>{e(BY[n]["name"])}<span>{w}–{l}</span></div>' for n, (w, l) in rl) + '</div>', 34, pw=850))
left = len({r['name'] for r in R if not r['w'] + r['l']})
S.append(P(emblem(260) + f'<div class="stack" style="margin-top:44px">{title("One day left", "Saturday", "Follow @ausbjjrankings")}</div>'
           f'<div class="note">{left} Aussies still to fight<br>Adult purple belts · juveniles · blue-belt masters</div>'))
io.open(os.path.join(HERE, 'results2.html'), 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
print('slides', len(S), cnt, len(mfri), len(rl), [r['name'] for r in alive])
