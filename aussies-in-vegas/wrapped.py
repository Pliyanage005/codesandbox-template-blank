# No-Gi Worlds 2026 wrapped: the whole Aussie campaign, from ../ibjjf-scrape (aussie_results.json + latest raw scrape).
#   python wrapped.py && node shoot.js wrapped.html wrap  -> export/wrap-1..N.png
import os, io, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
exec(io.open(os.path.join(HERE, 'results2.py'), encoding='utf-8').read().split('\nS = []')[0])
CSS += """
.kv{width:780px; margin:26px auto 0; text-align:left}
.kv div{display:flex; justify-content:space-between; align-items:baseline; gap:20px; font:700 34px/1.2 'Barlow Condensed'; letter-spacing:.03em; text-transform:uppercase; white-space:nowrap; border-bottom:1px solid rgba(255,255,255,.14); padding:15px 0 11px}
.kv b{font:900 50px/1 'Barlow Condensed'; color:var(--gold2)}
.kv small{display:block; font:600 24px/1.2 'Barlow Condensed'; color:#cfd8f5; letter-spacing:.04em}
.sub{font:800 26px/1 'Barlow Condensed'; letter-spacing:.16em; text-transform:uppercase; color:var(--gold2); text-align:left; width:780px; margin:26px auto 0}
"""
nm = lambda n: BY[n]['name']
pw = collections.Counter(); pl = collections.Counter(); pm = collections.Counter()
for r in R: pw[r['name']] += r['w']; pl[r['name']] += r['l']
for r in med: pm[r['name']] += 1
W, L = sum(pw.values()), sum(pl.values())
gym = collections.Counter(BY[r['name']]['gym'] for r in med); belt = collections.Counter(r['belt'] for r in med)
top = pw.most_common(1)[0]; multi = [n for n, c in pm.items() if c > 1]
def tal(rs, fs=34): return '<div class="tal" style="margin-top:10px">' + ''.join(
    f'<div style="font-size:{fs}px; line-height:{1.5 if fs > 30 else 1.36}"><i style="background:{COL[r["medal"]]}"></i>{e(nm(r["name"]))}<span>{BY[r["name"]]["belt"]} · {e(dv(r["division"]))}</span></div>' for r in rs) + '</div>'
def big(h, z=1.3): return h.replace('zoom:1.12; width:705px', f'zoom:{z}; width:{int(790 / z)}px')
S = []
S.append(P(emblem(380) + f'<div class="stack" style="margin-top:64px">{title("No-Gi Worlds", "Wrapped", "Australian team · 2026")}</div>', foot=False))
S.append(P(emblem(220) + f'<div class="stack" style="margin-top:36px">{title(f"{len(med)} medals", f"{len(pm)} Aussies", "On the podium in Las Vegas")}</div>'
    + '<div class="blocks">' + ''.join(f'<div class="blk">{cnt[m]}<small>{m}</small></div>' for m in ORDER) + '</div>'
    + f'<div class="note">{len(BY)} Australians · 3 days · {W} wins</div>'))
S.append(P(head('World champions', f'{cnt["gold"]} gold medals') + big(podium([r for r in med if r['medal'] == 'gold']), 1.22), 30, pw=850))
S.append(P(head('Silver', f'{cnt["silver"]} runners-up') + big(podium([r for r in med if r['medal'] == 'silver'])), 30, pw=850))
S.append(P(head('Bronze', f'{cnt["bronze"]} medals') + tal([r for r in med if r['medal'] == 'bronze'], 28), 30, pw=880))
S.append(P(head('By the numbers', 'Three days in Las Vegas') + '<div class="kv">'
    + f'<div><span>Match record<small>Every Aussie, every division</small></span><b>{W}–{L}</b></div>'
    + f'<div><span>Won at least one match<small>Of {len(BY)} Australians</small></span><b>{sum(1 for n in BY if pw[n])}</b></div>'
    + f'<div><span>Most wins<small>{e(nm(top[0]))}</small></span><b>{top[1]}</b></div>'
    + f'<div><span>Two medals each<small>{e(", ".join(nm(n).split()[-1] for n in sorted(multi, key=lambda n: nm(n).split()[-1])))}</small></span><b>{len(multi)}</b></div>'
    + f'<div><span>Biggest day<small>Saturday · purple belts and juveniles</small></span><b>{sum(1 for r in med if r["day"] == "Sat")}</b></div>'
    + '</div>', 34, pw=880))
