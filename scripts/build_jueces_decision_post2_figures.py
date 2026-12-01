#!/usr/bin/env python3
"""Genera 1 diagrama D2 (8 SVG: ES/EN x claro/oscuro x escritorio/movil) + 3 figuras de datos (12 SVG: ES/EN x claro/oscuro) = 20 SVG, manifest.json y _data/visuales/ para Post II."""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
import hashlib
import json
import re
import subprocess
import tempfile
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BLOG_ROOT = Path(__file__).resolve().parents[1]
WORKSPACE_ROOT = BLOG_ROOT.parents[1]
V3_DIR = WORKSPACE_ROOT / "penta-agent" / "reports" / "simil-jev-panel" / "v3"
V3_RECEIPTS = V3_DIR / "receipts"
POST2_RECEIPTS = V3_DIR / "post2" / "receipts"
RIGOR_RECEIPTS = V3_DIR / "testing_rigor" / "receipts"

D2_SCRIPTS = Path("/home/ende/.gemini/skills/d2-diagram/scripts")
RENDER_EDITORIAL_D2 = D2_SCRIPTS / "render_editorial_d2.py"
ANNOTATE_SVG = D2_SCRIPTS / "annotate_svg.py"
VALIDATE_D2 = D2_SCRIPTS / "validate_d2_output.py"

SLUG = "jueces-decision-vs-respuestas-abiertas-cpu"
FIG_DIR = BLOG_ROOT / "assets" / "images" / SLUG
HERO_DIR = BLOG_ROOT / "assets" / "images" / "heroes-v2" / SLUG
VIS_YML = BLOG_ROOT / "_data" / "visuales" / f"{SLUG}.yml"
HERO_SOURCE_SHA = "5af0f1aa16cd93dae3e37d588d65d11e1c8db39ed506584fa3ff19b5df06c909"

THEMES = {
    "light": {
        "canvas": "#faf7f0",
        "surface": "#fffaf0",
        "ink": "#26354c",
        "muted": "#526176",
        "grid": "#cbd3d9",
        "teal": "#176b7b",
        "violet": "#6755c4",
        "rose": "#a83b55",
        "amber": "#9a5e00",
        "green": "#24714f",
        "slate": "#526176",
    },
    "dark": {
        "canvas": "#161616",
        "surface": "#262626",
        "ink": "#f2f5f8",
        "muted": "#b5beca",
        "grid": "#586174",
        "teal": "#64d8e9",
        "violet": "#a79cff",
        "rose": "#f08ca3",
        "amber": "#f1c75b",
        "green": "#72d6a4",
        "slate": "#9aa5b6",
    },
}

# Mapeo determinista de paleta claro -> oscuro para los .d2 canonicos
D2_DARK_SWAPS = [
    ('"#faf7f0"', '"#161616"'),
    ('"#fffaf0"', '"#20242c"'),
    ('"#e8f3f5"', '"#142a33"'),
    ('"#e7f5ee"', '"#132b22"'),
    ('"#fbecef"', '"#331924"'),
    ('"#e8f4f7"', '"#122c36"'),
    ('"#f1eefb"', '"#221d3a"'),
    ('"#1b2a3d"', '"#f2f5f8"'),
    ('"#26354c"', '"#e4eaf2"'),
    ('"#163d2c"', '"#d9f7e8"'),
    ('"#571a29"', '"#fde2e9"'),
    ('"#0f3f4a"', '"#dcf6fb"'),
    ('"#33266d"', '"#ece8ff"'),
    ('"#526176"', '"#9aa5b6"'),
    ('"#24714f"', '"#72d6a4"'),
    ('"#a83b55"', '"#f08ca3"'),
    ('"#176b7b"', '"#64d8e9"'),
    ('"#6755c4"', '"#a79cff"'),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def fmt_num(val: float, dec: int, lang: str) -> str:
    q = Decimal("1") if dec == 0 else Decimal("1." + "0" * dec)
    s = str(Decimal(str(val)).quantize(q, rounding=ROUND_HALF_UP))
    return s.replace(".", ",") if lang == "es" else s


def setup_rc(theme: dict[str, str]) -> None:
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Fira Sans", "DejaVu Sans", "sans-serif"],
            "axes.facecolor": theme["surface"],
            "figure.facecolor": theme["canvas"],
            "text.color": theme["ink"],
            "axes.labelcolor": theme["ink"],
            "xtick.color": theme["muted"],
            "ytick.color": theme["muted"],
            "axes.edgecolor": theme["grid"],
            "grid.color": theme["grid"],
            "svg.fonttype": "none",
        }
    )


