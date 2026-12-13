#!/usr/bin/env python3
"""LPPM, 13 Dec 2026 (the owner: "Make UK better resolved and the earth less blurry overall").

Re-bakes public/data/globe.json's coast and land from Natural Earth (public domain) at a finer grain:
  coast: inside Europe's box (the camera's view: the UK and Ireland, the Baltic, Scandinavia)
         1:10m coastlines, Douglas-Peucker simplified to EU_TOL degrees; elsewhere the old file's
         1:50m lines as they were (1:10m everywhere would triple the grains);
  land:  points on a jittered equal-area grid, each kept only if it falls on 1:50m land (no spill
         off the coasts: globe.js then adds no jitter of its own);
both in hundredths of a degree (`scale: 100`). The institutes (`inst`, `count`) are kept from the
old file. Usage:
  git show 956435c:talks/2026_12_21_LPPM/public/data/globe.json > /tmp/globe-50m.json
  python3 bake/globe_hires.py NE_DIR /tmp/globe-50m.json public/data/globe.json
NE_DIR holds ne_10m_coastline.geojson and ne_50m_land.geojson from
https://github.com/nvkelso/natural-earth-vector/tree/master/geojson
"""
import json, math, random, sys
import numpy as np
from matplotlib.path import Path

ne, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
EU = (-26.0, 34.0, 50.0, 72.0)    # lon0, lat0, lon1, lat1
EU_TOL = 0.012                     # degrees
LAND_STEP = 0.7                    # degrees of latitude between grid rows
random.seed(7)

def dp(pts, tol):
    """Douglas-Peucker on [lon, lat] (lon scaled by cos lat at the segment)."""
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        (x0, y0), (x1, y1) = pts[a], pts[b]
        c = math.cos(math.radians((y0 + y1) / 2))
        dx, dy = (x1 - x0) * c, y1 - y0
        L = math.hypot(dx, dy)
        best, bi = -1, -1
        for i in range(a + 1, b):
            px, py = (pts[i][0] - x0) * c, pts[i][1] - y0
            d = abs(dx * py - dy * px) / L if L > 0 else math.hypot(px, py)
            if d > best:
                best, bi = d, i
        if best > tol:
            keep[bi] = True
            stack += [(a, bi), (bi, b)]
    return [p for p, k in zip(pts, keep) if k]

def in_eu(p):
    return EU[0] <= p[0] <= EU[2] and EU[1] <= p[1] <= EU[3]

coast = []
for f in json.load(open(f'{ne}/ne_10m_coastline.geojson'))['features']:
    g = f['geometry']
    lines = [g['coordinates']] if g['type'] == 'LineString' else g['coordinates']
    for l in lines:
        # split each line into runs inside / outside Europe's box, simplified at their own tolerance
        run, inside = [], None
        def flush():
            if len(run) >= 2 and inside:
                s = dp(run, EU_TOL)
                q = []
                for x, y in s:
                    v = [round(x * 100), round(y * 100)]
                    if not q or q[-2:] != v:
                        q += v
                if len(q) >= 4:
                    coast.append(q)
        for p in l:
            e = in_eu(p)
            if inside is None or e == inside:
                run.append(p); inside = e
            else:
                run.append(p); flush(); run[:] = [p]; inside = e
        flush()

# elsewhere: the old 1:50m lines (tenths of a degree), the runs outside the box, in hundredths
old = json.load(open(src))
os_ = old.get('scale', 10)
for l in old['coast']:
    pts = [(l[i] / os_, l[i + 1] / os_) for i in range(0, len(l), 2)]
    run = []
    for k, p in enumerate(pts):
        if not in_eu(p):
            run.append(p)
            continue
        if run:
            run.append(p)   # end at the box's first point: no gap at the seam
            if len(run) >= 2: coast.append([round(v * 100) for q in run for v in q])
        run = [p] if k + 1 < len(pts) and not in_eu(pts[k + 1]) else []
    if len(run) >= 2:
        coast.append([round(v * 100) for q in run for v in q])

# land: equal-area jittered grid, kept on 1:50m land
paths = []
for f in json.load(open(f'{ne}/ne_50m_land.geojson'))['features']:
    g = f['geometry']
    polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    for poly in polys:
        ring = np.array(poly[0])
        paths.append((Path(ring), ring[:, 0].min(), ring[:, 0].max(), ring[:, 1].min(), ring[:, 1].max()))
cand = []
lat = -85.0
while lat < 84.0:
    c = max(0.05, math.cos(math.radians(lat)))
    step = LAND_STEP / c
    lon = -180.0 + random.random() * step
    while lon < 180.0:
        cand.append((lon + (random.random() - 0.5) * step, lat + (random.random() - 0.5) * LAND_STEP))
        lon += step
    lat += LAND_STEP
cand = np.array(cand)
on = np.zeros(len(cand), bool)
for p, x0, x1, y0, y1 in paths:
    m = (~on) & (cand[:, 0] >= x0) & (cand[:, 0] <= x1) & (cand[:, 1] >= y0) & (cand[:, 1] <= y1)
    if m.any():
        idx = np.where(m)[0]
        on[idx[p.contains_points(cand[idx])]] = True
land = [int(round(v * 100)) for pt in cand[on] for v in pt]

about = ('coast: Natural Earth 1:10m coastlines simplified to %.3f deg inside lon %g..%g, lat %g..%g, 1:50m elsewhere; '
         'land: a jittered equal-area grid (%.2f deg) kept on Natural Earth 1:50m land (both public domain); hundredths of a degree '
         '(scale 100), [lon, lat]; bake/globe_hires.py, LPPM 13 Dec 2026. ' % (EU_TOL, EU[0], EU[2], EU[1], EU[3], LAND_STEP)) \
    + old['about'][old['about'].index('inst:'):]
new = {'about': about, 'scale': 100, 'coast': coast, 'land': land, 'inst': old['inst'], 'count': old['count']}
json.dump(new, open(out, 'w'), separators=(',', ':'))
def length(lines, s):
    t = 0
    for q in lines:
        for i in range(2, len(q), 2):
            c = math.cos(math.radians(q[i + 1] / s))
            t += math.hypot((q[i] - q[i - 2]) / s * c, (q[i + 1] - q[i - 1]) / s)
    return t
print('coast lines', len(coast), 'length deg', round(length(coast, 100)), 'old', round(length(old['coast'], old.get('scale', 10))),
      'land points', len(land) // 2, 'old', len(old['land']) // 2)
