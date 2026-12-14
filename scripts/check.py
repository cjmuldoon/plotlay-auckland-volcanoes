# Checks the numbers on the page: the people and dwellings within 1, 2 and 5 km of any vent, recounted from the Stats NZ
# SA1s in raw/ (each SA1 counted where its centre falls) against the bands in data/bands.geojson, and each vent's own
# counts against a straight-line distance from its point.
#   python scripts/check.py
import csv, json, math
S = json.load(open('data/summary.json'))
sa1 = [(float(r['lat']), float(r['lng']), int(r['people']), int(r['dwellings'])) for r in csv.DictReader(open('raw/statsnz-sa1-2023-auckland-field.csv'))]
def inside(x, y, ring):
    c = False
    for i in range(len(ring) - 1):
        (x1, y1), (x2, y2) = ring[i], ring[i + 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def in_multi(x, y, polys): return any(inside(x, y, p[0]) and not any(inside(x, y, h) for h in p[1:]) for p in polys)
bands = {f['properties']['key']: f['geometry']['coordinates'] for f in json.load(open('data/bands.geojson'))['features']}
got = {'B1': [0, 0], 'B2': [0, 0], 'B5': [0, 0]}
for lat, lng, p, d in sa1:
    for k in ('B1', 'B2', 'B5'):
        if in_multi(lng, lat, bands[k]): got[k][0] += p; got[k][1] += d; break
cum = {'1km': got['B1'], '2km': [got['B1'][i] + got['B2'][i] for i in (0, 1)], '5km': [got['B1'][i] + got['B2'][i] + got['B5'][i] for i in (0, 1)]}
for k, (p, d) in cum.items():
    want = S['within_any_vent'][k]
    assert (p, d) == (want['people'], want['dwellings']), (k, p, d, want)
    print(f'within {k} of a vent: {p:,} people, {d:,} dwellings')
assert S['share_of_region']['2km'] == 36.0 and S['share_of_region']['5km'] == 61.0
# each vent: its counts use a 64-sided circle, so a straight-line count can differ by an SA1 or two on the edge
def dist(a, b, c, d):
    k = math.pi / 180; return 6371000 * math.hypot((d - b) * k * math.cos((a + c) / 2 * k), (c - a) * k)
V = list(csv.DictReader(open('data/volcanoes.csv', encoding='utf-8')))
assert len(V) == 53
worst = 0
for v in V:
    la, lo = float(v['lat']), float(v['lng'])
    for r in (1, 2, 5):
        n = sum(p for a, b, p, d in sa1 if dist(la, lo, a, b) <= r * 1000)
        worst = max(worst, abs(n - int(v[f'people_{r}km'])) / max(1, n))
assert worst < 0.05, worst
print(f'each vent within {100 * worst:.1f}% of a straight-line count')
rg = next(v for v in V if v['name'] == 'Rangitoto'); assert rg['summit_m'] == '259' and rg['age_ka'] == '0.62'
print('all numbers check')
