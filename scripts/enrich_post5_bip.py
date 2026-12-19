#!/usr/bin/env python3
"""Build reproducible BIP 2024-2027 care & early-childhood overlay for Post V.

Reads official BIDAT BIP CSV files (inversiones_2024.csv .. inversiones_2027.csv,
cutoff 2026-11-30) and crosses RS-recommended or budget-funded initiatives by
commune code (CMN_CLAVE == cut_com) against the 80 communes in Post V's 154-school
shortlist.

Outputs:
  - assets/data/tesis-post5/post5_bip_care_2024_2027.csv (initiative-level open table)
  - Updates assets/data/tesis-post5/viewer_data.json with commune-level `bip`
    counts/highlights per school and top-level `bip_metadata`.
"""
from __future__ import annotations

import argparse
import csv
import json
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

csv.field_size_limit(10 * 1024 * 1024)

SITE_ROOT = Path(__file__).resolve().parents[1]
VIEWER_JSON = SITE_ROOT / "assets/data/tesis-post5/viewer_data.json"
OUT_CSV = SITE_ROOT / "assets/data/tesis-post5/post5_bip_care_2024_2027.csv"

EXCLUDE_TERMS = (
    "BICIESTACIONAMIENTO",
    "VEHICULO",
    "PANELES SOLARES",
    "BUSES",
    "MINIBUS",
    "CARROS PARA",
    "RADIOLOGICO",
    "RESCATE",
    "PLAZA",
    "SEDE CLUB",
    "SEDE SOCIAL",
)

NEW_CAP_TERMS = (
    "CONSTRUCCION",
    "HABILITACION",
    "AMPLIACION",
    "ADQUISICION INMUEBLE",
    "ADQUISICION DE TERRENO",
)


def norm(text: str | None) -> str:
    return (
        unicodedata.normalize("NFKD", (text or ""))
        .encode("ascii", "ignore")
        .decode("ascii")
        .upper()
        .strip()
    )