def render_d2_variants() -> list[dict[str, Any]]:
    """Renderiza 8 SVGs desde las 4 fuentes .d2 canonicas (ES/EN x desktop/mobile x light/dark), anota y valida."""
    d2_meta = {
        "es": (
            "Árbol de decisión: cuándo reemplazar un LLM clásico por una alternativa local",
            "Diagrama de flujo con tres filtros sucesivos: regla exacta en código (0 ms), clasificador de frases sin comprimir (52 ms), mini-LLM local en CPU (2 a 13 s) o LLM clásico y revisión humana.",
        ),
        "en": (
            "Decision tree: when to replace a classic LLM with a local alternative",
            "Flowchart with three successive filters: exact code rule (0 ms), uncompressed sentence classifier (52 ms), local mini-LLM on CPU (2 to 13 s), or a classic LLM and human review.",
        ),
    }

    entries: list[dict[str, Any]] = []
    for lang in ("es", "en"):
        title, desc = d2_meta[lang]
        for surface, suffix in (("desktop", ""), ("mobile", "-mobile")):
            src = FIG_DIR / f"fig1-arbol-alternativas-{lang}{suffix}.d2"
            if not src.is_file():
                raise FileNotFoundError(f"Falta fuente D2 canonica: {src}")
            generated_for_src: list[Path] = []
            for mode in ("light", "dark"):
                out_svg = FIG_DIR / f"fig1-arbol-alternativas-{lang}-{mode}-{surface}.svg"
                cmd = [
                    "python3",
                    str(RENDER_EDITORIAL_D2),
                    str(src),
                    "--output",
                    str(out_svg),
                    "--mode",
                    mode,
                    "--layout",
                    "elk",
                    "--pad",
                    "20",
                    "--between-layers",
                    "26",
                    "--edge-between-layers",
                    "14",
                    "--title",
                    title,
                    "--description",
                    desc,
                ]
                subprocess.run(cmd, check=True, capture_output=True, text=True)
                generated_for_src.append(out_svg)
                entries.append(
                    {
                        "path": out_svg.name,
                        "bytes": out_svg.stat().st_size,
                        "sha256": sha256_file(out_svg),
                    }
                )

            val_cmd = ["python3", str(VALIDATE_D2), "--source", str(src)]
            for svg_p in generated_for_src:
                val_cmd.extend(["--svg", str(svg_p)])
            subprocess.run(val_cmd, check=True, capture_output=True, text=True)

    return entries


