# Aussie results so far from the latest raw scrape: record per division, medals where the final has been fought.
import json, glob, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(sorted(glob.glob(os.path.join(HERE, 'raw', '3033_*.json')))[-1]))['categories']
A = {x['athlete']: x for x in json.load(open(os.path.join(HERE, '..', 'aussies-in-vegas', 'schedule.json')))}
def key(m):
    g = re.match(r'\w+ (\d+)/(\d+) at (\d+):(\d+) (AM|PM)', m['when'] or '')
    return (int(g[2]), int(g[3]) % 12 + (12 if g[5] == 'PM' else 0), int(g[4])) if g else (99, 0, 0)
out = []
for cid, c in d.items():
    played = sorted([m for m in c['matches'] if any(k['loser'] for k in m['comps'])], key=key)
    fin = [m for m in played if m['final']]
    medal = {}
    if fin:
        f = fin[0]
        for k in f['comps']:
            medal[k['name']] = 'silver' if k['loser'] else 'gold'
            prev = [m for m in played if m is not f and any(q['name'] == k['name'] for q in m['comps'])]
            if prev:
                for q in prev[-1]['comps']:
                    if q['loser']: medal.setdefault(q['name'], 'bronze')
    for n in A:
        ms = [m for m in played if any(k['name'] == n for k in m['comps'])]
        pend = [m for m in c['matches'] if m['when'] and m not in played and any(k['name'] == n for k in m['comps'])]
        if not ms and not pend: continue
        w = sum(1 for m in ms for k in m['comps'] if k['name'] == n and not k['loser']); l = len(ms) - w
        last = ms[-1] if ms else None
        lost_to = next((k['name'] for k in last['comps'] if k['name'] != n), None) if last and l else None
        out.append(dict(name=n, belt=A[n]['belt'], division=c['card'], w=w, l=l, medal=medal.get(n), lost_to=lost_to, upcoming=pend[0]['when'] if pend and not l else None,
                        day=(last['when'].split()[0] if last else None),
                        next=(dict(when=pend[0]['when'], final=pend[0]['final'], mat=pend[0]['mat'], opp=next((k['name'] for k in pend[0]['comps'] if k['name'] != n), None)) if pend and not l else None)))
json.dump(out, open(os.path.join(HERE, 'aussie_results.json'), 'w'), indent=1, ensure_ascii=False)
for r in sorted(out, key=lambda r: ({'gold': 0, 'silver': 1, 'bronze': 2}.get(r['medal'], 3), -r['w'], r['name'])):
    if r['w'] + r['l']: print(f"{r['medal'] or '-':6} | {r['name']} | {r['division']} | {r['w']}-{r['l']} | lost to {r['lost_to']}")
print('not yet fought:', sum(1 for r in out if not r['w'] + r['l']))
