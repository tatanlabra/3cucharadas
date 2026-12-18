#!/usr/bin/env python3
"""Generate compact, same-origin Chile vector basemap GeoJSONs for Post V standalone viewer.

Sources:
  - DPA 2023 official shapefiles (SIRGAS-Chile 2002 EPSG:5360 -> WGS84 EPSG:4326 via ogr2ogr)
  - assets/data/tesis-post5/viewer_data.json (154 prioritized public schools)
  - Optional local Chile Cuida 140 attribute table (via ogr2ogr CSV export, zero geometry bloat)

Outputs:
  - assets/data/tesis-post5/chile_comunas_basemap.geojson  (345 communes, <320 KB)
  - assets/data/tesis-post5/chile_regiones_basemap.geojson (16 regions + continental bbox, <90 KB)
"""

from __future__ import annotations

import csv
import json
import math
import os
import subprocess
import tempfile
from collections import defaultdict
from pathlib import Path

SITE_ROOT = Path(__file__).resolve().parents[1]
DPA_ZIP = Path(os.environ.get("DPA_2023_ZIP") or (SITE_ROOT.parents[1] / "activos/catastros_sii/data/DPA_2023.zip"))
CC140_GEOJSON = Path(
    os.environ.get("CHILE_CUIDA_140_GEOJSON")
    or (SITE_ROOT.parents[2] / "investigacion/tesis_2_derivado/parquet_v4_2026/care_supply_wfs_2024/chile_cuida_140.geojson")
)
VIEWER_DATA = SITE_ROOT / "assets/data/tesis-post5/viewer_data.json"
OUT_COMUNAS = SITE_ROOT / "assets/data/tesis-post5/chile_comunas_basemap.geojson"
OUT_REGIONES = SITE_ROOT / "assets/data/tesis-post5/chile_regiones_basemap.geojson"

REGION_SHORT: dict[int, str] = {
    15: "Arica y Parinacota",
    1: "Tarapacá",
    2: "Antofagasta",
    3: "Atacama",
    4: "Coquimbo",
    5: "Valparaíso",
    13: "Metropolitana",
    6: "O'Higgins",
    7: "Maule",
    16: "Ñuble",
    8: "Biobío",
    9: "La Araucanía",
    14: "Los Ríos",
    10: "Los Lagos",
    11: "Aysén",
    12: "Magallanes",
}


def run_ogr_geojson(vsizip_path: str, out_path: Path) -> dict:
    cmd = [
        "/usr/bin/ogr2ogr",
        "-f",
        "GeoJSON",
        "-t_srs",
        "EPSG:4326",
        "-lco",
        "COORDINATE_PRECISION=3",
        str(out_path),
        vsizip_path,
    ]
    subprocess.run(cmd, check=True, capture_output=True, text=True)
    return json.loads(out_path.read_text(encoding="utf-8"))


def extract_cc140_codes() -> set[int]:
    import re

    codes: set[int] = set()
    if CC140_GEOJSON.is_file():
        raw = CC140_GEOJSON.read_text(encoding="utf-8", errors="ignore")
        for m in re.finditer(r'"properties"\s*:\s*(\{[^}]+\})', raw):
            try:
                props = json.loads(m.group(1))
            except Exception:
                continue
            for key in ("CUT_COM", "cut_com", "COD_COMUNA", "cod_comuna", "COMUNA_COD", "ID_COMUNA", "cut_comuna", "cod_com"):
                val = props.get(key)
                if val is not None and str(val).strip().isdigit():
                    codes.add(int(str(val).strip()))
                    break
    return codes


def round_coords(obj, decimals: int = 3):
    if isinstance(obj, list):
        if obj and isinstance(obj[0], (int, float)):
            return [round(float(x), decimals) for x in obj[:2]]
        return [round_coords(x, decimals) for x in obj]
    return obj


def ring_area_abs(ring: list[list[float]]) -> float:
    if len(ring) < 4:
        return 0.0
    a = 0.0
    for i in range(len(ring) - 1):
        a += ring[i][0] * ring[i + 1][1] - ring[i + 1][0] * ring[i][1]
    return abs(a) * 0.5