def build_fig2(data: dict[str, Any], lang: str, mode: str, out_path: Path) -> None:
    """Fig 2 (Cucharada 1): Clasificador de milisegundos vs mini-LLM en reglas (n=200) y frases externas XNLI-es (n=150)."""
    t = THEMES[mode]
    setup_rc(t)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.8), dpi=120, gridspec_kw={"width_ratios": [1.18, 1.0]})
    fig.subplots_adjust(left=0.075, right=0.965, top=0.77, bottom=0.17, wspace=0.38)

    title = (
        "El clasificador rápido gana en frases directas (88,7 %), pero pierde en reglas compuestas"
        if lang == "es"
        else "The fast classifier wins on direct statements (88.7%), yet loses on compound rules"
    )
    subtitle = (
        "Dos pruebas con denominadores separados. Quitar compresión y pasar de preguntas a afirmaciones sube mDeBERTa +37 puntos."
        if lang == "es"
        else "Separate denominators. Removing compression and turning questions into statements lifts mDeBERTa +37 points."
    )
    fig.text(0.055, 0.925, title, fontsize=14.4, fontweight="bold", color=t["ink"])
    fig.text(0.055, 0.865, subtitle, fontsize=10.5, color=t["muted"])

    f4 = data["f4"]["models"]
    e2 = data["e2"]["models"]
    p1 = data["p1"]["models"]
    p2 = data["p2"]["models"]
    p4 = data["p4"]["models"]

    pts = [
        ("mDeBERTa comprimido\n(con preguntas)" if lang == "es" else "Compressed mDeBERTa\n(with questions)", p1["mdeberta-v3-int8"]["orig_question_test_200"]["warm_p50_s"], p1["mdeberta-v3-int8"]["orig_question_test_200"]["three_way_accuracy"] * 100, "^", t["slate"], (10, 2)),
        ("mDeBERTa sin comprimir\n(afirmaciones)" if lang == "es" else "Uncompressed mDeBERTa\n(statements)", p1["mdeberta-v3-fp32"]["qa2d_test_200"]["warm_p50_s"], p1["mdeberta-v3-fp32"]["qa2d_test_200"]["three_way_accuracy"] * 100, "^", t["rose"], (10, 4)),
        ("gemma4 casilla" if lang == "es" else "gemma4 checkbox", f4["gemma4:e2b"]["warm_p50_s"], f4["gemma4:e2b"]["three_way_accuracy"] * 100, "o", t["teal"], (-94, -14)),
        ("phi4-mini casilla" if lang == "es" else "phi4-mini checkbox", f4["phi4-mini:latest"]["warm_p50_s"], f4["phi4-mini:latest"]["three_way_accuracy"] * 100, "o", t["green"], (-98, 12)),
        ("gemma4 razón+veredicto" if lang == "es" else "gemma4 reason+verdict", p2["gemma4:e2b"]["hybrid_reason_first_test200"]["warm_p50_s"], p2["gemma4:e2b"]["hybrid_reason_first_test200"]["three_way_accuracy"] * 100, "D", t["amber"], (-42, -26)),
        ("phi4-mini prosa abierta" if lang == "es" else "phi4-mini open prose", e2["phi4-mini:latest"]["open_steelman_200"]["warm_p50_s"], e2["phi4-mini:latest"]["open_steelman_200"]["three_way_accuracy"] * 100, "s", t["violet"], (-114, -18)),
    ]
    ax1.set_xscale("log")
    ax1.set_xlim(0.02, 28)
    ax1.set_ylim(22, 105)
    ax1.grid(True, linestyle="--", alpha=0.45, linewidth=0.8)

    y_low = p1["mdeberta-v3-int8"]["orig_question_test_200"]["three_way_accuracy"] * 100
    y_hi = p1["mdeberta-v3-fp32"]["qa2d_test_200"]["three_way_accuracy"] * 100
    x_low = p1["mdeberta-v3-int8"]["orig_question_test_200"]["warm_p50_s"]
    x_hi = p1["mdeberta-v3-fp32"]["qa2d_test_200"]["warm_p50_s"]
    ax1.annotate(
        "",
        xy=(x_hi, y_hi - 3.0),
        xytext=(x_low, y_low + 3.0),
        arrowprops={"arrowstyle": "->", "color": t["rose"], "lw": 2.0, "ls": "--"},
    )
    ax1.text(0.068, 48.5, "+37 pp", fontsize=10.5, fontweight="bold", color=t["rose"])

    for label, x, y, mk, col, (dx, dy) in pts:
        ax1.scatter([x], [y], s=125, marker=mk, color=col, edgecolors=t["canvas"], linewidths=1.3, zorder=5)
        ax1.annotate(
            f"{label}\n{fmt_num(y, 1, lang)}%",
            (x, y),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=8.9,
            fontweight="semibold",
            color=t["ink"],
            ha="left",
            va="center",
        )
    ax1.set_title("A. Reglas compuestas en español (n=200)" if lang == "es" else "A. Compound Spanish rules (n=200)", fontsize=11.4, fontweight="bold", pad=10)
    ax1.set_xlabel("Mediana por consulta en CPU — escala log (s)" if lang == "es" else "Median CPU time per query — log scale (s)", fontsize=9.8)
    ax1.set_ylabel("Acierto en 3 clases: Sí / No / Indefinido (%)" if lang == "es" else "3-class accuracy: Yes / No / Indefinite (%)", fontsize=9.8)
    ax1.tick_params(labelsize=9.2)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel B: 5 barras clave en XNLI-es (sin ruido visual)
    xnli_rows = [
        ("mDeBERTa sin comprimir\n(52 ms)" if lang == "es" else "Uncompressed mDeBERTa\n(52 ms)", p1["mdeberta-v3-fp32"]["xnli_es_150"]["three_way_accuracy"] * 100, p1["mdeberta-v3-fp32"]["xnli_es_150"]["false_positive_triggers"], t["rose"]),
        ("phi4-mini casilla\n(2,2 s)" if lang == "es" else "phi4-mini checkbox\n(2.2 s)", p4["phi4-mini:latest"]["closed"]["xnli_es_150"]["three_way_accuracy"] * 100, p4["phi4-mini:latest"]["closed"]["xnli_es_150"]["false_positive_triggers"], t["green"]),
        ("mDeBERTa comprimido\n(37 ms)" if lang == "es" else "Compressed mDeBERTa\n(37 ms)", p1["mdeberta-v3-int8"]["xnli_es_150"]["three_way_accuracy"] * 100, p1["mdeberta-v3-int8"]["xnli_es_150"]["false_positive_triggers"], t["slate"]),
        ("gemma4 razón+veredicto\n(4,9 s)" if lang == "es" else "gemma4 reason+verdict\n(4.9 s)", p4["gemma4:e2b"]["hybrid"]["xnli_es_150"]["three_way_accuracy"] * 100, p4["gemma4:e2b"]["hybrid"]["xnli_es_150"]["false_positive_triggers"], t["amber"]),
        ("gemma4 casilla\n(1,5 s)" if lang == "es" else "gemma4 checkbox\n(1.5 s)", p4["gemma4:e2b"]["closed"]["xnli_es_150"]["three_way_accuracy"] * 100, p4["gemma4:e2b"]["closed"]["xnli_es_150"]["false_positive_triggers"], t["teal"]),
    ]
    xnli_rows = list(reversed(xnli_rows))
    y_pos = np.arange(len(xnli_rows))
    ax2.barh(y_pos, [r[1] for r in xnli_rows], color=[r[3] for r in xnli_rows], height=0.58, edgecolor=t["canvas"], linewidth=1.0)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels([r[0] for r in xnli_rows], fontsize=9.4, color=t["ink"])
    ax2.set_xlim(0, 118)
    ax2.grid(True, axis="x", linestyle="--", alpha=0.45, linewidth=0.8)
    for idx, (_, val, fp, _) in enumerate(xnli_rows):
        ax2.text(val + 1.8, idx, f"{fmt_num(val, 1, lang)}% ({fp} FP)", va="center", fontsize=9.4, fontweight="semibold", color=t["ink"])
    ax2.set_title("B. Frases directas externas XNLI-es (n=150)" if lang == "es" else "B. External direct statements XNLI-es (n=150)", fontsize=11.4, fontweight="bold", pad=10)
    ax2.set_xlabel("Acierto en 3 clases (%)" if lang == "es" else "3-class accuracy (%)", fontsize=9.8)
    ax2.tick_params(axis="x", labelsize=9.2)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    caption = (
        "Fuente: recibos F4, E2, P1, P2 y P4 en portátil sin GPU. Panel A: triángulo = clasificador NLI · círculo = casilla · rombo = razón+veredicto · cuadrado = prosa."
        if lang == "es"
        else "Source: receipts F4, E2, P1, P2, and P4 on a CPU-only laptop. Panel A: triangle = NLI · circle = checkbox · diamond = reason+verdict · square = open prose."
    )
    fig.text(0.055, 0.028, caption, fontsize=8.8, color=t["muted"])
    fig.savefig(out_path, format="svg")
    plt.close(fig)


