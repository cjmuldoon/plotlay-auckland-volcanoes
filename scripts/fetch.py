# Downloads what the numbers are made from, into raw/cache/ (kept, so a second run asks nothing of anyone):
#   - Stats NZ 2023 Census by statistical area 1 round the Auckland Volcanic Field: each SA1's centre, its usually
#     resident people (VAR_1_3) and dwellings (VAR_3_59), from Stats NZ's open ArcGIS services (CC BY 4.0)
#   - the vents: OpenStreetMap's natural=volcano points in the same box, through the Overpass API (ODbL)
# and writes raw/statsnz-sa1-2023-auckland-field.csv.
#   python scripts/fetch.py
import csv, json, os, time, urllib.parse, urllib.request
D = 'raw/cache/'; os.makedirs(D, exist_ok=True)
UA = {'User-Agent': 'plotlay-auckland-volcanoes (github.com/cjmuldoon/plotlay-auckland-volcanoes)'}
S = 'https://services2.arcgis.com/vKb0s8tBIA3bdocZ/arcgis/rest/services/'
BOX = '174.55,-37.20,175.05,-36.65'
def arc(svc, extra, out):
    if os.path.exists(D + out): return json.load(open(D + out))
    rows, off = [], 0
    while True:
        q = {'where': '1=1', 'f': 'json', 'resultOffset': off, 'resultRecordCount': 2000, 'geometry': BOX, 'geometryType': 'esriGeometryEnvelope', 'inSR': 4326, 'spatialRel': 'esriSpatialRelIntersects', **extra}
        d = json.load(urllib.request.urlopen(urllib.request.Request(S + svc + '/FeatureServer/0/query?' + urllib.parse.urlencode(q), headers=UA), timeout=120))
        rows += d['features']; off += len(d['features'])
        if not d.get('exceededTransferLimit') or not d['features']: break
        time.sleep(0.5)
    json.dump(rows, open(D + out, 'w')); return rows
geo = arc('Statistical_Area_1_2023', {'outFields': 'SA12023_V1_00', 'returnGeometry': 'false', 'returnCentroid': 'true', 'outSR': 4326}, 'sa1-centroids.json')
ind = arc('2023_Census_totals_by_topic_for_individuals_by_SA1', {'outFields': 'SA12023_V1_00,VAR_1_3', 'returnGeometry': 'false'}, 'sa1-pop.json')
dw = arc('2023_Census_totals_by_topic_for_dwellings_by_SA1', {'outFields': 'SA12023_V1_00,VAR_3_59', 'returnGeometry': 'false'}, 'sa1-dwell.json')
if not os.path.exists(D + 'osm-volcano.json'):
    q = '[out:json][timeout:60];node["natural"="volcano"](-37.20,174.55,-36.65,175.05);out;'
    r = urllib.request.urlopen(urllib.request.Request('https://overpass-api.de/api/interpreter', data=urllib.parse.urlencode({'data': q}).encode(), headers=UA), timeout=120)
    open(D + 'osm-volcano.json', 'wb').write(r.read())
G = {r['attributes']['SA12023_V1_00']: r.get('centroid') for r in geo}
P = {r['attributes']['SA12023_V1_00']: r['attributes']['VAR_1_3'] for r in ind}
W = {r['attributes']['SA12023_V1_00']: r['attributes']['VAR_3_59'] for r in dw}
with open('raw/statsnz-sa1-2023-auckland-field.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['sa1', 'lat', 'lng', 'people', 'dwellings'])
    for c in sorted(G):
        if G[c] and c in P: w.writerow([c, round(G[c]['y'], 6), round(G[c]['x'], 6), max(0, P[c] or 0), max(0, W.get(c) or 0)])
print(len(G), 'SA1s;', len(json.load(open(D + 'osm-volcano.json'))['elements']), 'OpenStreetMap volcano points')
