# Per-day stories: one per gold medallist of that day, plus that day's medal list.
#   python story2.py [Fri 2 | Sat 3] && node shoot_story.js story<N>.html story<N>  -> export/story<N>-1..K.png
import os, io, sys
DAY, DN = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ('Fri', '2')
HERE = os.path.dirname(os.path.abspath(__file__))
exec(io.open(os.path.join(HERE, 'story.py'), encoding='utf-8').read().split('\nS = []')[0])
S = []; COL = {'gold': '#ffcf00', 'silver': '#d9dde6', 'bronze': '#d98a4a'}
golds = [n for n in order if any(r['medal'] == 'gold' and r['day'] == DAY for r in people[n])]
for i, n in enumerate(golds, 1):
    G['ground'](int(DN) * 250 + i).save(os.path.join(HERE, 'art', f'sground-d{DN}-{i}.png'))
    x = BY[n]; ms = sorted(people[n], key=lambda r: ORDER.index(r['medal'])); rows = ''
    for r in ms:
        if r['medal'] == 'gold': how = f"Beat {e(short(final_opp(n, r['division'])))} in the final"
        elif r['medal'] == 'silver': how = f"Lost the final to {e(short(r['lost_to']))}"
        else: how = f"Semi-final · lost to {e(short(r['lost_to']))}"
        rows += f'<div class="md"><div class="c {r["medal"]}">{r["medal"]}</div><div><div class="d">{e(dv(r["division"]))}</div><div class="s">{how} · {r["w"]}–{r["l"]}</div></div></div>'
    S.append(f'<section class="slide story" style="background-image:url(art/sground-d{DN}-{i}.png)"><div class="mark2">No-Gi Worlds 2026 · Aussie medals</div>'
             f'<div class="ring" style="width:1010px; height:1010px; top:860px"></div>'
             f'<div class="panel" style="top:340px; width:860px; padding:50px 30px 60px">{emblem(250)}'
             f'<div class="nm">{e(x["name"].split(" ", 1)[0])}<br>{e(x["name"].split(" ", 1)[1])}</div>'
             f'<div class="gymb">World champion · {x["belt"]} belt</div><div class="s" style="font:600 32px/1.3 \'Barlow Condensed\'; letter-spacing:.1em; text-transform:uppercase; color:#cfd8f5; margin-top:8px">{e(x["gym"])}</div>{rows}</div>'
             f'<div class="foot">Unofficial · not affiliated with IBJJF<br><b>ausbjjrankings.com</b></div></section>')
G['ground'](int(DN) * 444).save(os.path.join(HERE, 'art', f'sground-d{DN}-all.png'))
D2 = [r for r in R if r['day'] == DAY]
allr = sorted(D2, key=lambda r: (ORDER.index(r['medal']), -r['w'], r['name']))
big = len(allr) <= 7; PADR = '26px 0 22px' if big else '13px 0 10px'; FN = 40 if big else 37; EM = 200 if big else 120
rows = ''.join(f'<div style="display:flex; align-items:center; gap:14px; margin:0 30px; padding:{PADR}; border-top:2px solid rgba(255,255,255,.14); text-align:left; white-space:nowrap">'
               f'<span style="flex:none; width:34px; height:34px; border-radius:50%; background:{COL[r["medal"]]}; border:4px solid #fff"></span>'
               f'<span style="font:800 {FN}px/1 \'Barlow Condensed\'; text-transform:uppercase">{e(BY[r["name"]]["name"])}</span>'
               f'<span style="margin-left:auto; font:600 27px/1 \'Barlow Condensed\'; letter-spacing:.03em; color:#cfd8f5; text-transform:uppercase">{BY[r["name"]]["belt"]} · {e(dv(r["division"]).replace("Master ", "M").replace("Juvenile ", "Juv "))}</span></div>' for r in allr)
cnt = {m: sum(r['medal'] == m for r in D2) for m in ORDER}
tally = ' · '.join(f'{cnt[m]} {m}' for m in ORDER if cnt[m])
S.append(f'<section class="slide story" style="background-image:url(art/sground-d{DN}-all.png)"><div class="mark2">No-Gi Worlds 2026 · Las Vegas</div>'
         f'<div class="ring" style="width:1010px; height:1010px; top:900px"></div>'
         f'<div class="panel" style="top:330px; width:880px; padding:40px 24px 36px">{emblem(EM)}'
         f'<div class="nm" style="font-size:84px; margin-top:16px">Day {DN} Aussie medals</div>'
         f'<div class="gymb" style="font-size:34px; margin:8px 0 18px">{len(D2)} medals · {tally}</div>{rows}</div>'
         f'<div class="foot" style="bottom:352px">Unofficial · not affiliated with IBJJF · <b>ausbjjrankings.com</b></div></section>')
io.open(os.path.join(HERE, f'story{DN}.html'), 'w', encoding='utf-8').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(S)}</body></html>')
print('stories', len(S), golds, cnt)