def build_fig3(data: dict[str, Any], lang: str, mode: str, out_path: Path) -> None:
    """Fig 3 (Cucharada 2): Casilla muda vs razon+veredicto vs orden inverso vs texto libre (n=80 y n=16)."""
    t = THEMES[mode]
    setup_rc(t)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.7), dpi=120, gridspec_kw={"width_ratios": [1.14, 1.0]})
    fig.subplots_adjust(left=0.145, right=0.965, top=0.77, bottom=0.17, wspace=0.40)

    title = (
        "Pedir la razón antes del veredicto rescata 87,5 % del detalle útil sin romper scripts"
        if lang == "es"
        else "Asking for the reason before the verdict rescues 87.5% of useful detail without breaking scripts"
    )
    subtitle = (
        "Izquierda: acierto en 80 casos inéditos (invertir el orden en gemma4 pierde 16,3 puntos). Derecha: detalles útiles en 16 diagnósticos."
        if lang == "es"
        else "Left: accuracy on 80 unseen cases (reversing key order on gemma4 loses 16.3 points). Right: useful details kept across 16 diagnostics."
    )
    fig.text(0.05, 0.925, title, fontsize=14.4, fontweight="bold", color=t["ink"])
    fig.text(0.05, 0.865, subtitle, fontsize=10.4, color=t["muted"])

    e1b = data["e1b"]["results"]
    p2 = data["p2"]["models"]

    formats = [
        ("Casilla muda\n{verdict}" if lang == "es" else "Mute checkbox\n{verdict}", e1b["phi4-mini:latest:closed"]["three_way_accuracy"] * 100, e1b["gemma4:e2b:closed"]["three_way_accuracy"] * 100),
        ("Razón → veredicto\n{reason, verdict}" if lang == "es" else "Reason → verdict\n{reason, verdict}", p2["phi4-mini:latest"]["hybrid_reason_first_holdout80"]["three_way_accuracy"] * 100, p2["gemma4:e2b"]["hybrid_reason_first_holdout80"]["three_way_accuracy"] * 100),
        ("Orden inverso\n{verdict, reason}" if lang == "es" else "Reversed order\n{verdict, reason}", p2["phi4-mini:latest"]["hybrid_verdict_first_holdout80"]["three_way_accuracy"] * 100, p2["gemma4:e2b"]["hybrid_verdict_first_holdout80"]["three_way_accuracy"] * 100),
        ("Prosa abierta\nsin molde" if lang == "es" else "Free-form\nopen prose", e1b["phi4-mini:latest:open_naive"]["three_way_accuracy"] * 100, e1b["gemma4:e2b:open_naive"]["three_way_accuracy"] * 100),
    ]
    formats = list(reversed(formats))
    y = np.arange(len(formats))
    h = 0.35
    ax1.barh(y + h / 2, [r[1] for r in formats], height=h, color=t["green"], label="phi4-mini")
    ax1.barh(y - h / 2, [r[2] for r in formats], height=h, color=t["teal"], label="gemma4:e2b")
    for i, (_, vp, vg) in enumerate(formats):
        ax1.text(vp + 1.5, y[i] + h / 2, f"{fmt_num(vp, 1, lang)}%", va="center", fontsize=9.2, fontweight="semibold", color=t["ink"])
        ax1.text(vg + 1.5, y[i] - h / 2, f"{fmt_num(vg, 1, lang)}%", va="center", fontsize=9.2, fontweight="semibold", color=t["ink"])

    # Destacar visualmente la caida de -16.3 pp en gemma4 sin cruzar la barra de phi4-mini
    ax1.annotate(
        "-16,3 pp" if lang == "es" else "-16.3 pp",
        xy=(87.5, 1 - h / 2),
        xytext=(100.0, 1 - h / 2),
        va="center",
        fontsize=9.4,
        fontweight="bold",
        color=t["rose"],
        arrowprops={"arrowstyle": "->", "color": t["rose"], "lw": 1.6},
    )

    ax1.set_yticks(y)
    ax1.set_yticklabels([r[0] for r in formats], fontsize=9.5, color=t["ink"])
    ax1.set_xlim(0, 122)
    ax1.grid(True, axis="x", linestyle="--", alpha=0.45, linewidth=0.8)
    ax1.legend(loc="lower right", frameon=True, facecolor=t["surface"], edgecolor=t["grid"], fontsize=9.4)
    ax1.set_title("A. Examen inédito según formato (n=80)" if lang == "es" else "A. Unseen test by output format (n=80)", fontsize=11.4, fontweight="bold", pad=10)
    ax1.set_xlabel("Acierto en 3 clases (%)" if lang == "es" else "3-class accuracy (%)", fontsize=9.8)
    ax1.tick_params(axis="x", labelsize=9.2)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    e3_open = data["e3"]["summary"]
    e3_gem = p2["gemma4:e2b"]["hybrid_reason_first_e3"]
    e3_phi = p2["phi4-mini:latest"]["hybrid_reason_first_e3"]

    e3_bars = [
        ("Casilla muda\n(phi4-mini)" if lang == "es" else "Mute checkbox\n(phi4-mini)", e3_open["closed_attribute_recall"] * 100, t["rose"], "100% JSON"),
        ("Razón + veredicto\n(phi4-mini)" if lang == "es" else "Reason + verdict\n(phi4-mini)", e3_phi["attribute_recall"] * 100, t["amber"], "100% JSON"),
        ("Razón + veredicto\n(gemma4:e2b)" if lang == "es" else "Reason + verdict\n(gemma4:e2b)", e3_gem["attribute_recall"] * 100, t["teal"], "100% JSON"),
        ("Prosa abierta\n(phi4-mini)" if lang == "es" else "Open prose\n(phi4-mini)", e3_open["open_attribute_recall"] * 100, t["violet"], "texto libre" if lang == "es" else "free text"),
    ]
    y2 = np.arange(len(e3_bars))
    ax2.barh(y2, [r[1] for r in e3_bars], height=0.56, color=[r[2] for r in e3_bars], edgecolor=t["canvas"], linewidth=1.0)
    for i, (_, val, _, note) in enumerate(e3_bars):
        ax2.text(val + 1.8, i, f"{fmt_num(val, 1, lang)}% ({note})", va="center", fontsize=9.2, fontweight="semibold", color=t["ink"])
    ax2.set_yticks(y2)
    ax2.set_yticklabels([r[0] for r in e3_bars], fontsize=9.4, color=t["ink"])
    ax2.set_xlim(0, 128)
    ax2.grid(True, axis="x", linestyle="--", alpha=0.45, linewidth=0.8)
    ax2.set_title("B. Detalles útiles rescatados (n=16 casos)" if lang == "es" else "B. Actionable details kept (n=16 cases)", fontsize=11.4, fontweight="bold", pad=10)
    ax2.set_xlabel("Detalles concretos conservados (% de 40)" if lang == "es" else "Actionable details retained (% of 40)", fontsize=9.8)
    ax2.tick_params(axis="x", labelsize=9.2)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    caption = (
        "Fuente: recibos E1b, E3 y P2. En gemma4:e2b, razonar antes de votar logra 88,8 % (0 FP) en holdout y rescata 35/40 detalles con 100 % JSON válido."
        if lang == "es"
        else "Source: receipts E1b, E3, and P2. On gemma4:e2b, reasoning before voting hits 88.8% (0 FP) on holdout and keeps 35/40 details with 100% valid JSON."
    )
    fig.text(0.05, 0.028, caption, fontsize=8.8, color=t["muted"])
    fig.savefig(out_path, format="svg")
    plt.close(fig)


