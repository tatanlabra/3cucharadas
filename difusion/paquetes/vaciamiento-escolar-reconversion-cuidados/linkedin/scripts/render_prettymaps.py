#!/usr/bin/env python3
"""Render adapted prettymaps editorial cartography (Light Editorial + Dark Cyberpunk)
from local OpenStreetMap (chile.gpkg) and Post V official coordinates.

Zero orphan pins & 100% ELI5 labels (no internal codes/acronyms):
  - Valparaíso (El Plan y Cerros): ALL 6 visible schools explicitly labeled with exact arrows;
    receiving-school dashed connectors drawn ONLY for schools where new use is evaluated
    (not for shared-use schools that remain open).
  - Santiago Centro medallion: ALL 3 visible schools explicitly labeled with exact arrows.

Outputs 4 publication-grade PNG plates:
  1. prettymaps_valparaiso_plan_cerros.png      (Light Editorial)
  2. prettymaps_santiago_compartir.png          (Light Editorial)
  3. prettymaps_valparaiso_cyberpunk.png        (Dark Cyberpunk)
  4. prettymaps_santiago_cyberpunk.png          (Dark Cyberpunk)
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/post5-prettymaps-mpl")
os.environ.setdefault("PROJ_DATA", "/usr/share/proj")

import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.lines import Line2D
from matplotlib.patches import Circle
import pyproj
from shapely.geometry import Point, box
from shapely.ops import transform

REPO = Path("/home/ende/Descargas/programaciones/activos/3cucharadas")
OSM_GPKG = Path("/home/ende/Descargas/programaciones/activos/catastros_sii/chile.gpkg")
UV_PARQUET = Path(
    "/home/ende/Descargas/programaciones/incubadora/fronteras_chile/"
    "data/normalized/spatial_no_dpa/uv_master.parquet"
)
VIEWER_JSON = REPO / "assets/data/tesis-post5/viewer_data.json"
OUT_DIR = REPO / "difusion/paquetes/vaciamiento-escolar-reconversion-cuidados/linkedin/assets"

for fname in (
    "/usr/share/fonts/TTF/FiraSans-Regular.ttf",
    "/usr/share/fonts/TTF/FiraSans-Medium.ttf",
    "/usr/share/fonts/TTF/FiraSans-SemiBold.ttf",
    "/usr/share/fonts/TTF/FiraSans-Bold.ttf",
):
    if Path(fname).exists():
        fm.fontManager.addfont(fname)

plt.rcParams["font.family"] = "Fira Sans"
plt.rcParams["axes.unicode_minus"] = False

THEMES = {
    "light": {
        "paper": "#FAF7F0",
        "land": "#F2ECE0",
        "water": "#C8DCE3",
        "water_edge": "#86A8B5",
        "water_text": "#446978",
        "park": "#CBD9C1",
        "park_edge": "#97AE8B",
        "park_text": "#486140",
        "buildings": ["#E5B99B", "#D89C68", "#C86E53", "#E8D7BC", "#A7BAC4", "#DFC5A4"],
        "building_edge": "#4B3F36",
        "road_casing": "#FAF7F0",
        "road_major": "#233240",
        "road_med": "#3D5061",
        "road_minor": "#6A7A89",
        "road_steps": "#8A7160",
        "rail": "#176B7B",
        "ink": "#1C2530",
        "muted": "#526176",
        "spine": "#C9C0AE",
        "box_bg": "#FAF7F0",
        "care_bg": "#EEF6F1",
        "ruta3": "#B83B4A",
        "ruta2": "#176B7B",
        "ruta1": "#B57614",
        "care": "#24714F",
        "ring_edge": "#FAF7F0",
        "med_rim": "#233240",
        "med_rim2": "#C9C0AE",
    },
    "cyberpunk": {
        "paper": "#070912",
        "land": "#0B101D",
        "water": "#071326",
        "water_edge": "#00D4FF",
        "water_text": "#35B8D8",
        "park": "#0D2426",
        "park_edge": "#1F6863",
        "park_text": "#42C4A8",
        "buildings": ["#162238", "#1E2B48", "#2B1E44", "#1A3248", "#352147", "#1F263B"],
        "building_edge": "#3C567D",
        "road_casing": "#070912",
        "road_major": "#00E5FF",
        "road_med": "#5498C7",
        "road_minor": "#2C4566",
        "road_steps": "#5C4778",
        "rail": "#FF2E88",
        "ink": "#F0F5FF",
        "muted": "#8DA4C4",
        "spine": "#1D3B58",
        "box_bg": "#0C1322",
        "care_bg": "#0A221B",
        "ruta3": "#FF2E88",   # neon magenta — evaluar nuevo uso
        "ruta2": "#00E5FF",   # electric cyan — compartir sin cerrar
        "ruta1": "#FFB82E",   # cyber amber — traslado cercano
        "care": "#39FF88",    # acid emerald — centro de día
        "ring_edge": "#070912",
        "med_rim": "#00E5FF",
        "med_rim2": "#FF2E88",
    },
}

METRIC_CRS = 32719
TO_METRIC = pyproj.Transformer.from_crs(4326, METRIC_CRS, always_xy=True).transform


def det_color_idx(x: float, y: float, n: int) -> int:
    h = hashlib.md5(f"{round(x,1)}:{round(y,1)}".encode()).digest()
    return h[0] % n


def add_scale_bar(ax, x0, y0, length_m: int, label: str, pal: dict) -> None:
    ax.plot([x0, x0 + length_m], [y0, y0], color=pal["ink"], lw=2.8, solid_capstyle="butt", zorder=40)
    for tx in (x0, x0 + length_m):
        ax.plot([tx, tx], [y0 - length_m * 0.04, y0 + length_m * 0.04], color=pal["ink"], lw=1.6, zorder=40)
    ax.text(
        x0 + length_m * 0.5,
        y0 + length_m * 0.08,
        label,
        ha="center",
        va="bottom",
        fontsize=8.5,
        fontweight="bold",
        color=pal["ink"],
        bbox=dict(facecolor=pal["box_bg"], edgecolor="none", alpha=0.88, pad=1.8),
        zorder=41,
    )


def preload_osm(bbox_wgs84, clip_geom):
    """Read & clip OSM layers once so Light + Cyberpunk reuse the exact same geometry cleanly."""
    layers = {}
    for key, lname in [
        ("landuse", "gis_osm_landuse_a_free"),
        ("water", "gis_osm_water_a_free"),
        ("buildings", "gis_osm_buildings_a_free"),
        ("roads", "gis_osm_roads_free"),
        ("rail", "gis_osm_railways_free"),
    ]:
        df = gpd.read_file(OSM_GPKG, layer=lname, bbox=bbox_wgs84, columns=["fclass"])
        if not df.empty:
            df = df.to_crs(METRIC_CRS).clip(clip_geom)
            df = df[~df.geometry.is_empty].copy()
        layers[key] = df
    return layers


def draw_osm_layers(ax, layers: dict, clip_geom, pal: dict, draw_coast_land=None, is_cyber=False):
    if draw_coast_land is not None:
        ax.set_facecolor(pal["water"])
        land_clip = draw_coast_land.intersection(clip_geom)
        if not land_clip.empty:
            land_clip.plot(
                ax=ax,
                facecolor=pal["land"],
                edgecolor=pal["water_edge"],
                linewidth=1.5 if is_cyber else 1.1,
                zorder=1,
            )
    else:
        ax.set_facecolor(pal["land"])

    landuse = layers["landuse"]
    if not landuse.empty:
        greens = landuse[landuse["fclass"].isin(["park", "grass", "forest", "recreation_ground", "meadow", "cemetery", "orchard"])]
        if not greens.empty:
            greens.plot(ax=ax, facecolor=pal["park"], edgecolor=pal["park_edge"], linewidth=0.45, alpha=0.92, zorder=2)

    waters = layers["water"]
    if not waters.empty:
        waters.plot(ax=ax, facecolor=pal["water"], edgecolor=pal["water_edge"], linewidth=0.6, zorder=3)

    bldg = layers["buildings"]
    if not bldg.empty:
        cents = bldg.geometry.centroid
        colors = [pal["buildings"][det_color_idx(pt.x, pt.y, len(pal["buildings"]))] for pt in cents]
        bldg.plot(
            ax=ax,
            color=colors,
            edgecolor=pal["building_edge"],
            linewidth=0.28 if is_cyber else 0.22,
            alpha=0.96,
            zorder=4,
        )

    roads = layers["roads"]
    if not roads.empty:
        steps = roads[roads["fclass"].isin(["steps", "footway", "pedestrian", "path"])]
        minor = roads[roads["fclass"].isin(["residential", "living_street", "unclassified", "service"])]
        med = roads[roads["fclass"].isin(["secondary", "tertiary", "secondary_link", "tertiary_link"])]
        major = roads[roads["fclass"].isin(["motorway", "trunk", "primary", "motorway_link", "trunk_link", "primary_link"])]

        if not steps.empty:
            steps.plot(ax=ax, color=pal["road_steps"], linewidth=0.42, alpha=0.55, zorder=5)
        if not minor.empty:
            minor.plot(ax=ax, color=pal["road_casing"], linewidth=1.6, alpha=0.72, zorder=6)
            minor.plot(ax=ax, color=pal["road_minor"], linewidth=0.80, alpha=0.88, zorder=7)
        if not med.empty:
            med.plot(ax=ax, color=pal["road_casing"], linewidth=2.8, alpha=0.90, zorder=8)
            med.plot(ax=ax, color=pal["road_med"], linewidth=1.55, alpha=0.92, zorder=9)
        if not major.empty:
            if is_cyber:
                # Subtle neon road glow
                major.plot(ax=ax, color=pal["road_major"], linewidth=5.2, alpha=0.16, zorder=9.5)
            major.plot(ax=ax, color=pal["road_casing"], linewidth=4.2, alpha=0.92, zorder=10)
            major.plot(ax=ax, color=pal["road_major"], linewidth=2.35, alpha=0.98, zorder=11)

    rail = layers["rail"]
    if not rail.empty:
        rail.plot(ax=ax, color=pal["rail"], linewidth=1.15, linestyle=(0, (4, 2.5)), alpha=0.82, zorder=12)


def route_color(ruta: str, pal: dict) -> str:
    if "Ruta 3" in ruta:
        return pal["ruta3"]
    if "Ruta 2" in ruta:
        return pal["ruta2"]
    return pal["ruta1"]


def render_valparaiso(vd: dict, uv_land: gpd.GeoSeries, layers: dict, theme_name: str) -> Path:
    pal = THEMES[theme_name]
    is_cyber = theme_name == "cyberpunk"
    lon_min, lat_min, lon_max, lat_max = -71.6345, -33.0630, -71.5920, -33.0385
    bbox_wgs = (lon_min, lat_min, lon_max, lat_max)
    clip_m = transform(TO_METRIC, box(*bbox_wgs))
    minx, miny, maxx, maxy = clip_m.bounds

    fig = plt.figure(figsize=(8.6, 6.0), dpi=220, facecolor=pal["paper"])
    ax = fig.add_axes([0.012, 0.016, 0.976, 0.968])
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_edgecolor(pal["spine"])
        sp.set_linewidth(1.1)

    draw_osm_layers(ax, layers, clip_m, pal, draw_coast_land=uv_land, is_cyber=is_cyber)

    bay_x, bay_y = TO_METRIC(-71.6145, -33.0404)
    ax.text(
        bay_x, bay_y,
        "BAHÍA DE VALPARAÍSO",
        fontsize=9.4,
        fontweight="semibold",
        color=pal["water_text"],
        ha="center",
        va="center",
        zorder=15,
    )

    valpo_schools = [
        s for s in vd["schools"]
        if str(s["cut_com"]).zfill(5) == "05101"
        and lon_min <= s["lon"] <= lon_max
        and lat_min <= s["lat"] <= lat_max
    ]

    # Draw dashed connector to nearby receiving school ONLY for schools where new use is evaluated
    # (shared-use schools stay open in place -> no misleading cross-city dashed line!)
    for s in valpo_schools:
        if "Ruta 3" not in s["ruta"]:
            continue
        if s.get("rec_lat") and s.get("rec_lon"):
            if lon_min <= s["rec_lon"] <= lon_max and lat_min <= s["rec_lat"] <= lat_max:
                sx, sy = TO_METRIC(s["lon"], s["lat"])
                rx, ry = TO_METRIC(s["rec_lon"], s["rec_lat"])
                col = pal["ruta3"]
                ax.plot([sx, rx], [sy, ry], color=pal["ring_edge"], lw=3.1, alpha=0.88, zorder=19)
                ax.plot([sx, rx], [sy, ry], color=col, lw=1.65, linestyle=(0, (3, 2)), alpha=0.96, zorder=20)
                # Distinct hollow diamond for the receiving neighbor school
                ax.scatter([rx], [ry], s=38, marker="D", facecolor=pal["box_bg"], edgecolor=col, linewidth=1.6, zorder=21)

    # Draw ALL 6 school markers
    for s in valpo_schools:
        sx, sy = TO_METRIC(s["lon"], s["lat"])
        col = route_color(s["ruta"], pal)
        ax.scatter([sx], [sy], s=300 if is_cyber else 240, facecolor=col, edgecolor="none", alpha=0.28 if is_cyber else 0.22, zorder=22)
        ax.scatter([sx], [sy], s=98, facecolor=col, edgecolor=pal["ring_edge"], linewidth=2.0, zorder=24)

    # EVERY SINGLE ONE of the 6 schools explicitly labeled in 100% ELI5 (zero siglas, zero orphan pins!)
    callouts = {
        1533: ("Esc. Alemania · Evaluar nuevo uso", "−77,6 % matrícula · escuela vecina a 0,24 km", (16, 48), "left"),
        1537: ("Esc. Ramón Barros Luco", "Evaluar nuevo uso · vecina a 0,80 km", (-156, 36), "left"),
        1553: ("Esc. España · Compartir edificio", "Sigue abierta · aloja Programa 4 a 7", (-36, 48), "center"),
        1571: ("Esc. San Judas Tadeo", "Evaluar nuevo uso · vecina a 0,91 km", (22, -40), "left"),
        1502: ("Inst. Sup. de Comercio", "Compartir edificio · 709 alumnos", (10, -44), "center"),
        1567: ("Esc. David Ben Gurión", "Evaluar nuevo uso · vecina a 1,52 km", (-18, -36), "center"),
    }
    assert set(int(s["rbd"]) for s in valpo_schools) == set(callouts.keys()), "Every visible school must be labeled!"

    for s in valpo_schools:
        rbd = int(s["rbd"])
        title, sub, offset, ha = callouts[rbd]
        sx, sy = TO_METRIC(s["lon"], s["lat"])
        col = route_color(s["ruta"], pal)
        ax.annotate(
            f"{title}\n{sub}",
            xy=(sx, sy),
            xytext=offset,
            textcoords="offset points",
            ha=ha,
            va="center",
            fontsize=7.3,
            fontweight="semibold",
            color=pal["ink"],
            linespacing=1.22,
            bbox=dict(
                boxstyle="round,pad=0.36",
                facecolor=pal["box_bg"],
                edgecolor=col,
                linewidth=1.2,
                alpha=0.95,
            ),
            arrowprops=dict(
                arrowstyle="-|>",
                color=col,
                lw=1.25,
                mutation_scale=9,
                shrinkA=0,
                shrinkB=6,
            ),
            zorder=35,
        )

    # Clear ELI5 pointer toward the sole daytime senior center in Rodelillo
    ced_x, ced_y = TO_METRIC(-71.5940, -33.0565)
    ax.text(
        ced_x, ced_y,
        "Único centro de día comunal\nRodelillo (a 2,7–6,7 km) →",
        ha="right",
        va="center",
        fontsize=7.5,
        fontweight="bold",
        color=pal["care"],
        bbox=dict(
            boxstyle="round,pad=0.38",
            facecolor=pal["care_bg"],
            edgecolor=pal["care"],
            linewidth=1.15,
            alpha=0.96,
        ),
        zorder=36,
    )

    ax.set_xlim(minx, maxx)
    ax.set_ylim(miny, maxy)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("")
    ax.set_ylabel("")

    leg_handles = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor=pal["ruta3"], markeredgecolor=pal["ring_edge"], markeredgewidth=1.4, markersize=8, label="Evaluar nuevo uso"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=pal["ruta2"], markeredgecolor=pal["ring_edge"], markeredgewidth=1.4, markersize=8, label="Compartir edificio sin cerrar"),
        Line2D([0], [0], marker="D", color=pal["ruta3"], lw=1.4, ls="--", markerfacecolor=pal["box_bg"], markeredgecolor=pal["ruta3"], markersize=5.5, label="Escuela vecina receptora"),
    ]
    leg = ax.legend(
        handles=leg_handles,
        loc="upper left",
        frameon=True,
        facecolor=pal["box_bg"],
        edgecolor=pal["spine"],
        framealpha=0.95,
        fontsize=7.6,
        labelcolor=pal["ink"],
        borderpad=0.55,
        labelspacing=0.45,
        handlelength=2.0,
    )
    leg.set_zorder(42)

    add_scale_bar(ax, minx + (maxx - minx) * 0.035, miny + (maxy - miny) * 0.055, 500, "500 m", pal)

    ax.text(
        maxx - (maxx - minx) * 0.018,
        miny + (maxy - miny) * 0.022,
        "© OpenStreetMap · MINEDUC 2026 · Mapa de Cuidados",
        ha="right",
        va="bottom",
        fontsize=6.8,
        color=pal["muted"],
        bbox=dict(facecolor=pal["box_bg"], edgecolor="none", alpha=0.88, pad=1.8),
        zorder=42,
    )

    fname = "prettymaps_valparaiso_cyberpunk.png" if is_cyber else "prettymaps_valparaiso_plan_cerros.png"
    out = OUT_DIR / fname
    fig.savefig(out, dpi=220, facecolor=pal["paper"])
    plt.close(fig)
    return out


def render_santiago_medallion(vd: dict, layers: dict, circle_geom, cx: float, cy: float, radius_m: float, theme_name: str) -> Path:
    pal = THEMES[theme_name]
    is_cyber = theme_name == "cyberpunk"

    fig = plt.figure(figsize=(6.0, 6.0), dpi=220, facecolor=pal["paper"])
    ax = fig.add_axes([0.025, 0.025, 0.95, 0.95])
    ax.set_facecolor(pal["paper"])
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)

    ax.add_patch(Circle((cx, cy), radius_m, facecolor=pal["land"], edgecolor="none", zorder=0))
    draw_osm_layers(ax, layers, circle_geom, pal, draw_coast_land=None, is_cyber=is_cyber)

    ax.add_patch(Circle((cx, cy), radius_m, facecolor="none", edgecolor=pal["med_rim"], linewidth=2.2, zorder=30))
    ax.add_patch(Circle((cx, cy), radius_m + 38, facecolor="none", edgecolor=pal["med_rim2"], linewidth=0.95, alpha=0.85, zorder=30))

    stgo_schools = [s for s in vd["schools"] if str(s["cut_com"]).zfill(5) == "13101"]
    labels_cfg = {
        8488: ("Liceo Isaura Dinator", "Compartir edificio · −68,6 %", (0, -40), "center"),
        8499: ("INBA", "Compartir edificio · 1.200 cupos", (18, 32), "center"),
        8491: ("Liceo de Aplicación", "Compartir edificio · 1.069 cupos", (-6, -40), "center"),
    }
    visible_rbds = set()
    for s in stgo_schools:
        sx, sy = TO_METRIC(s["lon"], s["lat"])
        if not circle_geom.contains(Point(sx, sy)):
            continue
        rbd = int(s["rbd"])
        visible_rbds.add(rbd)
        col = pal["ruta2"]
        ax.scatter([sx], [sy], s=310 if is_cyber else 260, facecolor=col, edgecolor="none", alpha=0.28 if is_cyber else 0.22, zorder=22)
        ax.scatter([sx], [sy], s=98, facecolor=col, edgecolor=pal["ring_edge"], linewidth=2.0, zorder=24)
        t, sub, off, ha = labels_cfg[rbd]
        ax.annotate(
            f"{t}\n{sub}",
            xy=(sx, sy),
            xytext=off,
            textcoords="offset points",
            ha=ha,
            va="center",
            fontsize=7.4,
            fontweight="semibold",
            color=pal["ink"],
            linespacing=1.18,
            bbox=dict(boxstyle="round,pad=0.35", facecolor=pal["box_bg"], edgecolor=col, lw=1.2, alpha=0.96),
            arrowprops=dict(arrowstyle="-|>", color=col, lw=1.2, mutation_scale=9, shrinkA=0, shrinkB=6),
            zorder=36,
        )
    assert visible_rbds == set(labels_cfg.keys()), "All visible Santiago schools must be labeled!"

    pqx, pqy = TO_METRIC(-70.6820, -33.4420)
    ax.text(pqx, pqy, "Parque\nQuinta Normal", fontsize=7.6, fontweight="medium", color=pal["park_text"], ha="center", va="center", zorder=18)

    pad = radius_m * 1.06
    ax.set_xlim(cx - pad, cx + pad)
    ax.set_ylim(cy - pad, cy + pad)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("")
    ax.set_ylabel("")

    ax.text(
        cx, cy - radius_m * 0.84,
        "SANTIAGO · 6 DE 6 COMPARTIR SIN CERRAR",
        ha="center",
        va="center",
        fontsize=7.2,
        fontweight="bold",
        color=pal["ruta2"],
        bbox=dict(boxstyle="round,pad=0.36", facecolor=pal["box_bg"], edgecolor=pal["spine"], lw=0.9, alpha=0.96),
        zorder=40,
    )

    fname = "prettymaps_santiago_cyberpunk.png" if is_cyber else "prettymaps_santiago_compartir.png"
    out = OUT_DIR / fname
    fig.savefig(out, dpi=220, facecolor=pal["paper"])
    plt.close(fig)
    return out


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    vd = json.loads(VIEWER_JSON.read_text(encoding="utf-8"))
    uv = gpd.read_parquet(UV_PARQUET, columns=["cod_com", "geometry"])
    valpo_land = uv[uv["cod_com"].astype(str).str.zfill(5).isin(["05101", "05109"])].to_crs(METRIC_CRS)
    valpo_land_union = gpd.GeoSeries([valpo_land.geometry.buffer(0).union_all()], crs=METRIC_CRS)

    # Preload Valparaíso OSM once
    valpo_bbox = (-71.6345, -33.0630, -71.5920, -33.0385)
    valpo_clip = transform(TO_METRIC, box(*valpo_bbox))
    valpo_layers = preload_osm(valpo_bbox, valpo_clip)

    # Preload Santiago OSM once
    cx, cy = TO_METRIC(-70.6725, -33.4455)
    radius_m = 1650.0
    stgo_circle = Point(cx, cy).buffer(radius_m, resolution=128)
    stgo_layers = preload_osm((-70.695, -33.464, -70.650, -33.427), stgo_circle)

    outputs = {}
    for theme in ("light", "cyberpunk"):
        pv = render_valparaiso(vd, valpo_land_union, valpo_layers, theme)
        ps = render_santiago_medallion(vd, stgo_layers, stgo_circle, cx, cy, radius_m, theme)
        outputs[f"valparaiso_{theme}"] = {"path": str(pv), "bytes": pv.stat().st_size}
        outputs[f"santiago_{theme}"] = {"path": str(ps), "bytes": ps.stat().st_size}

    print(json.dumps(outputs, indent=2))


if __name__ == "__main__":
    main()
