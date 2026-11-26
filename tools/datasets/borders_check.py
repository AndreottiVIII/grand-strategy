"""Borders check (backlog 2026-11-19): Wikidata P47 lists false neighbours (Cameroon - DR Congo).
This compares data/datasets/wikidata/borders.json with land adjacency computed from the map geometry.

Source: docs/world.geojson (Natural Earth 110m, Kosovo as XKX). Geometry ids are mapped to the ISO3 of
states.json the way docs/app.js does (PSX -> PSE); features that are not states of the atlas (Greenland,
Western Sahara, N. Cyprus, Somaliland, Antarctica...) are ignored, as borders.json only holds states.
Method (shapely): two countries are neighbours when the minimum distance between their polygons is at most
TOL degrees (0.01, about 1 km), so shared segments, shared vertices and 110m rounding gaps all count.
For every suspect the report also gives the real gap in degrees: a gap of a few tenths is a border too small
for 110m (Botswana-Zambia at Kazungula, a point of a few metres), a gap of many degrees is false on the map.
Limits: 110m misses tiny borders; states absent from 110m (microstates, islands) cannot be tested and are listed
apart; Wikidata also records maritime "borders", which show as suspects with a gap of several degrees.

Usage: python tools/datasets/borders_check.py   (repo root, no network)
Writes data/datasets/wikidata/borders_check.txt (deterministic order).
"""
import json
import sys
from pathlib import Path

from shapely.geometry import shape
from shapely.strtree import STRtree

ROOT = Path(__file__).resolve().parent.parent.parent
WD = ROOT / "data" / "datasets" / "wikidata"
TOL = 0.01
GEO_ALIAS = {"PSX": "PSE"}  # as docs/app.js GEO_ALIAS, restricted to ids that are states in states.json
sys.stdout.reconfigure(encoding="utf-8")

states = json.load((WD / "states.json").open(encoding="utf-8"))
wd = json.load((WD / "borders.json").open(encoding="utf-8"))["borders"]
geo = json.load((ROOT / "docs" / "world.geojson").open(encoding="utf-8"))
name = lambda k: states.get(k, {}).get("name", k)

geoms = {}
for f in geo["features"]:
    i = GEO_ALIAS.get(f["id"], f["id"])
    if i in states:
        geoms[i] = shape(f["geometry"])
ids = sorted(geoms)
tree = STRtree([geoms[i] for i in ids])

geo_pairs = set()
for a in ids:
    for j in tree.query(geoms[a].buffer(TOL)):
        b = ids[j]
        if a < b and geoms[a].distance(geoms[b]) <= TOL:
            geo_pairs.add((a, b))
wd_pairs = {tuple(sorted((a, b))) for a, v in wd.items() for b in v}

untestable = sorted(p for p in wd_pairs if p[0] not in geoms or p[1] not in geoms)
suspects = sorted(p for p in wd_pairs - geo_pairs if p[0] in geoms and p[1] in geoms)
missing = sorted(geo_pairs - wd_pairs)
gap = lambda p: geoms[p[0]].distance(geoms[p[1]])

L = ["BORDERS CHECK: Wikidata P47 (borders.json) against land adjacency of Natural Earth 110m (docs/world.geojson)",
     f"Tolerance {TOL} deg. Wikidata pairs {len(wd_pairs)}; geometry pairs {len(geo_pairs)}; agreeing {len(wd_pairs & geo_pairs)}.", "",
     f"== SUSPECTS: in Wikidata, not in the geometry ({len(suspects)}); gap = distance between the polygons in degrees ==",
     "Note: 110m misses tiny borders (Botswana-Zambia at Kazungula, Russia-North Korea) and Wikidata records some maritime 'borders'.",
     "A small gap (< 1 deg) is usually a real border too small for 110m or a strait; a large gap is false on a map.", ""]
for p in sorted(suspects, key=lambda p: (gap(p), p)):
    L.append(f"{p[0]}-{p[1]}  {name(p[0])} / {name(p[1])}  gap {gap(p):.2f} deg")
L += ["", f"== MISSING: in the geometry, not in Wikidata ({len(missing)}) ==",
      "Note: 110m simplification can close small gaps (Cameroon-Niger and Egypt-Jordan have no land border in reality).", ""]
for p in missing:
    L.append(f"{p[0]}-{p[1]}  {name(p[0])} / {name(p[1])}")
L += ["", f"== NOT TESTABLE: Wikidata pairs with a state absent from the 110m geometry ({len(untestable)}) ==", ""]
for p in untestable:
    L.append(f"{p[0]}-{p[1]}  {name(p[0])} / {name(p[1])}")
text = "\n".join(L) + "\n"
(WD / "borders_check.txt").write_text(text, encoding="utf-8")
print(f"suspects {len(suspects)}, missing {len(missing)}, not testable {len(untestable)}; report in {WD / 'borders_check.txt'}")