def classify_bip(nom_norm: str) -> str | None:
    if any(term in nom_norm for term in EXCLUDE_TERMS):
        return None
    if any(k in nom_norm for k in ("ELEAM", "LARGA ESTADIA", "HOGAR DE ANCIAN")):
        return "ELEAM"
    if any(
        k in nom_norm
        for k in (
            "CEDIAM",
            "CENTRO DIURNO",
            "CENTRO DIA ADULTO",
            "CENTRO DE DIA ADULTO",
            "CENTRO DIA, COMUNA",
        )
    ):
        return "CEDIAM"
    if "CUIDADO" in nom_norm and any(
        k in nom_norm
        for k in (
            "CENTRO COMUNITARIO",
            "CENTROS COMUNITARIOS",
            "CHILE CUIDA",
            "CENTRO DE CUIDADO",
        )
    ):
        return "CCCP"
    if "VIVIENDAS TUTELADAS" in nom_norm or "VIVIENDA TUTELADA" in nom_norm:
        return "CVT"
    if any(
        k in nom_norm
        for k in ("JARDIN INFANTIL", "JARDINES INFANTILES", "SALA CUNA", "SALAS CUNA")
    ):
        return "JARDIN_SC"
    if any(
        k in nom_norm
        for k in (
            "CENTRO INTEGRAL DEL ADULTO MAYOR",
            "CENTRO COMUNITARIO DEL ADULTO MAYOR",
            "CENTRO DEL ADULTO MAYOR",
            "CENTRO ADULTO MAYOR",
            "CASA DEL ADULTO MAYOR",
        )
    ):
        return "CENTRO_AM"
    return None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--bip-dir",
        type=Path,
        default=Path("/tmp/bip_audit"),
        help="Directory containing inversiones_2024.csv .. inversiones_2027.csv",
    )
    args = parser.parse_args()

    vd = json.loads(VIEWER_JSON.read_text(encoding="utf-8"))
    schools = vd["schools"]
    post5_communes: dict[int, dict] = {}
    for s in schools:
        cut = int(s["cut_com"])
        row = post5_communes.setdefault(
            cut,
            {
                "reg": s["reg"],
                "com": s["com"],
                "n_schools": 0,
                "sin_diurna": 0,
                "rural_prot": 0,
                "com_eleam": int(s["com_eleam"]),
                "com_cediam": int(s["com_cediam"]),
                "com_cccp": int(s["com_cccp"]),
            },
        )
        row["n_schools"] += 1
        if str(s.get("gap_tier", "")).startswith("Sin cobertura diurna"):
            row["sin_diurna"] += 1
        if "rural" in str(s.get("ruta", "")).lower():
            row["rural_prot"] += 1

    recs: dict[tuple[str, str], dict] = {}
    rows_scanned = 0
    for yr in (2024, 2025, 2026, 2027):
        csv_path = args.bip_dir / f"inversiones_{yr}.csv"
        if not csv_path.exists():
            raise SystemExit(f"Missing BIP input CSV: {csv_path}")
        with csv_path.open("r", encoding="utf-8", errors="replace") as fh:
            for r in csv.DictReader(fh, delimiter=";"):
                rows_scanned += 1
                nom_raw = (r.get("EBI_NOMBRE") or "").strip()
                nom_n = norm(nom_raw)
                cat = classify_bip(nom_n)
                if not cat:
                    continue
                code = (r.get("EBI_CODIGO") or "").strip()
                rate = (r.get("EBI_RATE") or "").strip()
                etapa = norm(r.get("EBI_ETAPA_POSTULA"))
                asig = float(r.get("EBI_ASIGNADO_VIGENTE") or 0)
                dev = float(r.get("EBI_DEVENGO_SIGFE") or 0)
                gast = float(r.get("EBI_GASTO_VIGENTE") or 0)
                cmn_raw = (r.get("CMN_CLAVE") or "").strip()
                try:
                    cmn = int(float(cmn_raw)) if cmn_raw else 0
                except ValueError:
                    cmn = 0

                is_new = any(k in nom_n for k in NEW_CAP_TERMS)
                is_repos = "REPOSICION" in nom_n
                key = (cat, code)
                prev = recs.get(key)
                if prev is None:
                    recs[key] = {
                        "cat": cat,
                        "code": code,
                        "cmn": cmn,
                        "nom": nom_raw,
                        "ins": (r.get("EBI_INS_RESPONSABLE") or "").strip(),
                        "years": {yr},
                        "rates": {rate} if rate else set(),
                        "etapas": {etapa} if etapa else set(),
                        "max_asig_m": asig,
                        "max_dev_m": dev,
                        "max_gast_m": gast,
                        "is_new_cap": is_new,
                        "is_repos": is_repos,
                        "any_rs": rate == "RS",
                        "any_funded": (asig > 0 or dev > 0 or gast > 0),
                        "any_ejec": (
                            etapa == "EJECUCION"
                            and (rate == "RS" or asig > 0 or dev > 0 or gast > 0)
                        ),
                    }
                else:
                    prev["years"].add(yr)
                    if rate:
                        prev["rates"].add(rate)
                    if etapa:
                        prev["etapas"].add(etapa)
                    prev["max_asig_m"] = max(prev["max_asig_m"], asig)
                    prev["max_dev_m"] = max(prev["max_dev_m"], dev)
                    prev["max_gast_m"] = max(prev["max_gast_m"], gast)
                    prev["any_rs"] = prev["any_rs"] or (rate == "RS")
                    prev["any_funded"] = prev["any_funded"] or (
                        asig > 0 or dev > 0 or gast > 0
                    )
                    prev["any_ejec"] = prev["any_ejec"] or (
                        etapa == "EJECUCION"
                        and (rate == "RS" or asig > 0 or dev > 0 or gast > 0)
                    )
                    if cmn and not prev["cmn"]:
                        prev["cmn"] = cmn

    approved = [v for v in recs.values() if v["any_rs"] or v["any_funded"]]
    in80 = [v for v in approved if v["cmn"] in post5_communes]
    in80.sort(key=lambda x: (x["cmn"], x["cat"], x["code"]))

    # Write open CSV of all approved/funded BIP initiatives in the 80 Post V communes
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "cut_com",
        "region",
        "comuna",
        "categoria_bip",
        "codigo_bip",
        "nombre_iniciativa",
        "institucion_responsable",
        "anios_bip",
        "rates",
        "etapas",
        "en_ejecucion",
        "nueva_capacidad",
        "es_reposicion",
        "max_asignado_vigente_m_clp",
        "comuna_sin_eleam_2024",
        "comuna_sin_cediam_2024",
        "escuelas_post5_en_comuna",
        "escuelas_sin_diurna_en_comuna",
    ]
    with OUT_CSV.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for v in in80:
            ci = post5_communes[v["cmn"]]
            writer.writerow(
                {
                    "cut_com": v["cmn"],
                    "region": ci["reg"],
                    "comuna": ci["com"],
                    "categoria_bip": v["cat"],
                    "codigo_bip": v["code"],
                    "nombre_iniciativa": v["nom"],
                    "institucion_responsable": v["ins"],
                    "anios_bip": "|".join(str(y) for y in sorted(v["years"])),
                    "rates": "|".join(sorted(v["rates"])),
                    "etapas": "|".join(sorted(v["etapas"])),
                    "en_ejecucion": int(v["any_ejec"]),
                    "nueva_capacidad": int(v["is_new_cap"]),
                    "es_reposicion": int(v["is_repos"]),
                    "max_asignado_vigente_m_clp": int(round(v["max_asig_m"])),
                    "comuna_sin_eleam_2024": int(ci["com_eleam"] == 0),
                    "comuna_sin_cediam_2024": int(ci["com_cediam"] == 0),
                    "escuelas_post5_en_comuna": ci["n_schools"],
                    "escuelas_sin_diurna_en_comuna": ci["sin_diurna"],
                }
            )

    # Build compact per-commune BIP summary for viewer_data.json
    by_cut: dict[int, list[dict]] = {}
    for v in in80:
        by_cut.setdefault(v["cmn"], []).append(v)

    for s in schools:
        cut = int(s["cut_com"])
        items = by_cut.get(cut, [])
        eleam_n = sum(1 for x in items if x["cat"] == "ELEAM")
        cediam_n = sum(1 for x in items if x["cat"] == "CEDIAM")
        cvt_n = sum(1 for x in items if x["cat"] == "CVT")
        cam_n = sum(1 for x in items if x["cat"] == "CENTRO_AM")
        jar_n = sum(1 for x in items if x["cat"] == "JARDIN_SC")
        jar_new = sum(1 for x in items if x["cat"] == "JARDIN_SC" and x["is_new_cap"])
        care_am_n = eleam_n + cediam_n + cvt_n + cam_n
        # Up to 3 representative initiative titles (prioritize care AM first, then new-cap gardens)
        prio_order = {"ELEAM": 0, "CEDIAM": 1, "CENTRO_AM": 2, "CVT": 3, "JARDIN_SC": 4}
        top_items = sorted(
            items,
            key=lambda x: (
                prio_order.get(x["cat"], 9),
                not x["is_new_cap"],
                not x["any_ejec"],
                x["code"],
            ),
        )[:3]
        s["bip"] = {
            "eleam": eleam_n,
            "cediam": cediam_n,
            "cvt": cvt_n,
            "cam": cam_n,
            "jar": jar_n,
            "jar_new": jar_new,
            "total": len(items),
            "care_am": care_am_n,
            "top": [
                {
                    "cat": x["cat"],
                    "code": x["code"],
                    "nom": x["nom"][:95],
                    "ejec": bool(x["any_ejec"]),
                    "new_cap": bool(x["is_new_cap"]),
                }
                for x in top_items
            ],
        }

    # Compute exact national & 80-commune summary metrics
    def summarize(cat: str) -> dict:
        nac = [v for v in approved if v["cat"] == cat]
        c80 = [v for v in in80 if v["cat"] == cat]
        return {
            "nacional_idis": len(nac),
            "nacional_rs": sum(1 for v in nac if v["any_rs"]),
            "nacional_ejec": sum(1 for v in nac if v["any_ejec"]),
            "comunas80_idis": len(c80),
            "comunas80_comunas": len({v["cmn"] for v in c80}),
            "comunas80_nueva_cap_idis": sum(1 for v in c80 if v["is_new_cap"]),
            "comunas80_nueva_cap_comunas": len(
                {v["cmn"] for v in c80 if v["is_new_cap"]}
            ),
        }

    vd["bip_metadata"] = {
        "source": "BIDAT MDSF — Iniciativas de Inversión BIP 2024–2027 (corte 2026-11-30)",
        "cutoff": "2026-11-30",
        "rows_scanned": rows_scanned,
        "in80_total_idis": len(in80),
        "in80_communes_any": len(by_cut),
        "schools_in_commune_with_bip_any": sum(1 for s in schools if s["bip"]["total"] > 0),
        "schools_in_commune_with_bip_care_am": sum(
            1 for s in schools if s["bip"]["care_am"] > 0
        ),
        "schools_in_commune_with_bip_jar": sum(1 for s in schools if s["bip"]["jar"] > 0),
        "schools_in_commune_with_bip_jar_new": sum(
            1 for s in schools if s["bip"]["jar_new"] > 0
        ),
        "by_category": {
            cat: summarize(cat)
            for cat in ("ELEAM", "CEDIAM", "CCCP", "CVT", "CENTRO_AM", "JARDIN_SC")
        },
        "regulatory_2026": {
            "prlac_2025_continuidad_comunas": 215,
            "prlac_2026_proyectadas_comunas": 309,
            "prlac_resolucion": "Resolución N.º 2 de 30-01-2026 (Subsecretaría de Servicios Sociales / MDSF, modif. Res. Ex. N.º 5/2025)",
            "cccp_inaugurados_2026_hito": 76,
            "cccp_meta": 100,
        },
    }
    vd["generated_at_utc"] = datetime.now(timezone.utc).isoformat()
    VIEWER_JSON.write_text(
        json.dumps(vd, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"
    )

    print(json.dumps(vd["bip_metadata"], indent=2, ensure_ascii=False))
    print(f"Wrote {OUT_CSV} ({len(in80)} rows) and updated {VIEWER_JSON}")


if __name__ == "__main__":
    main()