import csv
HIST = [r for r in csv.DictReader(io.open(os.path.join(SC, 'history', 'nogi_worlds_podiums.csv'), encoding='utf-8')) if r['year'] != '2026']
past = lambda n: [r for r in HIST if r['athlete'] == n]
newbies = [n for n in pm if not past(n)]
FIRSTS = [  # national context from ../ibjjf-scrape/aussie_history.py (IBJJF published results 2007-2025; best-effort list of Australians)
    ('Nadia Frankland', '3rd Aussie adult black belt world champion', 'After Fornarino and Maglicic (2025) · first at middleweight'),
    ('India Risby', '3rd Aussie to win the brown belt open class', 'After Maryanne Mullahy (2013) and Nadia Frankland (2023)'),
    ('Spencer Quayle', 'First Aussie medal at brown belt rooster', '2nd Aussie man to win adult brown gold'),
    ('Shantelle Thompson', 'First Aussie Master 3 black belt world champion', 'No Australian had won gold at Master 3 black belt before'),
    ('Piia Iivonen', 'Only Aussie Master 4 black belt champion', 'Feather gold in 2025 and again in 2026'),
]
frows = ''.join(f'<div class="row" style="padding:10px 0 8px"><div class="a" style="font-size:38px">{e(a)}</div>'
                f'<div class="b" style="font-size:27px; display:block; white-space:normal"><b style="color:var(--gold2)">{e(b)}</b><br>{e(c)}</div></div>' for a, b, c in FIRSTS)
S.append(P(head('In the record books', 'Australians at No-Gi Worlds') + f'<div class="sched" style="width:790px">{frows}</div>'
           + f'<div class="note" style="margin-top:16px; font-size:26px">{len(med)} medals · the most by Australians at one No-Gi Worlds<br>'
             '<span style="font-size:22px; color:#93a3d6">From IBJJF published results 2007–2025 · previous best 16</span></div>', 30, pw=880))
SILV = [  # silver and bronze stand-outs, checked against ausbjjrankings.com profiles
    ('Harrison Everett', '3rd Aussie man in an adult purple belt final', 'After Craig Jones (2015) and Kade Ryan (2025)'),
    ('Mia Balos', 'First Aussie girl to medal at Juvenile 1', 'Blue belt heavy'),
    ('Sean Juatan', 'First Aussie juvenile medal at rooster', '2nd Aussie boy in a Juvenile 1 final'),
    ("Aaron O'Hare", 'First Aussie to medal at Master 6', 'Brown belt heavy'),
]
BRNZ = [
    ('Tegan Krarup', 'First Aussie women on a Master 3 black belt podium', 'Light · alongside Shantelle Thompson'),
    ('Marcos Souza', 'First Aussie man to medal at Master 3 brown belt', 'Medium heavy'),
    ('Scott Peisley', 'First Aussie man to medal at Master 2 purple belt', 'Feather'),
]
for ttl, L, fa, fb, pd in (('Silver', SILV, 52, 34, 26), ('Bronze', BRNZ, 58, 35, 42)):
    fr = ''.join(f'<div class="row" style="padding:{pd}px 0 {pd - 2}px"><div class="a" style="font-size:{fa}px">{e(a)}</div>'
                 f'<div class="b" style="font-size:{fb}px; display:block; white-space:normal"><b style="color:var(--gold2)">{e(b)}</b><br>{e(c)}</div></div>' for a, b, c in L)
    S.append(P(head('In the record books', ttl + ' medals') + f'<div class="sched" style="width:790px">{fr}</div>'
               + '<div class="note" style="margin-top:16px; font-size:22px; color:#93a3d6">From IBJJF published results 2007–2025</div>', 30, pw=880))
