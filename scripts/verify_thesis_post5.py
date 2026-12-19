#!/usr/bin/env python3
"""Falsable standalone gate for Thesis Extension Post V (ES/EN + Annexes + Public CSV + Anchors + MapLibre Bundle).

Runs 100% standalone inside activos/3cucharadas using assets/data/tesis-post5/post5_audit_anchors.json.

Supports:
  --check-data                          Verify CSV & anchor invariants only (no editorial file reads)
  --fixture causal-overclaim            Must exit 1 (injects forbidden causal claim in memory)
  --fixture pie-false-positive          Must exit 1 (injects AFP-01 teacher-growth false positive in memory)
  --fixture private-as-public-reuse     Must exit 1 (injects Particular Subvencionado in public CSV in memory)
  --fixture eli5-label                  Must exit 1 (injects forbidden ELI5 / En simple: label in memory)
  --fixture region-coverage-missing     Must exit 1 (drops a region code from anchors in memory)
  --fixture missing-visual              Must exit 1 (breaks a referenced SVG path in memory)
  --fixture care-cutoff-missing         Must exit 1 (strips 2023-2024 Care Map cutoff disclosure in memory)
  --fixture missing-viewer-bundle       Must exit 1 (simulates missing MapLibre explorer bundle in memory)
  --fixture duplicate-rbd               Must exit 1 (duplicates an RBD row in public CSV in memory)
  --fixture anchor-number-drift         Must exit 1 (mutates an anchor count in Post V ES in memory)
  --fixture small-anchor-drift          Must exit 1 (mutates '24 (43,6 %)' in Post V ES in memory)
  --fixture forbidden-pathway-label     Must exit 1 (injects 'traslado garantizado' in public CSV in memory)
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import statistics
from collections import Counter
from pathlib import Path

SITE_ROOT = Path(__file__).resolve().parents[1]

POST_ES = SITE_ROOT / "_posts/2026-12-18-vaciamiento-escolar-reconversion-cuidados.md"
POST_EN = SITE_ROOT / "_posts/2026-12-18-vaciamiento-escolar-reconversion-cuidados-en.md"
ANNEX_ES = SITE_ROOT / "_pages/tesis-post5-anexo-metodologico.md"
ANNEX_EN = SITE_ROOT / "_pages/tesis-post5-anexo-metodologico-en.md"
CSV_PATH = SITE_ROOT / "assets/data/tesis-post5/post5_regional_shortlist.csv"
VIEWER_DATA = SITE_ROOT / "assets/data/tesis-post5/viewer_data.json"
ANCHORS_JSON = SITE_ROOT / "assets/data/tesis-post5/post5_audit_anchors.json"
FIG_MANIFEST = SITE_ROOT / "assets/images/tesis-post5/manifest.json"
VIEWER_DIST_DIR = SITE_ROOT / "assets/dist/thesis_post5_map"
VIEWER_MANIFEST = VIEWER_DIST_DIR / "manifest.json"
STANDALONE_DIR = SITE_ROOT / "vaciamiento_escolar_cuidados"
BASEMAP_COMUNAS = SITE_ROOT / "assets/data/tesis-post5/chile_comunas_basemap.geojson"
BASEMAP_REGIONES = SITE_ROOT / "assets/data/tesis-post5/chile_regiones_basemap.geojson"
HERO_DIR = SITE_ROOT / "assets/images/heroes-v2/vaciamiento-escolar-reconversion-cuidados"

REQUIRED_FIG_STEMS = (
    "fig2-pie-guard-ivco",
    "fig1-regional-hollowing",
    "fig3-pathways-care-demand",
    "fig4-care-supply-gap",
)
PRIVATE_RE = re.compile(
    r"/(?:home|mnt|opt|run|tmp)/|file://|stata08|(?<![%A-Za-z0-9.])\d{7,8}-[0-9kK]\b|\b(?:mrun|rut|run|person_id)\s*[:=]\s*\S+",
    re.I,
)
ELI5_RE = re.compile(r"\bELI5\b|\bEn simple\s*:", re.I)
CARE_CUTOFF_RE = re.compile(r"2023[\u2013-]2024")
BACKTICK_NUMBER_RE = re.compile(r"`\d[\d.,]*(?:\s*(?:%|×|km))?`")
CAUSAL_ES = [
    r"\b(?:el vaciamiento|cerrar escuelas|la reconversión)\s+(?:causa|provoca|demuestra un efecto causal)\b",
    r"\b(?:efecto|impacto) causal (?:confirmado|demostrado|identificado)\b",
    r"\b(?:demostramos|identificamos) (?:un|el) efecto causal\b",
]
CAUSAL_EN = [
    r"\b(?:school hollowing|closing schools|repurposing)\s+(?:causes|proves a causal effect)\b",
    r"\b(?:confirmed|demonstrated|identified) causal (?:effect|impact)\b",
    r"\b(?:we demonstrate|we identify) (?:a|the) causal effect\b",
]
ALLOWED_PUBLIC_DEPE = {"Corp. Municipal", "Municipal DAEM", "SLEP"}
CANONICAL_REGION_CODES = list(range(1, 17))
SANITIZED_RUTA3 = "Ruta 3 · Evaluar reconversión (sujeta a receptora y consulta)"
FORBIDDEN_PATHWAY_RE = re.compile(r"traslado garantizado|reconversi[oó]n integral", re.I)
STALE_CITATION_RE = re.compile(
    r"Stampini|Ibarrar[aá]n|Quantitative Economics\*?\s*9\s*\(2\)|vaciamiento cr[oó]nico|\bdesierto diurno\b|\bday-care desert\b",
    re.I,
)
GLOSS_INCLUDE_RE = re.compile(r"\{%\s*include\s+gloss-term\.html\b[^%]*?\bterm=\"([^\"]+)\"[^%]*?%\}")


def has_numeric_anchor(text: str, token: str) -> bool:
    """Match standalone numeric/percentage anchors without false hits inside larger numbers (e.g. '24' in '2024')."""
    pat = rf"(?<![\d.,]){re.escape(token)}(?!\d|[.,]\d)"
    return re.search(pat, text) is not None


def fmt_int(n: int, lang: str) -> str:
    s = f"{n:,}"
    return s.replace(",", ".") if lang == "es" else s


def fmt_pct(v: float, lang: str) -> str:
    s = f"{v:.1f}"
    return f"{s.replace('.', ',')} %" if lang == "es" else f"{s}%"


def parse_finite(val: str | None, field: str, row_idx: int, errors: list[str]) -> float | None:
    try:
        x = float(val if val is not None else "")
    except ValueError:
        errors.append(f"Row {row_idx} non-numeric {field}: {val!r}")
        return None
    if not math.isfinite(x):
        errors.append(f"Row {row_idx} non-finite {field}: {val!r}")
        return None
    return x


def parse_bool_strict(val: str | None, field: str, row_idx: int, errors: list[str]) -> bool | None:
    if val == "True":
        return True
    if val == "False":
        return False
    errors.append(f"Row {row_idx} non-normalized boolean {field}: {val!r}")
    return None


def word_count_body(md_text: str) -> int:
    body = md_text.split("\n---\n", 1)[1] if md_text.startswith("---\n") and "\n---\n" in md_text[4:] else md_text
    body_main = re.split(r"^##\s+(?:Referencias|References)\b", body, maxsplit=1, flags=re.M)[0]
    body_main = GLOSS_INCLUDE_RE.sub(r"\1", body_main)
    body_main = re.sub(r"<!--.*?-->", " ", body_main, flags=re.S)
    body_main = re.sub(r"\{%.*?%\}|\{\{.*?\}\}", " ", body_main, flags=re.S)
    clean = re.sub(r"</?[A-Za-z][^>]*>", " ", body_main)
    return len(re.findall(r"\b\w+\b", clean))


def check_data(fixture: str | None = None) -> tuple[list[str], dict]:
    errors: list[str] = []
    meta: dict = {}
    if not CSV_PATH.is_file():
        return [f"Missing public CSV: {CSV_PATH}"], meta
    if not ANCHORS_JSON.is_file():
        return [f"Missing standalone anchors JSON: {ANCHORS_JSON}"], meta

    csv_text = CSV_PATH.read_text(encoding="utf-8")
    if fixture == "forbidden-pathway-label":
        csv_text += "\nRuta 3: Reconversión integral a cuidados (traslado garantizado)\n"
    if PRIVATE_RE.search(csv_text):
        errors.append("Private path, internal host, or MRUN/RUT leaked in public CSV")
    if FORBIDDEN_PATHWAY_RE.search(csv_text):
        errors.append("Forbidden pathway label ('traslado garantizado' / 'reconversión integral') found in public CSV")

    anc_text = ANCHORS_JSON.read_text(encoding="utf-8")
    if PRIVATE_RE.search(anc_text):
        errors.append("Private path, internal host, or MRUN/RUT leaked in post5_audit_anchors.json")
    if FORBIDDEN_PATHWAY_RE.search(anc_text):
        errors.append("Forbidden pathway label ('traslado garantizado' / 'reconversión integral') found in post5_audit_anchors.json")

    with CSV_PATH.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    anchors = json.loads(anc_text)
    meta["anchors"] = anchors
    meta["csv_rows"] = len(rows)

    if fixture == "private-as-public-reuse":
        rows[0]["depe_label"] = "Particular Subvencionado"
    if fixture == "pie-false-positive":
        rows[0]["delta_mat_vs_peak_pct"] = "-12.0"
        rows[0]["delta_dc_tot_vs_peak_pct"] = "25.0"
    if fixture == "region-coverage-missing":
        anchors["region_codes"] = anchors["region_codes"][:-1]
    if fixture == "duplicate-rbd" and len(rows) >= 2:
        rows[1]["rbd"] = rows[0]["rbd"]

    if sorted(anchors.get("region_codes", [])) != CANONICAL_REGION_CODES:
        errors.append(f"Expected 16 unique canonical region codes 1..16, got {anchors.get('region_codes')}")
    meta["regions_count"] = len(set(anchors.get("region_codes", [])))

    required_cols = {
        "rbd",
        "depe_label",
        "ruta_indicativa",
        "rural_isolated_protected",
        "modalidad_a_evaluar",
        "near_distance_threshold",
        "care_gap_tier",
        "resguardo_comunitario_flag",
    }
    missing_cols = required_cols - set(rows[0].keys() if rows else [])
    if missing_cols:
        errors.append(f"Missing required CSV columns: {sorted(missing_cols)}")

    seen_rbds: set[int] = set()
    rural_prot_count = 0
    near_thresh_count = 0
    cccp_dists: list[float] = []
    for i, r in enumerate(rows):
        rbd_f = parse_finite(r.get("rbd"), "rbd", i, errors)
        if rbd_f is not None:
            rbd_i = int(rbd_f)
            if rbd_i in seen_rbds:
                errors.append(f"Duplicate RBD in public CSV row {i}: {rbd_i}")
            seen_rbds.add(rbd_i)

        if r.get("depe_label") not in ALLOWED_PUBLIC_DEPE:
            errors.append(f"Non-public school in public CSV row {i}: {r.get('depe_label')}")

        dmat = parse_finite(r.get("delta_mat_vs_peak_pct"), "delta_mat_vs_peak_pct", i, errors)
        ddc = parse_finite(r.get("delta_dc_tot_vs_peak_pct"), "delta_dc_tot_vs_peak_pct", i, errors)
        if dmat is not None and ddc is not None:
            if ddc > 0.0 and dmat > -15.0:
                errors.append(f"AFP-01 PIE/SEP false positive in row {i}: delta_dc_tot={ddc}>0 with delta_mat={dmat}>-15%")
            elif dmat > -20.0:
                errors.append(f"Shortlist enrollment drop too shallow in row {i}: delta_mat={dmat} > -20%")

        rprot = parse_bool_strict(r.get("rural_isolated_protected"), "rural_isolated_protected", i, errors)
        nthr = parse_bool_strict(r.get("near_distance_threshold"), "near_distance_threshold", i, errors)
        resg = parse_bool_strict(r.get("resguardo_comunitario_flag"), "resguardo_comunitario_flag", i, errors)
        p4a7 = parse_bool_strict(r.get("has_programa_4a7_on_rbd"), "has_programa_4a7_on_rbd", i, errors)
        pie_pct = parse_finite(r.get("share_pie_2026_pct"), "share_pie_2026_pct", i, errors)
        d_cccp = parse_finite(r.get("d_cccp_km"), "d_cccp_km", i, errors)
        if d_cccp is not None:
            cccp_dists.append(d_cccp)
        if resg is not None and p4a7 is not None and pie_pct is not None:
            expected_resg = p4a7 or (pie_pct >= 40.0) or ("planta fija" in r.get("hollowing_tier", "").lower())
            if resg != expected_resg:
                errors.append(f"Safeguard flag mismatch in row {i}: resguardo_comunitario_flag={resg} vs expected={expected_resg}")

        ruta = r.get("ruta_indicativa", "")
        is_rural_ruta = ruta.startswith("Protección Rural")
        if rprot is not None:
            if rprot:
                rural_prot_count += 1
            if rprot != is_rural_ruta:
                errors.append(f"P0 mismatch in row {i}: rural_isolated_protected={rprot} vs ruta_indicativa={ruta!r}")
            if rprot and any(k in ruta for k in ("Ruta 1", "Ruta 3")):
                errors.append(f"Rural isolated school assigned to transfer/full-reuse row {i}")
        if nthr:
            near_thresh_count += 1

    expected_total = sum(anchors.get("by_region_shortlist_counts", {}).values())
    if len(rows) != expected_total:
        errors.append(f"CSV row count ({len(rows)}) != sum of regional counts ({expected_total})")

    actual_pathways = Counter(r.get("ruta_indicativa", "") for r in rows)
    expected_pathways = anchors.get("valhalla", {}).get("pathway_counts", {})
    if SANITIZED_RUTA3 not in expected_pathways:
        errors.append(f"Sanitized Ruta 3 label missing from anchors pathway_counts: {SANITIZED_RUTA3!r}")
    if dict(actual_pathways) != expected_pathways:
        errors.append(f"Pathway counts mismatch: CSV={dict(actual_pathways)} vs anchors={expected_pathways}")

    actual_tiers = Counter(r.get("care_gap_tier", "") for r in rows)
    expected_tiers = anchors.get("care_supply", {}).get("care_gap_tier_counts", {})
    if dict(actual_tiers) != expected_tiers:
        errors.append(f"Operating care-gap tiers mismatch: CSV={dict(actual_tiers)} vs anchors={expected_tiers}")

    if near_thresh_count != anchors.get("valhalla", {}).get("near_distance_threshold_count"):
        errors.append(f"near_distance_threshold count ({near_thresh_count}) != anchor")

    if cccp_dists:
        actual_median_cccp = round(statistics.median(cccp_dists), 1)
        expected_median_cccp = anchors.get("care_supply", {}).get("median_cccp_km")
        if actual_median_cccp != expected_median_cccp:
            errors.append(f"median_cccp_km mismatch: CSV={actual_median_cccp} vs anchors={expected_median_cccp}")

    # Verify S5 (strictly public receivers) and community_safeguards anchors against CSV
    t55 = [r for r in rows if r.get("ruta_indicativa", "").startswith(("Ruta 1", "Ruta 3"))]
    s5_anchor = anchors.get("sensitivities", {}).get("S5_public_receivers_only", {})
    actual_s5_pub = sum(1 for r in t55 if r.get("nearest_receiver_depe") in ALLOWED_PUBLIC_DEPE)
    actual_s5_nonpub = len(t55) - actual_s5_pub
    if s5_anchor.get("strictly_public_total") != actual_s5_pub or s5_anchor.get("non_public_total") != actual_s5_nonpub:
        errors.append(
            f"S5_public_receivers_only mismatch: CSV=({actual_s5_pub} pub, {actual_s5_nonpub} non-pub) "
            f"vs anchors=({s5_anchor.get('strictly_public_total')}, {s5_anchor.get('non_public_total')})"
        )

    sg_anchor = anchors.get("community_safeguards", {}).get("transfer_routes_55", {})
    actual_sg_t55 = sum(1 for r in t55 if r.get("resguardo_comunitario_flag") == "True")
    if sg_anchor.get("any_safeguard_unique") != actual_sg_t55:
        errors.append(
            f"community_safeguards.transfer_routes_55.any_safeguard_unique mismatch: "
            f"CSV={actual_sg_t55} vs anchors={sg_anchor.get('any_safeguard_unique')}"
        )

    meta["rural_prot_count"] = rural_prot_count
    meta["near_thresh_count"] = near_thresh_count
    return errors, meta


def check_anchor_numbers(text: str, lang: str, kind: str, anchors: dict, name: str, errors: list[str]) -> None:
    nat = anchors["national"]
    val = anchors["valhalla"]
    cs = anchors["care_supply"]
    pw = val["pathway_counts"]
    tiers = cs["care_gap_tier_counts"]

    # Core ~20 anchor figures required across ES & EN posts and annexes
    must_contain = [
        fmt_int(nat["public_eligible"], lang),
        fmt_int(nat["public_critical"], lang),
        fmt_pct(nat["public_critical_pct"], lang),
        fmt_int(nat["public_proxy_seats"], lang),
        fmt_int(nat["private_sub_critical"], lang),
        fmt_pct(nat["private_sub_critical_pct"], lang),
        fmt_int(nat["afp01_public_guarded"], lang),
        fmt_int(nat["shortlist_total"], lang),
        fmt_int(nat["shortlist_proxy_seats"], lang),
        str(pw["Ruta 2: Co-uso compartido (escuela-complejo)"]),
        str(pw[SANITIZED_RUTA3]),
        str(pw["Ruta 1: Traslado voluntario a RBD receptor cercano"]),
        str(pw["Protección Rural / Co-uso comunitario"]),
        str(cs["eleam_points"]),
        str(cs["cediam_points"]),
        str(cs["cccp_valid_points"]),
        str(cs["no_eleam_comuna_n"]),
        str(cs["no_cediam_comuna_n"]),
        str(cs["programa_4a7_overlap_count"]),
        str(tiers["Sin cobertura diurna cercana en Chile Cuida 140"]),
        str(tiers["Sin cobertura diurna cercana fuera de Chile Cuida 140"]),
        str(tiers["Oferta operativa parcial o distante"]),
        str(tiers["Oferta operativa cercana (≤ 2 km)"]),
        fmt_pct(nat["casen_dep_65_median_pct"], lang),
        str(val["reclassified_count"]),
    ]
    if kind == "post":
        psub_n = val["transfer_receivers_by_depe"]["Particular Subvencionado"]
        must_contain.append(str(psub_n))
        transfer_total = sum(val["transfer_receivers_by_depe"].values())
        psub_pct = fmt_pct(100.0 * psub_n / transfer_total, lang)
        psub_ctx_pat = rf"(?<![\d.,]){psub_n}\s*\(\s*{re.escape(psub_pct)}\s*\)"
        if not re.search(psub_ctx_pat, text):
            errors.append(f"Contextual anchor '{psub_n} ({psub_pct})' missing or drifted in {name}")

    for token in must_contain:
        if not has_numeric_anchor(text, token):
            errors.append(f"Anchor figure {token!r} missing or drifted in {name}")


def check_posts_and_visuals(anchors: dict, fixture: str | None = None) -> tuple[list[str], dict]:
    errors: list[str] = []
    stats: dict = {}
    docs = [
        ("es", "post", POST_ES),
        ("en", "post", POST_EN),
        ("es", "annex", ANNEX_ES),
        ("en", "annex", ANNEX_EN),
    ]
    for lang, kind, path in docs:
        if not path.is_file():
            errors.append(f"Missing document: {path.name}")
            continue
        text = path.read_text(encoding="utf-8")
        if fixture == "eli5-label" and lang == "es" and kind == "post":
            text += "\nEn simple: esto es ELI5.\n"
        if fixture == "causal-overclaim" and lang == "es" and kind == "post":
            text += "\nDemostramos un efecto causal directo de cerrar escuelas.\n"
        if fixture == "missing-visual" and lang == "es" and kind == "post":
            text = text.replace("fig1-regional-hollowing-es-light-desktop.svg", "fig_nonexistent_999.svg")
        if fixture == "care-cutoff-missing" and lang == "es" and kind == "post":
            text = CARE_CUTOFF_RE.sub("sin corte", text)
        if fixture == "anchor-number-drift" and lang == "es" and kind == "post":
            text = text.replace("331", "999")
        if fixture == "small-anchor-drift" and lang == "es" and kind == "post":
            text = text.replace("24 (43,6 %)", "99 (43,6 %)")
        if fixture == "private-rut-leak" and lang == "es" and kind == "post":
            text += "\nCaso RUT 12345678-9 filtrado.\n"
        if fixture == "stale-citation-or-snac" and lang == "es" and kind == "post":
            text = text.replace("21.805", "00.000") + "\nAranco, Natalia, Marco Stampini.\n"

        if PRIVATE_RE.search(text):
            errors.append(f"Private path/ID/host leaked in {path.name}")
        if ELI5_RE.search(text):
            errors.append(f"Forbidden ELI5 / 'En simple:' label exposed in {path.name}")
        if STALE_CITATION_RE.search(text):
            errors.append(f"Stale citation or retired term found in {path.name}: {STALE_CITATION_RE.search(text).group(0)!r}")
        for pat in (CAUSAL_ES if lang == "es" else CAUSAL_EN):
            if re.search(pat, text, re.I):
                errors.append(f"Forbidden causal overclaim in {path.name}")
        if kind == "post":
            snac_tok = "21.805" if lang == "es" else "21,805"
            slep_tok = "21.040" if lang == "es" else "21,040"
            if snac_tok not in text or slep_tok not in text or "20/2021" not in text:
                errors.append(f"Missing SNAC/SLEP/DS20 statutory anchors ({snac_tok}, {slep_tok}, 20/2021) in {path.name}")

        # Verify all /assets/... references resolve on disk for BOTH posts AND annexes
        for m in re.findall(r"/assets/[^\s'\" )]+", text):
            target = SITE_ROOT / m.lstrip("/")
            if not target.is_file():
                errors.append(f"Broken asset reference in {path.name}: {m}")

        # Verify ~20 anchor figures across all 4 documents
        if anchors:
            check_anchor_numbers(text, lang, kind, anchors, path.name, errors)

        if kind == "post":
            wc = word_count_body(text)
            stats[f"wc_{lang}"] = wc
            if wc > 3300 or wc < 1100:
                errors.append(f"Post body word count out of synthetic range [1100..3300] in {path.name}: {wc}")
            if "post5_bip_care_2024_2027.csv" not in text or "309" not in text or "76" not in text:
                errors.append(f"Missing BIP 2024-2027 / PRLAC 309 / CCCP 76 sensitivity disclosure in {path.name}")
            word = "Cucharada" if lang == "es" else "Spoonful"
            heads = re.findall(rf"^##\s+{word}\s+([1-3])\s*:", text, re.M)
            if heads != ["1", "2", "3"]:
                errors.append(f"Expected 3 ordered {word} headings in {path.name}, got {heads}")
            if "<aside" in text:
                errors.append(f"Embedded <aside> methodological box forbidden in Post V main body: {path.name}")
            if not CARE_CUTOFF_RE.search(text):
                errors.append(f"Missing 2023-2024 Care Map cutoff disclosure in {path.name}")
            if "{% include thesis-post5-explorer.html %}" not in text:
                errors.append(f"Missing interactive explorer include in {path.name}")
            for stem in REQUIRED_FIG_STEMS:
                if stem not in text:
                    errors.append(f"Missing required figure stem {stem} in {path.name}")
            body_main = re.split(r"^##\s+(?:Referencias|References)\b", text.split("\n---\n", 1)[1], maxsplit=1, flags=re.M)[0]
            bad_ticks = BACKTICK_NUMBER_RE.findall(body_main)
            if bad_ticks:
                errors.append(f"Backticks around standalone numbers in prose ({path.name}): {bad_ticks[:5]}")

    if not FIG_MANIFEST.is_file():
        errors.append("Missing assets/images/tesis-post5/manifest.json")
    bip_csv = SITE_ROOT / "assets/data/tesis-post5/post5_bip_care_2024_2027.csv"
    if fixture == "missing-bip-csv" or not bip_csv.is_file():
        errors.append("Missing assets/data/tesis-post5/post5_bip_care_2024_2027.csv")
    else:
        with bip_csv.open("r", encoding="utf-8", newline="") as bfh:
            bip_rows = list(csv.DictReader(bfh))
        if len(bip_rows) != 158:
            errors.append(f"Expected 158 BIP initiatives in post5_bip_care_2024_2027.csv, got {len(bip_rows)}")
    if not VIEWER_DATA.is_file():
        errors.append("Missing assets/data/tesis-post5/viewer_data.json")
    else:
        viewer_text = VIEWER_DATA.read_text(encoding="utf-8")
        if PRIVATE_RE.search(viewer_text):
            errors.append("Private path/ID/host leaked in assets/data/tesis-post5/viewer_data.json")
        if FORBIDDEN_PATHWAY_RE.search(viewer_text):
            errors.append("Forbidden pathway label ('traslado garantizado' / 'reconversión integral') found in viewer_data.json")
        vd_obj = json.loads(viewer_text)
        bmeta = vd_obj.get("bip_metadata") or {}
        if bmeta.get("cutoff") != "2026-11-30" or bmeta.get("in80_total_idis") != 158:
            errors.append(f"Invalid or stale bip_metadata in viewer_data.json: {bmeta}")

    if not VIEWER_MANIFEST.is_file() or fixture == "missing-viewer-bundle":
        errors.append("Missing MapLibre explorer bundle manifest: assets/dist/thesis_post5_map/manifest.json")
    else:
        vman = json.loads(VIEWER_MANIFEST.read_text(encoding="utf-8"))
        entry = vman.get("assets/src/thesis_post5_map/main.ts")
        if not entry or not entry.get("file"):
            errors.append("Missing main.ts entry in MapLibre explorer manifest.json")
        else:
            js_file = VIEWER_DIST_DIR / entry["file"]
            if not js_file.is_file():
                errors.append(f"Missing compiled MapLibre JS bundle: {entry['file']}")
            else:
                js_text = js_file.read_text(encoding="utf-8", errors="ignore")
                if "tile.openstreetmap.org" in js_text:
                    errors.append("Forbidden external CDN tile.openstreetmap.org found in compiled MapLibre JS bundle")
                if FORBIDDEN_PATHWAY_RE.search(js_text):
                    errors.append("Forbidden pathway label ('traslado garantizado' / 'reconversión integral') found in compiled MapLibre JS bundle")
            for css_rel in entry.get("css", []):
                if not (VIEWER_DIST_DIR / css_rel).is_file():
                    errors.append(f"Missing compiled MapLibre CSS bundle: {css_rel}")

    if fixture == "missing-standalone-viewer" or not (STANDALONE_DIR / "index.html").is_file() or not (STANDALONE_DIR / "style.css").is_file():
        errors.append("Missing standalone territorial viewer microsite: vaciamiento_escolar_cuidados/{index.html,style.css}")
    else:
        st_html = (STANDALONE_DIR / "index.html").read_text(encoding="utf-8")
        if PRIVATE_RE.search(st_html):
            errors.append("Private path/ID/host leaked in vaciamiento_escolar_cuidados/index.html")
        if FORBIDDEN_PATHWAY_RE.search(st_html):
            errors.append("Forbidden pathway label found in vaciamiento_escolar_cuidados/index.html")
        if "tile.openstreetmap.org" in st_html or "fonts.googleapis.com" in st_html:
            errors.append("Forbidden external CDN found in vaciamiento_escolar_cuidados/index.html")
        if "https://3cucharadas.cl/vaciamiento_escolar_cuidados/" not in st_html:
            errors.append("Canonical URL missing in vaciamiento_escolar_cuidados/index.html")
        if STALE_CITATION_RE.search(st_html):
            errors.append("Stale term found in vaciamiento_escolar_cuidados/index.html")
        if "data-vc-gloss=" not in st_html or 'class="vc-glossary"' not in st_html:
            errors.append("Missing accessible ⓘ capsules or quick glossary accordion in vaciamiento_escolar_cuidados/index.html")
        if re.search(r"<label\b[^>]*>(?:(?!</label>).)*<button\b", st_html, re.S | re.I):
            errors.append("Invalid HTML: <button> nested inside <label> in vaciamiento_escolar_cuidados/index.html")

    for bm_path in (BASEMAP_COMUNAS, BASEMAP_REGIONES):
        if not bm_path.is_file():
            errors.append(f"Missing same-origin Chile vector basemap: {bm_path.name}")
        else:
            bm_text = bm_path.read_text(encoding="utf-8")
            if PRIVATE_RE.search(bm_text):
                errors.append(f"Private path/ID/host leaked in {bm_path.name}")

    for fname in ("hero-1600x900.webp", "hero-mobile-800x450.webp", "teaser-1280x720.webp", "teaser-mobile-640x360.webp", "og-1200x630.webp"):
        if not (HERO_DIR / fname).is_file():
            errors.append(f"Missing hero v2 variant: {fname}")

    return errors, stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Falsable standalone gate for Post V.")
    parser.add_argument("--check-data", action="store_true")
    parser.add_argument(
        "--fixture",
        choices=[
            "causal-overclaim",
            "pie-false-positive",
            "private-as-public-reuse",
            "eli5-label",
            "region-coverage-missing",
            "missing-visual",
            "care-cutoff-missing",
            "missing-viewer-bundle",
            "duplicate-rbd",
            "anchor-number-drift",
            "small-anchor-drift",
            "forbidden-pathway-label",
            "private-rut-leak",
            "missing-standalone-viewer",
            "stale-citation-or-snac",
        ],
        default=None,
    )
    args = parser.parse_args()

    errors, data_meta = check_data(args.fixture)
    doc_stats: dict = {}
    if not args.check_data:
        doc_errors, doc_stats = check_posts_and_visuals(data_meta.get("anchors", {}), args.fixture)
        errors.extend(doc_errors)

    if errors:
        print(f"FAIL verify_thesis_post5 (fixture={args.fixture}):")
        for e in errors:
            print(f"  - {e}")
        return 1

    if args.check_data:
        print(
            f"PASS verify_thesis_post5 --check-data "
            f"(rows={data_meta['csv_rows']}, regions={data_meta['regions_count']}, "
            f"rural_prot={data_meta['rural_prot_count']}, near_thresh={data_meta['near_thresh_count']})"
        )
        return 0

    print(
        f"PASS verify_thesis_post5 "
        f"(ES={doc_stats['wc_es']}w, EN={doc_stats['wc_en']}w, rows={data_meta['csv_rows']}, "
        f"regions={data_meta['regions_count']}, rural_prot={data_meta['rural_prot_count']}, "
        f"4 figures, MapLibre bundle 0-CDN, 25+ anchor figures verified)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
