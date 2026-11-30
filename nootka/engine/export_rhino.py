"""Export zones, plots and labels from the Rhino model to engine/inputs/nootka_geom.json.
Run from SE Prototype/nootka:  python3 engine/export_rhino.py"""
import rhino3dm as r, json, sys
src = sys.argv[1] if len(sys.argv) > 1 else "Nootka Testing Model.3dm"
m = r.File3dm.Read(src); L = {l.Index: l.FullPath for l in m.Layers}
def pts(g):
    t = type(g).__name__
    if t == 'PolylineCurve': return [[g.Point(i).X, g.Point(i).Y] for i in range(g.PointCount)]
    if t == 'PolyCurve':
        out = []
        for i in range(g.SegmentCount):
            p = pts(g.SegmentCurve(i)); out += p if not out else p[1:]
        return out
    if t == 'LineCurve': return [[g.PointAtStart.X, g.PointAtStart.Y], [g.PointAtEnd.X, g.PointAtEnd.Y]]
    if t == 'ArcCurve' and g.IsClosed:
        import math; c = g.Arc.Center; R = g.Arc.Radius
        return [[c.X + R * math.cos(2 * math.pi * i / 180), c.Y + R * math.sin(2 * math.pi * i / 180)] for i in range(181)]
    d = g.Domain; n = 400
    return [[g.PointAt(d.T0 + (d.T1 - d.T0) * i / n).X, g.PointAt(d.T0 + (d.T1 - d.T0) * i / n).Y] for i in range(n + 1)]
ZONES = ('Green Space', 'PATH', 'impervious', 'shrub patches', 'Site Boundary', 'PARCELS')
out = {'curves': [], 'trees': [], 'labels': []}; count = {}
for o in m.Objects:
    l = L.get(o.Attributes.LayerIndex); g = o.Geometry; t = type(g).__name__
    if l in ZONES and t.endswith('Curve'):
        out['curves'].append([l, bool(g.IsClosed), pts(g)]); count[(l, bool(g.IsClosed))] = count.get((l, bool(g.IsClosed)), 0) + 1
    if l == 'proposed trees' and t == 'ArcCurve': out['trees'].append([g.Arc.Center.X, g.Arc.Center.Y])
    if l == 'Proposed Species Names': out['labels'].append([g.PlainText, g.Plane.Origin.X, g.Plane.Origin.Y])
json.dump(out, open('_work/nootka_geom.json', 'w'))
print({f"{k[0]} {'closed' if k[1] else 'OPEN'}": v for k, v in sorted(count.items())}, 'trees', len(out['trees']), 'labels', len(out['labels']))
print('layers:', sorted(set(L.values())))