gl = gym.most_common(); k = -(-len(gl) // 2)
S.append(P(head('Medals by gym', f'{len(gl)} gyms on the podium')
    + f'<div class="rec" style="grid-template-rows:repeat({k},auto); zoom:1.12; width:700px">' + ''.join(f'<div>{e(g)}<span>{c}</span></div>' for g, c in gl) + '</div>'
    + '<div class="sub">By belt</div><div class="blocks" style="margin-top:14px">' + ''.join(f'<div class="blk">{belt[b]}<small>{b}</small></div>' for b in ('black', 'brown', 'purple', 'blue')) + '</div>', 34, pw=880))
ava = []
for c in RAW.values():
    for m in c['matches']:
        if len(m['comps']) == 2 and all(k['name'] in BY for k in m['comps']) and any(k['loser'] for k in m['comps']):
            ava.append((m['when'], c['card'], next(k['name'] for k in m['comps'] if not k['loser']), next(k['name'] for k in m['comps'] if k['loser'])))
DAYN = {'Thu': 'Thursday', 'Fri': 'Friday', 'Sat': 'Saturday'}
ava.sort(key=lambda r: list(DAYN).index(r[0].split()[0]))
cards = ''.join(
    f'<div style="width:780px; margin:26px auto 0; padding:26px 30px 24px; border:3px solid rgba(255,255,255,.2); border-radius:22px; text-align:left">'
    f'<div style="font:800 26px/1 \'Barlow Condensed\'; letter-spacing:.14em; text-transform:uppercase; color:var(--gold2)">{DAYN[w.split()[0]]} · {BY[a]["belt"]} belt · {e(dv(card))}</div>'
    f'<div style="font:900 64px/1 \'Barlow Condensed\'; text-transform:uppercase; margin-top:14px">{e(nm(a))}</div>'
    f'<div style="font:600 28px/1.2 \'Barlow Condensed\'; letter-spacing:.06em; text-transform:uppercase; color:#cfd8f5">{e(BY[a]["gym"])}</div>'
    f'<div style="font:800 30px/1 \'Barlow Condensed\'; letter-spacing:.2em; text-transform:uppercase; color:var(--gold2); margin:14px 0 10px">defeated</div>'
    f'<div style="font:900 50px/1 \'Barlow Condensed\'; text-transform:uppercase; color:#cfd8f5">{e(nm(b))}</div>'
    f'<div style="font:600 28px/1.2 \'Barlow Condensed\'; letter-spacing:.06em; text-transform:uppercase; color:#93a3d6">{e(BY[b]["gym"])}</div></div>' for w, card, a, b in ava)
S.append(P(head('Aussie v Aussie', f'{len(ava)} all-Australian matches') + cards, 34, pw=880))
big10 = []
for c in RAW.values():
    names = {k['name'] for m in c['matches'] for k in m['comps'] if k['name']}
    f = [m for m in c['matches'] if m['final'] and any(k['loser'] for k in m['comps'])]
    if f: w = next(k for k in f[0]['comps'] if not k['loser']); big10.append((len(names), c['sex'], c['card'], w['name'], w['club']))
big10 = sorted(big10, key=lambda r: -r[0])[:10]
def bcard(card):
    w = card.split(); i = next(i for i, t in enumerate(w) if t.isupper() and len(t) > 2)
    return f"{w[i].lower()} belt</b> · {' '.join(w[:i]).lower()} {' '.join(w[i + 1:]).lower()}"
rows = ''.join(f'<div class="row"><div class="a">{e(short(n))}<span>{k} athletes</span></div>'
               f'<div class="b"><em><b>{bcard(card)} {"men" if sex == "Male" else "women"}</em><span>{e(club.split(" - ")[0])}</span></div></div>' for k, sex, card, n, club in big10)
S.append(P(head('Biggest 10', 'Winners of the 10 largest divisions') + f'<div class="sched" style="zoom:1.04; width:759px">{rows}</div>', 30, pw=850))
S.append(P(emblem(260) + f'<div class="stack" style="margin-top:44px">{title("That’s a wrap", "No-Gi Worlds 2026", "Follow @ausbjjrankings")}</div>'
           '<div class="note">Missed an Aussie? Tag them below</div>'))
io.open(os.path.join(HERE, 'wrapped.html'), 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
print('slides', len(S), cnt, W, L, top, multi)
