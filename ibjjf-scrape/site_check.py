# Check which No-Gi Worlds podium names have an Australian profile on ausbjjrankings.com (owner-approved).
# An Australian profile shows a gym and a state code in its header; overseas athletes have neither.
# One request every 2 s (owner disabled the site rate limit); on a 403/429 waits 3 minutes and retries once, then stops.
import re, csv, html, json, os, sys, time, subprocess, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); SM = sys.argv[1]; OUT = os.path.join(HERE, 'history', 'site_profiles.json')
sl = set(re.findall(r'/athlete/([^/<]+)/', open(SM).read()))
def slug(n):
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', re.sub(r'\(.*?\)', '', n)).strip('-')
names = sorted({r['athlete'] for r in csv.DictReader(open(os.path.join(HERE, 'history', 'nogi_worlds_podiums.csv'), encoding='utf-8'))})
if len(sys.argv) > 2: only = set(json.load(open(sys.argv[2]))); names = [n for n in names if n in only]   # optional: restrict to a list of names
todo = {}
for n in names:
    w = slug(n).split('-')
    for s, kind in ((slug(n), 'full'), (w[0] + '-' + w[-1], 'first-last')):
        if s in sl: todo.setdefault(n, (s, kind))
done = json.load(open(OUT)) if os.path.exists(OUT) else {}
print('to check', len(todo), 'already', len(done), flush=True)
for i, (n, (s, kind)) in enumerate(sorted(todo.items())):
    if n in done: continue
    r = subprocess.run(['curl', '-sL', '-m', '40', '-A', 'owner-data-check/1.0', '-w', '\n%{http_code}', f'https://www.ausbjjrankings.com/athlete/{s}/'], capture_output=True, text=True)
    body, _, code = r.stdout.rpartition('\n')
    if code in ('403', '429'):   # rate limit: back off once, then stop
        time.sleep(180)
        r = subprocess.run(['curl', '-sL', '-m', '40', '-A', 'owner-data-check/1.0', '-w', '\n%{http_code}', f'https://www.ausbjjrankings.com/athlete/{s}/'], capture_output=True, text=True)
        body, _, code = r.stdout.rpartition('\n')
    if code != '200': print('stopped', code, s, flush=True); break
    b = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', body, flags=re.S)
    t = [x.strip() for x in re.sub(r'<[^>]+>', '\n', html.unescape(b)).split('\n') if x.strip()]
    k = t.index('Rating') if 'Rating' in t else 30; head = t[max(0, k - 8):k]
    st = next((x for x in head if x in ('NSW', 'VIC', 'QLD', 'WA', 'SA', 'TAS', 'ACT', 'NT')), None)
    done[n] = dict(slug=s, match=kind, state=st, header=head[-7:], rank=('Rank' in t[k:k + 8]))
    if i % 5 == 0: json.dump(done, open(OUT, 'w'), ensure_ascii=False, indent=0); print(i, n, st, flush=True)
    time.sleep(2)
json.dump(done, open(OUT, 'w'), ensure_ascii=False, indent=0); print('done', len(done), 'australian', sum(1 for v in done.values() if v['state']))
