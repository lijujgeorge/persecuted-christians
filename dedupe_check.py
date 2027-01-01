#!/usr/bin/env python3
"""Flag possible duplicate incidents in data.json: same countryCode, dates within 7 days,
and similar locations or titles. Also flags identical URLs."""
import json, re, sys, datetime, difflib, itertools
STOP = set("the a an of in on and for to at by with as after during near state county lga district village town region province".split())
def parse(d):
    m = re.match(r'^(\d{4})(?:-(\d{2})(?:-(\d{2}))?)?$', str(d))
    if not m: return None, None
    y, mo, da = int(m[1]), int(m[2] or 0), int(m[3] or 0)
    if mo and da: s = e = datetime.date(y, mo, da)
    elif mo:
        s = datetime.date(y, mo, 1); e = (datetime.date(y + (mo == 12), mo % 12 + 1, 1) - datetime.timedelta(days=1))
    else: s, e = datetime.date(y, 1, 1), datetime.date(y, 12, 31)
    return s, e
def gap(a, b):
    (s1, e1), (s2, e2) = parse(a), parse(b)
    if None in (s1, s2): return None
    if e1 < s2: return (s2 - e1).days
    if e2 < s1: return (s1 - e2).days
    return 0
def words(t): return {w for w in re.findall(r"[a-z]+", t.lower()) if w not in STOP and len(w) > 2}
def sim(a, b):
    wa, wb = words(a), words(b)
    j = len(wa & wb) / max(1, len(wa | wb))
    return max(j, difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio() - 0.3)
# Pairs reviewed by hand and confirmed to be different events.
# (Former #2 was removed as a duplicate of #1: same Dec 4 Plateau/Jos attacks; #1's source already cites that video.)
REVIEWED = {
    (7, 10): "shared generic opendoors.org homepage URL; Yelwata 2025 vs North Korea, different events",
    (1, 3): "same calendar dates but different states: Barkin Ladi, Plateau vs Borgu, Niger State; separately reported 52-body figures",
    (1, 43): "Plateau Barkin Ladi attacks vs Payadana, Borno, Dec 1 church burning",
    (3, 43): "Niger State Borgu attacks vs Payadana, Borno",
    (43, 45): "same LGA (Askira-Uba) and 7 days apart, but distinct communities and dates: Payadana Dec 1 vs Wachirakabi Nov 24",
    (46, 52): "same district (Jalpaiguri, West Bengal), 3 days apart, but distinct events: Rhema Pentecostal Church, Siliguri, Dec 6 vs pre-Christmas event at Danguajhar tea estate, Dec 9; Alt News and The Telegraph describe them as two separate attacks",
    (48, 49): "same LGA (Hong, Adamawa), 2 days apart, but distinct communities and dates: Gashala villages Dec 5-6 vs Mbalwaha Dec 8; Daily Trust Dec 9 reports Mbalwaha as a later, separate attack",
    (63, 75): "same township (Mindat, Chin State) but distinct churches and dates: Duk Imnu United Methodist Church Dec 19 vs Kyan Imnu Baptist Church Dec 24 (BRI reported each separately)",
    (56, 58): "different states and dates: Dzurok, Michika LGA, Adamawa State (Dec 20) vs Shullum Ba'asin, Barkin Ladi LGA, Plateau State (Dec 21)",
    (72, 77): "different districts and dates: Zenbaba, Shirka (Dec. 24) vs Habro and Guba Koricha churches (Dec. 28-29)",
}
path = sys.argv[1] if len(sys.argv) > 1 else 'data.json'
inc = json.load(open(path))['incidents']
flags = 0
ids = [i['id'] for i in inc]
if len(ids) != len(set(ids)): print("DUPLICATE IDS"); flags += 1
for a, b in itertools.combinations(inc, 2):
    note = REVIEWED.get((a['id'], b['id']))
    if note:
        print(f"REVIEWED #{a['id']} / #{b['id']}: {note}"); continue
    if a['url'] == b['url']:
        print(f"SAME URL: #{a['id']} / #{b['id']}"); flags += 1
    if (a.get('countryCode') or '') != (b.get('countryCode') or ''): continue
    g = gap(a['date'], b['date'])
    if g is None or g > 7: continue
    ls, ts = sim(a['location'], b['location']), sim(a['title'], b['title'])
    if ls >= 0.25 or ts >= 0.25:
        flags += 1
        print(f"FLAG #{a['id']} ({a['date']}) vs #{b['id']} ({b['date']}) gap={g}d loc={ls:.2f} title={ts:.2f}\n  A: {a['location']} | {a['title']}\n  B: {b['location']} | {b['title']}")
print(f"{len(inc)} incidents checked, {flags} flagged")