def build_fig4(data: dict[str, Any], lang: str, mode: str, out_path: Path) -> None:
    """Fig 4 consolidada (Cucharada 3): Panel A = 60 documentos largos + 30 parejas cambio minimo; Panel B = Beneficio Neto (DCA 10% prev)."""
    t = THEMES[mode]
    setup_rc(t)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.8, 6.2), dpi=120, gridspec_kw={"width_ratios": [1.12, 1.05]})
    fig.subplots_adjust(left=0.165, right=0.965, top=0.73, bottom=0.18, wspace=0.33)

    title = (
        "Documentos largos (1–2 páginas) y cuándo el filtro local genera beneficio neto real"
        if lang == "es"
        else "Long documents (1–2 pages) and when a local filter creates real net value"
    )
    subtitle = (
        "Izquierda: acierto por terreno y cambios mínimos. Derecha: beneficio neto cuando solo 10 % debe aprobarse (por debajo de 0 conviene revisar todo)."
        if lang == "es"
        else "Left: accuracy by task and minimal flips. Right: net benefit when only 10% should pass (below 0, reviewing everything is better)."
    )
    fig.text(0.045, 0.925, title, fontsize=14.4, fontweight="bold", color=t["ink"])
    fig.text(0.045, 0.865, subtitle, fontsize=10.2, color=t["muted"])

    p4 = data["p4"]["models"]
    phi_cl = p4["phi4-mini:latest"]["closed"]["real_long_60"]
    gem_hy = p4["gemma4:e2b"]["hybrid"]["real_long_60"]

    dom_rows = [
        ("Reglas de software (n=20)" if lang == "es" else "Software rules (n=20)", phi_cl["by_domain"]["penta_agent"]["three_way_accuracy"] * 100, gem_hy["by_domain"]["penta_agent"]["three_way_accuracy"] * 100),
        ("Contratos / políticas (n=20)" if lang == "es" else "Contracts / policies (n=20)", phi_cl["by_domain"]["general_reader"]["three_way_accuracy"] * 100, gem_hy["by_domain"]["general_reader"]["three_way_accuracy"] * 100),
        ("Texto ↔ tabla causal (n=10)" if lang == "es" else "Causal prose ↔ table (n=10)", phi_cl["by_causal_subtask"]["prose_table_consistency"]["three_way_accuracy"] * 100, gem_hy["by_causal_subtask"]["prose_table_consistency"]["three_way_accuracy"] * 100),
        ("Afirmaciones causales (n=10)" if lang == "es" else "Causal claims (n=10)", phi_cl["by_causal_subtask"]["claim_audit"]["three_way_accuracy"] * 100, gem_hy["by_causal_subtask"]["claim_audit"]["three_way_accuracy"] * 100),
        ("Dato ausente (n=14)" if lang == "es" else "Missing fact (n=14)", phi_cl["by_evidence_position"]["absent"]["three_way_accuracy"] * 100, gem_hy["by_evidence_position"]["absent"]["three_way_accuracy"] * 100),
        ("Cambio mínimo Sí↔No (30 par.)" if lang == "es" else "Minimal flip Yes↔No (30 pairs)", p4["phi4-mini:latest"]["closed"]["dir_pairs_30"]["pairwise_flip_consistency"] * 100, p4["gemma4:e2b"]["hybrid"]["dir_pairs_30"]["pairwise_flip_consistency"] * 100),
    ]
    dom_rows = list(reversed(dom_rows))
    y = np.arange(len(dom_rows))
    h = 0.35
    ax1.barh(y + h / 2, [r[1] for r in dom_rows], height=h, color=t["green"], label="phi4-mini casilla (39,6 s)" if lang == "es" else "phi4-mini checkbox (39.6 s)")
    ax1.barh(y - h / 2, [r[2] for r in dom_rows], height=h, color=t["teal"], label="gemma4 razón+veredicto (13,3 s, 0 FP)" if lang == "es" else "gemma4 reason+verdict (13.3 s, 0 FP)")
    for i, (_, vp, vg) in enumerate(dom_rows):
        ax1.text(vp + 1.4, y[i] + h / 2, f"{fmt_num(vp, 0, lang)}%", va="center", fontsize=8.9, fontweight="semibold", color=t["ink"])
        ax1.text(vg + 1.4, y[i] - h / 2, f"{fmt_num(vg, 0, lang)}%", va="center", fontsize=8.9, fontweight="semibold", color=t["ink"])
    ax1.set_yticks(y)
    ax1.set_yticklabels([r[0] for r in dom_rows], fontsize=9.2, color=t["ink"])
    ax1.set_xlim(0, 114)
    ax1.grid(True, axis="x", linestyle="--", alpha=0.45, linewidth=0.8)
    ax1.legend(loc="lower left", bbox_to_anchor=(0.0, 1.01), ncol=2, frameon=True, facecolor=t["surface"], edgecolor=t["grid"], fontsize=8.3)
    ax1.set_title("A. Documentos de 1–2 páginas y cambios mínimos" if lang == "es" else "A. 1–2 page documents and minimal flips", fontsize=11.3, fontweight="bold", pad=28)
    ax1.set_xlabel("Acierto o inversión exacta (%)" if lang == "es" else "Accuracy or exact reversal (%)", fontsize=9.8)
    ax1.tick_params(axis="x", labelsize=9.2)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel B: Curvas de Beneficio Neto (DCA, prevalencia 10%)
    p3 = data["p3"]
    dca = p3["decision_curve_analysis"]
    ratios = np.linspace(1.0, 25.0, 97)
    pi = 0.10

    def _nb_curve(tpr: float, fpr: float) -> np.ndarray:
        return (pi * tpr) - ((1.0 - pi) * fpr * (ratios - 1.0)) - 0.02

    r_gem = dca["gemma4_hybrid_long60"]["rates_raw"]
    r_phi_raw = dca["phi4_closed_long60"]["rates_raw"]
    r_phi_t90 = dca["phi4_closed_long60"]["rates_tau_0.90"]
    r_nli = dca["mdeberta_fp32_qa2d_test200"]["rates_raw"]

    ax2.axhline(0.0, color=t["slate"], linestyle="--", linewidth=1.5, label="Revisar todo (beneficio = 0)" if lang == "es" else "Review all (benefit = 0)")
    ax2.plot(ratios, _nb_curve(r_gem["tpr"], r_gem["fpr"]), color=t["teal"], linewidth=2.6, label="gemma4 razón+veredicto (0 FP)" if lang == "es" else "gemma4 reason+verdict (0 FP)")
    ax2.plot(ratios, _nb_curve(r_phi_t90["tpr"], r_phi_t90["fpr"]), color=t["green"], linewidth=2.5, linestyle="-.", label="phi4 + seguridad ≥ 90 % (30/30, 0 FP)" if lang == "es" else "phi4 + ≥ 90% conf. (30/30, 0 FP)")
    ax2.plot(ratios, _nb_curve(r_phi_raw["tpr"], r_phi_raw["fpr"]), color=t["amber"], linewidth=2.2, label="phi4 sin umbral (1 FP, cae en 4,2x)" if lang == "es" else "phi4 raw (1 FP, turns <0 at 4.2x)")
    ax2.plot(ratios, np.clip(_nb_curve(r_nli["tpr"], r_nli["fpr"]), -0.40, 0.15), color=t["rose"], linewidth=2.0, linestyle=":", label="mDeBERTa en reglas (24 FP, cae en 1,4x)" if lang == "es" else "mDeBERTa on rules (24 FP, <0 at 1.4x)")

    ax2.set_xlim(1, 25)
    ax2.set_ylim(-0.34, 0.125)
    ax2.grid(True, linestyle="--", alpha=0.45, linewidth=0.8)
    ax2.fill_between(ratios, -0.34, 0.0, color=t["rose"], alpha=0.07)
    ax2.text(13.2, -0.055, "Peor que revisar todo" if lang == "es" else "Worse than reviewing all", fontsize=9.4, color=t["rose"], fontweight="bold")
    ax2.legend(loc="lower left", bbox_to_anchor=(0.14, 0.02), frameon=True, facecolor=t["surface"], edgecolor=t["grid"], fontsize=8.2)
    ax2.set_title("B. Beneficio neto según costo del error (10 % conformes)" if lang == "es" else "B. Net benefit by error cost (10% pass rate)", fontsize=11.3, fontweight="bold", pad=28)
    ax2.set_xlabel("Cuántas veces duele más una falsa aprobación que revisar" if lang == "es" else "How many times worse a false approval hurts vs. review", fontsize=9.5)
    ax2.set_ylabel("Beneficio neto (Vickers y Elkin)" if lang == "es" else "Net benefit (Vickers & Elkin)", fontsize=9.8)
    ax2.tick_params(labelsize=9.2)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    caption = (
        "Fuente: recibos P3 y P4. phi4-mini sabe cuándo duda (AUROC 0,86; ≥90 % da 30/30 sin error); gemma4 es sobreconfiado (AUROC 0,54) pero logra 0 FP en largos."
        if lang == "es"
        else "Source: receipts P3 and P4. phi4-mini knows when it doubts (AUROC 0.86; ≥90% gives 30/30 error-free); gemma4 is overconfident (AUROC 0.54) yet logs 0 FP on long docs."
    )
    fig.text(0.045, 0.028, caption, fontsize=8.7, color=t["muted"])
    fig.savefig(out_path, format="svg")
    plt.close(fig)


