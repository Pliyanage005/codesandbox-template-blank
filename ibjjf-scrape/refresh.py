# Re-fetch only the given categories and write a new raw file based on the latest one.
#   python refresh.py 3033 <cid> [<cid> ...]
import json, glob, datetime, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'brackets.py')).read().split("tid = sys.argv[1]")[0])
tid = sys.argv[1]; D = json.load(open(sorted(glob.glob(os.path.join(HERE, 'raw', f'{tid}_*.json')))[-1]))
now = lambda: datetime.datetime.now(datetime.timezone.utc)
for cid in sys.argv[2:]:
    code, h = get(f'/tournaments/{tid}/categories/{cid}?locale=en'); c = parse(h); o = D['categories'][cid]
    c.update(sex=o['sex'], card=o['card'], http=code, fetched=now().isoformat()); c['complete'] = done(c); D['categories'][cid] = c
    print(cid, c['card'], code, 'complete' if c['complete'] else 'open')
stamp = now().strftime('%Y%m%dT%H%M%SZ'); D['scraped'] = stamp
json.dump(D, open(os.path.join(HERE, 'raw', f'{tid}_{stamp}.json'), 'w'), ensure_ascii=False); print('wrote', stamp)
