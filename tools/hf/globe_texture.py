"""Flat equirectangular world texture for the root globe, from world-atlas TopoJSON (Natural Earth, public domain).

Usage: python3 tools/hf/globe_texture.py <composition-dir> [iso_numeric ...]
Default highlight = script.json country.num; colours = series theme "globe". Writes <comp>/assets/globe-texture.png.
"""
import json, pathlib, runpy, sys
from PIL import Image, ImageDraw

REPO = pathlib.Path(__file__).resolve().parents[2]
ROOT = pathlib.Path(sys.argv[1]).resolve()
cfg = json.loads((ROOT / "script.json").read_text())
PIL = REPO / "channels" / cfg["pillar"] if cfg.get("pillar") else ROOT.parents[2]
TH = runpy.run_path(str(PIL / "assets" / cfg["series"] / "theme.py"))["THEME"].get("globe", {})
W, H = 8192, 4096
OCEAN, LAND, HILITE, HILITE_EDGE = TH.get("ocean", "#9ED8E6"), TH.get("land", "#D9CBB3"), TH.get("focus", "#2A9D8F"), TH.get("edge", "#14213D")
BORDER, GRID = LAND, TH.get("grid", "#93cfdd")

topo = json.loads((REPO / "library/hf-base/assets/data/countries-50m.json").read_text())
sx, sy = topo["transform"]["scale"]
tx, ty = topo["transform"]["translate"]

# decode delta-encoded, quantized arcs into lon/lat
arcs = []
for arc in topo["arcs"]:
    x = y = 0
    pts = []
    for dx, dy in arc:
        x += dx; y += dy
        pts.append((x * sx + tx, y * sy + ty))
    arcs.append(pts)


def ring(idx_list):
    out = []
    for i in idx_list:
        pts = arcs[i] if i >= 0 else arcs[~i][::-1]
        out.extend(pts if not out else pts[1:])
    return out


def to_px(pts):
    """Unwrap longitudes across the antimeridian so rings stay continuous; callers draw at x offsets -W/0/+W."""
    out, prev = [], None
    for lon, lat in pts:
        if prev is not None:
            while lon - prev > 180: lon -= 360
            while lon - prev < -180: lon += 360
        prev = lon
        out.append(((lon + 180) / 360 * W, (90 - lat) / 180 * H))
    # a ring that circles a pole (Antarctica) spans the full width: close it along that pole's edge
    if out and abs(out[-1][0] - out[0][0]) > W * 0.9:
        edge = H if sum(y for _, y in out) / len(out) > H / 2 else 0
        out += [(out[-1][0], edge), (out[0][0], edge)]
    return out


def shifted(px):
    return [[(x + off, y) for x, y in px] for off in (-W, 0, W)]


def polygons(geom):
    if geom["type"] == "Polygon":
        return [geom["arcs"]]
    if geom["type"] == "MultiPolygon":
        return geom["arcs"]
    return []


highlight = set(sys.argv[2:] or [str(cfg.get("country", {}).get("num", "392")).zfill(3)])
img = Image.new("RGB", (W, H), OCEAN)
d = ImageDraw.Draw(img)
# faint graticule every 15 degrees
for lon in range(-180, 181, 15):
    x = (lon + 180) / 360 * W
    d.line([(x, 0), (x, H)], fill=GRID, width=3)
for lat in range(-75, 76, 15):
    y = (90 - lat) / 180 * H
    d.line([(0, y), (W, y)], fill=GRID, width=3)

geoms = topo["objects"]["countries"]["geometries"]
for pass_hi in (False, True):
    for g in geoms:
        hi = str(g.get("id")) in highlight
        if hi != pass_hi:
            continue
        for poly in polygons(g):
            outer = to_px(ring(poly[0]))
            if len(outer) > 2:
                for o in shifted(outer):
                    d.polygon(o, fill=HILITE if hi else LAND)
            for hole in poly[1:]:
                h = to_px(ring(hole))
                if len(h) > 2:
                    for o in shifted(h):
                        d.polygon(o, fill=OCEAN)
# borders on top
for g in geoms:
    hi = str(g.get("id")) in highlight
    for poly in polygons(g):
        for r in poly:
            pts = to_px(ring(r))
            if len(pts) > 1:
                for o in shifted(pts):
                    d.line(o + [o[0]], fill=HILITE_EDGE if hi else BORDER, width=5 if hi else 3)

img.save(ROOT / "assets/globe-texture.png", optimize=True)
print("wrote", ROOT / "assets/globe-texture.png", "highlight", highlight)
