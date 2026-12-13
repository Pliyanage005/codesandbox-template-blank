# Best-effort list of Australian(-based) No-Gi Worlds podiums 2007-2026 and "how many before" stats for this year's medals.
# IBJJF publishes academy, not nationality. An athlete counts as Australian here if they are on this year's team list,
# ever medalled under an academy matched by AUS (below), or are named in EXTRA (added by hand; edit as needed).
import csv, json, re, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
H = list(csv.DictReader(open(os.path.join(HERE, 'history', 'nogi_worlds_podiums.csv'), encoding='utf-8')))
TEAM = {x['athlete']: x for x in json.load(open(os.path.join(HERE, '..', 'aussies-in-vegas', 'schedule.json')))}
AUS = re.compile(r'(?i)austral|^dominance$|^maromba academia international$|^garage jiu-jitsu$|^southside brazilian jiu-jitsu$|^mach one$|^angel mma$|^draig$')
EXTRA = {'Nicholas Maglicic', 'Adele Marie Fornarino', 'Levi Jones-Leary', 'Lachlan S. M. Giles', 'Liwia Giles', 'Craig Benjamin Jones (repetido  180150)',
         # confirmed as Australian by the site owner's profile check
         'Fiona Louise Muxlow', 'Oliver Vincent Silvestro', 'Emma Jane Metcalf', 'Jesse-James Parr', 'Hope Ellen Douglass'}
aus = set(TEAM) | EXTRA | {r['athlete'] for r in H if AUS.search(r['academy'])}
# 2026 juveniles are published as initials: map back to this year's team by initial + surname + academy
def fix(r):
    if r['year'] == '2026' and re.match(r'^[A-Z]\. ', r['athlete']):
        for n, x in TEAM.items():
            if n[0] == r['athlete'][0] and n.split()[-1] == r['athlete'].split()[-1] and x['team'].split()[0] == r['academy'].split()[0]: return dict(r, athlete=n)
    return r
A = [fix(r) for r in H]; A = [r for r in A if r['athlete'] in aus]
csv.DictWriter(open(os.path.join(HERE, 'history', 'aussie_nogi_worlds_podiums.csv'), 'w', newline='', encoding='utf-8'), fieldnames=list(H[0])).writerows([dict(zip(H[0], H[0]))] + A)
if __name__ == '__main__':
    print('aussie placings', len(A), collections.Counter((r['year'], r['place']) for r in A if r['place'] == '1'))
    ordn = lambda n: {1: '1st', 2: '2nd', 3: '3rd'}.get(n, f'{n}th')
    for r in [r for r in A if r['year'] == '2026']:
        prev = [p for p in A if p['year'] < '2026']
        g = lambda **k: sorted({(p['athlete'], p['year']) for p in prev if all(p[a] == r[a] for a in k.get('same', [])) and (p['place'] == '1' if k.get('gold') else True)}, key=lambda t: t[1])
        ppl = lambda L: sorted({a for a, _ in L if a != r['athlete']})
        line = f"{r['place']} {r['athlete']} | {r['sex']} {r['age']} {r['belt']} {r['weight']}"
        if r['place'] == '1':
            line += f"\n    prior Aussie golds, same age+belt (any sex/weight): {g(gold=1, same=['age', 'belt'])}"
            line += f"\n    prior Aussie golds, same sex+age+belt: {g(gold=1, same=['sex', 'age', 'belt'])}"
            line += f"\n    prior Aussie golds, exact division: {g(gold=1, same=['sex', 'age', 'belt', 'weight'])}"
        line += f"\n    prior Aussie medals, exact division: {g(same=['sex', 'age', 'belt', 'weight'])}"
        print(line)