def perp_dist(pt: list[float], a: list[float], b: list[float]) -> float:
    dx, dy = b[0] - a[0], b[1] - a[1]
    if dx == 0.0 and dy == 0.0:
        return math.hypot(pt[0] - a[0], pt[1] - a[1])
    t = max(0.0, min(1.0, ((pt[0] - a[0]) * dx + (pt[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(pt[0] - (a[0] + t * dx), pt[1] - (a[1] + t * dy))


def dp_simplify(pts: list[list[float]], eps: float) -> list[list[float]]:
    if len(pts) <= 3:
        return pts
    stack = [(0, len(pts) - 1)]
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    while stack:
        s, e = stack.pop()
        max_d, idx = 0.0, s
        for i in range(s + 1, e):
            d = perp_dist(pts[i], pts[s], pts[e])
            if d > max_d:
                max_d, idx = d, i
        if max_d > eps:
            keep[idx] = True
            stack.append((s, idx))
            stack.append((idx, e))
    return [pts[i] for i in range(len(pts)) if keep[i]]


def simplify_ring(ring: list[list[float]], tol: float) -> list[list[float]]:
    """Iterative Douglas-Peucker simplification + duplicate elimination, closing ring cleanly."""
    if len(ring) <= 5:
        return [[round(p[0], 3), round(p[1], 3)] for p in ring]
    out = dp_simplify(ring[:-1], tol)
    if len(out) < 3:
        out = ring[:-1][:3]
    out.append(out[0])
    return [[round(p[0], 3), round(p[1], 3)] for p in out]


def prune_tiny_parts(geom: dict, min_area: float = 0.00025, tol: float = 0.01) -> dict | None:
    """Drop tiny sub-pixel fjord islets first, then fast-thin remaining rings."""
    gtype = geom.get("type")
    coords = geom.get("coordinates", [])
    if gtype == "Polygon":
        if not coords or len(coords[0]) < 4:
            return None
        outer = simplify_ring(coords[0], tol)
        return {"type": "Polygon", "coordinates": [outer]}
    if gtype == "MultiPolygon":
        scored = []
        for poly in coords:
            if not poly or len(poly[0]) < 4:
                continue
            area = ring_area_abs(poly[0])
            scored.append((area, poly[0]))
        if not scored:
            return None
        scored.sort(key=lambda x: x[0], reverse=True)
        kept = [ring for area, ring in scored if area >= min_area]
        if not kept:
            kept = [scored[0][1]]
        simplified = [[simplify_ring(ring, tol)] for ring in kept]
        if len(simplified) == 1:
            return {"type": "Polygon", "coordinates": simplified[0]}
        return {"type": "MultiPolygon", "coordinates": simplified}
    return None


def continental_bbox(geom: dict) -> list[float] | None:
    lons: list[float] = []
    lats: list[float] = []

    def walk(c):
        if isinstance(c, list) and c:
            if isinstance(c[0], (int, float)):
                lon, lat = float(c[0]), float(c[1])
                if lon > -77.5 and lat > -56.6:
                    lons.append(lon)
                    lats.append(lat)
            else:
                for item in c:
                    walk(item)

    walk(geom.get("coordinates", []))
    if not lons:
        return None
    return [round(min(lons), 3), round(min(lats), 3), round(max(lons), 3), round(max(lats), 3)]


def main() -> None:
    if not DPA_ZIP.is_file():
        raise SystemExit(f"Missing DPA_2023.zip: {DPA_ZIP}")
    viewer = json.loads(VIEWER_DATA.read_text(encoding="utf-8"))
    schools = viewer["schools"]

    com_shortlist = defaultdict(int)
    com_desert = defaultdict(int)
    com_seats = defaultdict(float)
    reg_shortlist = defaultdict(int)
    cc140_from_viewer: set[int] = set()

    for s in schools:
        cut = int(s["cut_com"])
        reg_id = int(s["reg_id"])
        com_shortlist[cut] += 1
        reg_shortlist[reg_id] += 1
        com_seats[cut] += float(s.get("seats") or 0)
        if "desierto" in str(s.get("gap_tier", "")).lower():
            com_desert[cut] += 1
        if s.get("cc140"):
            cc140_from_viewer.add(cut)

    cc140_codes = extract_cc140_codes() | cc140_from_viewer
    print(f"Chile Cuida 140 communes matched: {len(cc140_codes)}")

    with tempfile.TemporaryDirectory(prefix="post5-dpa-") as td:
        tmp = Path(td)
        com_raw = run_ogr_geojson(f"/vsizip/{DPA_ZIP}/COMUNAS/COMUNAS_v1.shp", tmp / "comunas.geojson")
        reg_raw = run_ogr_geojson(f"/vsizip/{DPA_ZIP}/REGIONES/REGIONES_v1.shp", tmp / "regiones.geojson")

    com_features = []
    for feat in com_raw.get("features", []):
        props = feat.get("properties") or {}
        cut_com = int(str(props.get("CUT_COM", "0")).strip() or 0)
        cut_reg = int(str(props.get("CUT_REG", "0")).strip() or 0)
        nom_com = str(props.get("COMUNA", "")).strip()
        geom = prune_tiny_parts(feat.get("geometry") or {}, min_area=0.0005, tol=0.012)
        if not geom or cut_com == 0:
            continue
        com_features.append(
            {
                "type": "Feature",
                "properties": {
                    "c": cut_com,
                    "n": nom_com,
                    "r": cut_reg,
                    "rn": REGION_SHORT.get(cut_reg, str(props.get("REGION", ""))),
                    "s": com_shortlist.get(cut_com, 0),
                    "d": com_desert.get(cut_com, 0),
                    "st": int(round(com_seats.get(cut_com, 0))),
                    "cc": 1 if cut_com in cc140_codes else 0,
                },
                "geometry": geom,
            }
        )

    reg_features = []
    for feat in reg_raw.get("features", []):
        props = feat.get("properties") or {}
        cut_reg = int(str(props.get("CUT_REG", "0")).strip() or 0)
        geom = prune_tiny_parts(feat.get("geometry") or {}, min_area=0.0012, tol=0.016)
        if not geom or cut_reg == 0:
            continue
        bb = continental_bbox(geom)
        reg_features.append(
            {
                "type": "Feature",
                "properties": {
                    "r": cut_reg,
                    "rn": REGION_SHORT.get(cut_reg, str(props.get("REGION", ""))),
                    "s": reg_shortlist.get(cut_reg, 0),
                    "bb": bb,
                },
                "geometry": geom,
            }
        )

    OUT_COMUNAS.write_text(
        json.dumps({"type": "FeatureCollection", "features": com_features}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    OUT_REGIONES.write_text(
        json.dumps({"type": "FeatureCollection", "features": reg_features}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    c_kb = OUT_COMUNAS.stat().st_size / 1024
    r_kb = OUT_REGIONES.stat().st_size / 1024
    print(f"Wrote {OUT_COMUNAS.name}: {len(com_features)} features, {c_kb:.1f} KB")
    print(f"Wrote {OUT_REGIONES.name}: {len(reg_features)} features, {r_kb:.1f} KB")


if __name__ == "__main__":
    main()
