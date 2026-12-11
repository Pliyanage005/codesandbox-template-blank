# IBJJF bracket scrape (bjjcompsystem.com), raw only. Same approach as the Pan Pacs / Euro No-Gi scrapes:
# one request every 3 s, no cookies, stops on 403/429 or a bot check. Writes raw/<id>_<UTCstamp>.json.
#   python brackets.py 3033            full pass
#   python brackets.py 3033 --prev raw/3033_x.json   carry over categories already complete in an earlier pass
import sys, re, html, json, time, subprocess, datetime, os
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = 'https://www.bjjcompsystem.com'
cl = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()
def get(path):
    r = subprocess.run(['curl', '-s', '-m', '60', '-w', '\n%{http_code}', BASE + path], capture_output=True, text=True)
    body, _, code = r.stdout.rpartition('\n')
    if code in ('403', '429') or 'Just a moment' in body[:2000]: sys.exit(f'stopped: {code} on {path}')
    time.sleep(3); return code, body
def parse(h):
    title = [cl(x) for x in re.findall(r"category-title__label[^>]*>(.*?)</span>", h, re.S)]
    age = re.search(r"category-title__age-division'>(.*?)</", h, re.S)
    ms = []
    for blk in h.split("<div class='tournament-category__match'>")[1:]:
        f = re.search(r"FIGHT (\d+):</span>\s*Mat (\d+)", blk); w = re.search(r"header__when'>(.*?)</div>", blk)
        mid = re.search(r"id='(match-[\d-]+)'", blk); comps = []
        for c in re.split(r"<div class='match-card__competitor(?=['\s])", blk)[1:3]:
            n = re.search(r"competitor-name'>(.*?)</div>", c, re.S); cb = re.search(r"club-name'>(.*?)</div>", c, re.S)
            cid = re.search(r"id='competitor-(\d*)'", c); seed = re.search(r"competitor-n'>(.*?)</span>", c, re.S)
            src = [cl(x) for x in re.findall(r"child-where'>(.*?)</div>", c, re.S)]; dq = re.search(r"match-card__disqualification[^>]*title=['\"]([^'\"]*)", c)
            comps.append(dict(id=cid.group(1) if cid else None, seed=cl(seed.group(1)) if seed else None, name=cl(n.group(1)) if n else None,
                              club=cl(cb.group(1)) if cb else None, loser='match-competitor--loser' in c, dq=html.unescape(dq.group(1)) if dq else None, src=src or None))
        ms.append(dict(match=mid.group(1) if mid else None, fight=int(f.group(1)) if f else None, mat=int(f.group(2)) if f else None,
                       when=cl(w.group(1)) if w else None, final='tournament-category__final-label' in blk.split('match-card')[0], comps=comps))
    return dict(age=cl(age.group(1)) if age else None, labels=title, matches=ms)
def done(c):   # every match has two named competitors and a loser marked
    return bool(c['matches']) and all(len(m['comps']) == 2 and all(k['name'] for k in m['comps']) and any(k['loser'] for k in m['comps']) for m in c['matches'])
tid = sys.argv[1]; prev = {}
if '--prev' in sys.argv: prev = {k: v for k, v in json.load(open(sys.argv[sys.argv.index('--prev') + 1]))['categories'].items() if v.get('complete')}
cats = {}
for g, sex in ((1, 'Male'), (2, 'Female')):
    code, h = get(f'/tournaments/{tid}/categories?gender_id={g}&locale=en')
    for cid, body in re.findall(r'categories/(\d+)">(.*?)</a>', h, re.S): cats[cid] = dict(sex=sex, card=cl(body))
print('categories', len(cats), 'carried', len(prev), flush=True)
out = {}
for i, (cid, meta) in enumerate(sorted(cats.items())):
    if cid in prev: out[cid] = prev[cid]; continue
    code, h = get(f'/tournaments/{tid}/categories/{cid}?locale=en')
    c = parse(h); c.update(meta, http=code, fetched=datetime.datetime.utcnow().isoformat() + 'Z'); c['complete'] = done(c); out[cid] = c
    if i % 25 == 0: print(i, cid, meta['card'], len(c['matches']), c['complete'], flush=True)
stamp = datetime.datetime.utcnow().strftime('%Y%m%dT%H%M%SZ'); p = os.path.join(HERE, 'raw', f'{tid}_{stamp}.json')
json.dump(dict(tournament=tid, scraped=stamp, categories=out), open(p, 'w'), ensure_ascii=False)
print('wrote', p, 'categories', len(out), 'complete', sum(1 for c in out.values() if c['complete']), 'matches', sum(len(c['matches']) for c in out.values()))
