# Parse IBJJF's published No-Gi Worlds podiums (history/nogi_worlds_<year>.html) into history/nogi_worlds_podiums.csv.
import re, html, glob, csv, os
HERE = os.path.dirname(os.path.abspath(__file__)); rows = []
BELTS = {'white', 'blue', 'purple', 'brown', 'black'}
for p in sorted(glob.glob(os.path.join(HERE, 'history', 'nogi_worlds_*.html'))):
    y = int(re.search(r'(\d{4})\.html', p)[1]); h = html.unescape(open(p, encoding='utf-8', errors='ignore').read())
    h = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', h, flags=re.S | re.I)
    L = [x.strip() for x in re.sub(r'<[^>]+>', '\n', h).split('\n') if x.strip()]
    s = L.index('by category') + 1 if 'by category' in L else 0; div = None; i = s
    while i < len(L):
        x = L[i]; parts = [q.strip() for q in x.split(' / ')]
        if len(parts) == 4 and any(q.lower() in BELTS for q in parts):
            sex = next(q for q in parts if q in ('Male', 'Female')); belt = next(q for q in parts if q.lower() in BELTS).lower()
            rest = [q for q in parts if q != sex and q.lower() != belt]; div = (sex, rest[0], belt, re.sub(r'\s*\(.*\)', '', rest[1])); i += 1; continue
        if div and x in ('1', '2', '3') and i + 2 < len(L):
            rows.append((y, *div, int(x), L[i + 1], L[i + 2])); i += 3; continue
        i += 1
rows = sorted(set(rows))
csv.writer(open(os.path.join(HERE, 'history', 'nogi_worlds_podiums.csv'), 'w', newline='', encoding='utf-8')).writerows([('year', 'sex', 'age', 'belt', 'weight', 'place', 'athlete', 'academy')] + rows)
import collections; print(len(rows), sorted(collections.Counter(r[0] for r in rows).items()))