def write_visual_manifest(fig_files: list[dict[str, Any]]) -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    manifest = {"files": fig_files}
    (FIG_DIR / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    hero_variants = [
        ("editorial-v2-hero", "hero", "hero-1600x900.webp", 1600, 900),
        ("editorial-v2-hero-mobile", "hero", "hero-mobile-800x450.webp", 800, 450),
        ("editorial-v2-teaser", "teaser", "teaser-1280x720.webp", 1280, 720),
        ("editorial-v2-teaser-mobile", "teaser", "teaser-mobile-640x360.webp", 640, 360),
        ("editorial-v2-og", "og", "og-1200x630.webp", 1200, 630),
    ]
    alt_hero_es = "Ilustración editorial nocturna de un escritorio de madera con un portátil delgado, una lámpara cálida y tres bandejas luminosas que clasifican tarjetas y expedientes localmente, mientras solo tres documentos violeta ascienden hacia las nubes tras la ventana."
    alt_hero_en = "Nocturnal editorial illustration of a wooden desk with a slim laptop, a warm lamp, and three luminous trays sorting cards and dossiers locally, while only three violet documents rise toward the night clouds outside the window."

    lines = [
        f"slug: {SLUG}",
        f"ref: {SLUG}",
        "posts:",
        f"- _posts/2026-11-30-{SLUG}.md",
        f"- _posts/2026-11-30-{SLUG}-en.md",
        "piezas:",
    ]
    for pid, rol, fname, w, h in hero_variants:
        p = HERO_DIR / fname
        lines.extend(
            [
                f"- id: {pid}",
                f"  rol: {rol}",
                f"  archivo: assets/images/heroes-v2/{SLUG}/{fname}",
                "  estado: publicable",
                "  origen: ia-integrada",
                f"  ancho: {w}",
                f"  alto: {h}",
                f"  bytes: {p.stat().st_size}",
                f"  sha256: {sha256_file(p)}",
                "  alt:",
                f"    es: \"{alt_hero_es}\"",
                f"    en: \"{alt_hero_en}\"",
                "  provenance:",
                "    status: generated_this_revision",
                f"    source_sha256: {HERO_SOURCE_SHA}",
                "    note:",
                "      es: \"Ilustración conceptual; no representa resultados experimentales medidos.\"",
                "      en: \"Conceptual illustration; it does not represent measured experimental results.\"",
                "    encoding: WebP quality=88; Lanczos; deterministic derivative",
                "    tool: \"Image Generator de Google mediante Antigravity\"",
                "    provider: Google",
                "    interface: Antigravity",
            ]
        )

    alt_map = {
        "fig1": (
            "Diagrama de flujo de decisión con tres filtros sucesivos para elegir entre código determinista (0 ms), clasificador de frases sin comprimir (52 ms), mini-LLM local en CPU (2 a 13 s) o un LLM clásico y revisión humana.",
            "Decision flowchart with three successive filters to choose between plain deterministic code (0 ms), an uncompressed sentence classifier (52 ms), a local mini-LLM on CPU (2 to 13 s), or a classic LLM and human review.",
        ),
        "fig2": (
            "Comparación de velocidad y acierto en CPU entre clasificadores rápidos de frases y mini-LLMs locales en 200 reglas compuestas (izquierda) y 150 frases externas de XNLI-es (derecha).",
            "CPU speed versus accuracy comparing fast sentence classifiers and local mini-LLMs across 200 compound rules (left) and 150 external XNLI-es statements (right).",
        ),
        "fig3": (
            "Comparación de formatos de salida (casilla muda, razón antes del veredicto, orden inverso y prosa abierta) en 80 casos inéditos y retención de detalles útiles en 16 diagnósticos.",
            "Comparison of output formats (mute checkbox, reason before verdict, reversed order, and open prose) on 80 unseen items alongside useful detail retention across 16 diagnostics.",
        ),
        "fig4": (
            "Desempeño en 60 documentos de 1 a 2 páginas y 30 parejas de cambio mínimo (izquierda) junto a curvas de beneficio neto según el costo de una falsa aprobación al 10 % de casos conformes (derecha).",
            "Performance on 60 one-to-two-page documents and 30 minimal-flip pairs (left) alongside Net Benefit curves across false-approval error costs at 10% pass rate (right).",
        ),
    }

    for entry in fig_files:
        fname = entry["path"]
        stem = Path(fname).stem
        prefix = stem.split("-")[0]
        alt_es, alt_en = alt_map[prefix]
        lines.extend(
            [
                f"- id: {stem}",
                "  rol: figura",
                f"  archivo: assets/images/{SLUG}/{fname}",
                "  estado: publicable",
                "  origen: codigo-propio",
                f"  bytes: {entry['bytes']}",
                f"  sha256: {entry['sha256']}",
                "  alt:",
                f"    es: \"{alt_es}\"",
                f"    en: \"{alt_en}\"",
            ]
        )

    VIS_YML.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    # Limpiar SVG de versiones anteriores antes de regenerar los 20 SVG consolidados (1 D2 + 3 datos)
    for pattern in (
        "fig1-frontera-arquitecturas-*.svg",
        "fig2-cerrada-vs-abierta-categorias-*.svg",
        "fig3-validez-real-y-dir-*.svg",
        "fig3-guia-practica-escenarios-*.svg",
        "fig4-utilidad-dca-y-calibracion-*.svg",
    ):
        for old_svg in FIG_DIR.glob(pattern):
            old_svg.unlink()

    fig_files = render_d2_variants()

    data = {
        "f4": json.loads((V3_RECEIPTS / "F4-local-test.json").read_text(encoding="utf-8")),
        "f5": json.loads((V3_RECEIPTS / "F5-external-diagnostics.json").read_text(encoding="utf-8")),
        "e1": json.loads((POST2_RECEIPTS / "E1-nli-onnx.json").read_text(encoding="utf-8")),
        "e2": json.loads((POST2_RECEIPTS / "E2-open-vs-closed.json").read_text(encoding="utf-8")),
        "e1b": json.loads((POST2_RECEIPTS / "E1b-holdout-confirm.json").read_text(encoding="utf-8")),
        "e3": json.loads((POST2_RECEIPTS / "E3-open-advantage.json").read_text(encoding="utf-8")),
        "p1": json.loads((RIGOR_RECEIPTS / "P1-nli-qa2d-fp32.json").read_text(encoding="utf-8")),
        "p2": json.loads((RIGOR_RECEIPTS / "P2-hybrid-reason-json.json").read_text(encoding="utf-8")),
        "p4": json.loads((RIGOR_RECEIPTS / "P4-real-and-dir.json").read_text(encoding="utf-8")),
        "p3": json.loads((RIGOR_RECEIPTS / "P3-dca-and-cascade.json").read_text(encoding="utf-8")),
    }
    specs = [
        ("fig2-clasificador-vs-minillm", build_fig2),
        ("fig3-formato-razon-veredicto", build_fig3),
        ("fig4-largos-y-beneficio-neto", build_fig4),
    ]
    for base, fn in specs:
        for lang in ("es", "en"):
            for mode in ("light", "dark"):
                fname = f"{base}-{lang}-{mode}.svg"
                out_p = FIG_DIR / fname
                fn(data, lang, mode, out_p)
                fig_files.append(
                    {
                        "path": fname,
                        "bytes": out_p.stat().st_size,
                        "sha256": sha256_file(out_p),
                    }
                )
    write_visual_manifest(fig_files)
    print(json.dumps({"generated_svgs": len(fig_files), "manifest": str(FIG_DIR / "manifest.json"), "visual_yml": str(VIS_YML)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
