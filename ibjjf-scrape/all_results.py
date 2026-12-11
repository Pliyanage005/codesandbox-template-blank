# Everyone, not only Aussies: flat match list and podiums per division from the latest raw scrape.
#   python all_results.py -> matches_all.csv, podiums_all.csv
import json, glob, re, os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
src = sorted(glob.glob(os.path.join(HERE, 'raw', '3033_*.json')))[-1]; d = json.load(open(src))['categories']
def key(m):
    g = re.match(r'\w+ (\d+)/(\d+) at (\d+):(\d+) (AM|PM)', m['when'] or '')
    return (int(g[2]), int(g[3]) % 12 + (12 if g[5] == 'PM' else 0), int(g[4])) if g else (99, 0, 0)
M = csv.writer(open(os.path.join(HERE, 'matches_all.csv'), 'w', newline='', encoding='utf-8'))
M.writerow(['category_id', 'sex', 'division', 'fight', 'mat', 'when', 'final', 'winner', 'winner_club', 'winner_id', 'loser', 'loser_club', 'loser_id', 'note'])
P = csv.writer(open(os.path.join(HERE, 'podiums_all.csv'), 'w', newline='', encoding='utf-8'))
P.writerow(['category_id', 'sex', 'division', 'medal', 'athlete', 'club', 'athlete_id'])
nm = npod = people = 0; seen = set()
for cid, c in sorted(d.items()):
    played = sorted([m for m in c['matches'] if any(k['loser'] for k in m['comps'])], key=key)
    for m in c['matches']:
        for k in m['comps']:
            if k['name']: seen.add((k['id'], k['name']))
    for m in played:
        w = next((k for k in m['comps'] if not k['loser']), None); l = next(k for k in m['comps'] if k['loser'])
        if not w or not w['name']: continue
        M.writerow([cid, c['sex'], c['card'], m['fight'], m['mat'], m['when'], int(m['final']), w['name'], w['club'], w['id'], l['name'], l['club'], l['id'], l['dq'] or w['dq'] or '']); nm += 1
    fin = [m for m in played if m['final']]
    if fin:
        f = fin[0]; npod += 1
        for k in sorted(f['comps'], key=lambda k: k['loser']):
            P.writerow([cid, c['sex'], c['card'], 'silver' if k['loser'] else 'gold', k['name'], k['club'], k['id']])
        done = {k['name'] for k in f['comps']}
        for k in f['comps']:
            prev = [m for m in played if m is not f and any(q['name'] == k['name'] for q in m['comps'])]
            if prev:
                for q in prev[-1]['comps']:
                    if q['loser'] and q['name'] not in done: P.writerow([cid, c['sex'], c['card'], 'bronze', q['name'], q['club'], q['id']]); done.add(q['name'])
print(os.path.basename(src), 'divisions', len(d), 'with a final fought', npod, 'matches fought', nm, 'competitors', len(seen))
