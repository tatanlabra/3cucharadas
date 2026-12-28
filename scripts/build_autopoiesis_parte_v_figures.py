#!/usr/bin/env python3
"""Generate reproducible light/dark ES/EN SVG figures with explicit 95% CIs for Penta Agent Part V."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import numpy as np

BLOG_ROOT = Path("/home/ende/Descargas/programaciones/activos/3cucharadas")
STYLE_DIR = Path("/home/ende/.gemini/skills/3cucharadas-visualizacion-datos/assets/matplotlib")
OUT_DIR = BLOG_ROOT / "assets/images/multiagente-penta-agent-autopoiesis-parte-v"
OUT_DIR.mkdir(parents=True, exist_ok=True)

for font_dir in (BLOG_ROOT / "assets/fonts", Path("/usr/share/fonts")):
    if font_dir.is_dir():
        for fp in font_dir.rglob("FiraSans*.ttf"):
            try:
                fm.fontManager.addfont(str(fp))
            except Exception:
                pass

PALETTES = {
    "light": {
        "style": STYLE_DIR / "3cucharadas-light.mplstyle",
        "bg": "#faf7f0",
        "panel": "#fffdf8",
        "ink": "#1b2a3d",
        "muted": "#526176",
        "grid": "#dfd8cb",
        "base": "#8b98a9",
        "opt": "#176b7b",
        "good": "#24714f",
        "warn": "#c97b18",
        "accent": "#6755c4",
        "alert": "#a83b55",
    },
    "dark": {
        "style": STYLE_DIR / "3cucharadas-dark.mplstyle",
        "bg": "#141820",
        "panel": "#1b212d",
        "ink": "#f2f5f8",
        "muted": "#9aa6b8",
        "grid": "#2d3748",
        "base": "#7c8ba1",
        "opt": "#64d8e9",
        "good": "#6ed8a6",
        "warn": "#f1c75b",
        "accent": "#a79cff",
        "alert": "#f08ca3",
    },
}


def apply_theme(mode: str) -> dict[str, str]:
    p = PALETTES[mode]
    plt.rcdefaults()
    if p["style"].is_file():
        plt.style.use(str(p["style"]))
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Fira Sans", "DejaVu Sans", "Liberation Sans"],
        "figure.facecolor": p["bg"],
        "axes.facecolor": p["panel"],
        "axes.edgecolor": p["grid"],
        "axes.labelcolor": p["ink"],
        "xtick.color": p["muted"],
        "ytick.color": p["ink"],
        "text.color": p["ink"],
        "svg.fonttype": "path",
    })
    return p


def _fmt_num(val: float, decimals: int, lang: str) -> str:
    s = f"{val:.{decimals}f}"
    return s.replace(".", ",") if lang == "es" else s


def build_fig1(lang: str, mode: str) -> Path:
    """Layer 1 paired idle A/B with cluster-bootstrap 95% CIs + gold v5 95% CIs (bootstrap & Wilson)."""
    p = apply_theme(mode)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.8, 6.6), gridspec_kw={"width_ratios": [1.32, 1.0]})
    fig.subplots_adjust(left=0.16, right=0.96, top=0.81, bottom=0.18, wspace=0.38)

    # Real idle measurements (2026-12-27, load_avg 1.40-1.59, n=156 calls across 52 clusters):
    # Uncached (PENTA_AGENT_DISABLE_RAG_CACHE=1) vs Stat-revalidated cache (c18c021)
    base_vals = [90.3, 69.47, 30.28, 26.37]
    base_ci = [(88.7, 91.9), (68.62, 71.05), (29.83, 31.40), (26.19, 26.80)]
    opt_vals = [67.4, 50.05, 23.66, 2.40]
    opt_ci = [(64.2, 70.5), (46.79, 54.41), (21.38, 25.17), (2.33, 2.46)]

    # Gold v5 real measurements (n=47: 32 positive, 15 negative, 0 failed)
    g_vals = [1.0000, 0.9740, 0.8816, 0.8724, 0.2485]
    g_ci = [(0.7961, 1.0000), (0.9323, 1.0000), (0.8107, 0.9457), (0.7865, 0.9479), (0.2000, 0.3109)]

    if lang == "es":
        title = "Alternativa 0-cuota en Capa 1: latencia e incertidumbre con IC 95 %"
        subtitle = "Medición A/B en reposo real (carga 1,40–1,59 · n=156 llamadas en 52 consultas) · barras de error = IC 95 % por clúster"
        stages = [
            "Tiempo estable\n(media, n=155)",
            "Latencia total\n(mediana p50)",
            "Composición\n(mediana p50)",
            "Carga filas RAG\n(mediana p50)",
        ]
        lbl_base = "Sin caché (línea base)"
        lbl_opt = "Caché + revalidación stat"
        ax1_title = "A. Latencia en reposo con IC 95 % (ms, menor es mejor)"
        ax1_xlabel = "Milisegundos (escala desde 0)"
        ax2_title = "B. Calidad en gold v5 con IC 95 % (n=47, 0 fallos)"
        ax2_xlabel = "Puntaje normalizado (0 a 1) con barra IC 95 %"
        m_labels = [
            "Abstención neg.\n(n=15, Wilson)",
            "Recall@5\n(n=32)",
            "nDCG@5\n(n=32)",
            "MRR\n(n=32)",
            "Precision@5\n(n=32)",
        ]
        target_lbl = "Meta 100 ms"
        foot = (
            "Fuente: measure_recall_latency.py (cluster bootstrap por case_id, 4.000 réplicas) y evaluate_context_retrieval.py (2026-12-27).\n"
            "Control adicional bajo carga saturada (carga 12): sin caché 4.738 ms vs. con caché 5,56 ms. Abstención 15/15 usa Wilson 95 % [0,80; 1,00]."
        )
    else:
        title = "Zero-quota alternative in Layer 1: latency and quality with 95% CIs"
        subtitle = "Idle A/B benchmark (load 1.40–1.59 · n=156 calls across 52 queries) · error bars = case-clustered 95% CI"
        stages = [
            "Steady wall\n(mean, n=155)",
            "Total latency\n(median p50)",
            "Composition\n(median p50)",
            "RAG row load\n(median p50)",
        ]
        lbl_base = "Uncached (baseline)"
        lbl_opt = "Stat-revalidated cache"
        ax1_title = "A. Idle latency with 95% CIs (ms, lower is better)"
        ax1_xlabel = "Milliseconds (zero-based scale)"
        ax2_title = "B. Retrieval quality on gold v5 with 95% CIs (n=47, 0 fails)"
        ax2_xlabel = "Normalized score (0 to 1) with 95% CI bars"
        m_labels = [
            "Neg. abstention\n(n=15, Wilson)",
            "Recall@5\n(n=32)",
            "nDCG@5\n(n=32)",
            "MRR\n(n=32)",
            "Precision@5\n(n=32)",
        ]
        target_lbl = "100 ms target"
        foot = (
            "Source: measure_recall_latency.py (case-clustered bootstrap, 4,000 resamples) and evaluate_context_retrieval.py (2026-12-27).\n"
            "Saturated-host control (load 12): uncached 4,738 ms vs. cached 5.56 ms. 15/15 abstention reports 95% Wilson CI [0.80, 1.00]."
        )

    y = np.arange(len(stages))[::-1]
    h = 0.34
    base_err = np.array([[v - lo for v, (lo, _) in zip(base_vals, base_ci)], [hi - v for v, (_, hi) in zip(base_vals, base_ci)]])
    opt_err = np.array([[v - lo for v, (lo, _) in zip(opt_vals, opt_ci)], [hi - v for v, (_, hi) in zip(opt_vals, opt_ci)]])

    ax1.axvline(100.0, color=p["warn"], linestyle="--", linewidth=1.2, alpha=0.85, zorder=1)
    ax1.set_ylim(-0.55, 3.85)
    ax1.text(102.0, 3.70, target_lbl, color=p["warn"], fontsize=9, fontweight="bold", va="center")

    ax1.barh(y + h / 2, base_vals, height=h, color=p["base"], alpha=0.80, label=lbl_base, zorder=3)
    ax1.errorbar(base_vals, y + h / 2, xerr=base_err, fmt="none", ecolor=p["ink"], elinewidth=1.4, capsize=3, zorder=4)
    ax1.barh(y - h / 2, opt_vals, height=h, color=p["opt"], alpha=0.92, label=lbl_opt, zorder=3)
    ax1.errorbar(opt_vals, y - h / 2, xerr=opt_err, fmt="none", ecolor=p["ink"], elinewidth=1.4, capsize=3, zorder=4)

    ax1.set_yticks(y)
    ax1.set_yticklabels(stages, fontsize=9.3)
    ax1.set_xlim(0, 148)
    ax1.set_xlabel(ax1_xlabel, fontsize=9.4)
    ax1.set_title(ax1_title, fontsize=10.8, fontweight="bold", loc="left", pad=10)
    ax1.grid(axis="x", color=p["grid"], linestyle=":", linewidth=0.9, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    for yi, bv, (blo, bhi), ov, (olo, ohi) in zip(y, base_vals, base_ci, opt_vals, opt_ci):
        dec = 1
        b_lbl = f"{_fmt_num(bv, dec, lang)} [{_fmt_num(blo, dec, lang)}–{_fmt_num(bhi, dec, lang)}]"
        o_lbl = f"{_fmt_num(ov, dec, lang)} [{_fmt_num(olo, dec, lang)}–{_fmt_num(ohi, dec, lang)}]"
        if bv / max(ov, 0.01) >= 5:
            ratio_txt = f" ({_fmt_num(bv / ov, 1, lang)}×)"
        else:
            pct = (ov - bv) / bv * 100.0
            ratio_txt = f" ({pct:.0f} %)" if lang == "es" else f" ({pct:.0f}%)"
        ax1.text(
            bhi + 2.2,
            yi + h / 2,
            b_lbl,
            va="center",
            fontsize=8.1,
            color=p["muted"],
            bbox={"facecolor": p["panel"], "edgecolor": "none", "pad": 1.2, "alpha": 0.94},
            zorder=5,
        )
        ax1.text(
            ohi + 2.2,
            yi - h / 2,
            o_lbl + ratio_txt,
            va="center",
            fontsize=8.2,
            fontweight="bold",
            color=p["opt"],
            bbox={"facecolor": p["panel"], "edgecolor": "none", "pad": 1.2, "alpha": 0.94},
            zorder=5,
        )
    ax1.legend(frameon=False, loc="lower right", fontsize=8.8)

    # Panel B: dot-and-whisker 95% CIs on gold v5
    ym = np.arange(len(m_labels))[::-1]
    g_err = np.array([[v - lo for v, (lo, _) in zip(g_vals, g_ci)], [hi - v for v, (_, hi) in zip(g_vals, g_ci)]])
    ax2.barh(ym, g_vals, height=0.45, color=p["good"], alpha=0.22, zorder=2)
    ax2.errorbar(g_vals, ym, xerr=g_err, fmt="o", color=p["good"], ecolor=p["good"], elinewidth=2.1, capsize=4, markersize=6.5, zorder=4)
    ax2.set_yticks(ym)
    ax2.set_yticklabels(m_labels, fontsize=9.0)
    ax2.set_xlim(0, 1.38)
    if lang == "es":
        from matplotlib.ticker import FuncFormatter
        ax2.xaxis.set_major_formatter(FuncFormatter(lambda x, _pos: f"{x:.1f}".replace(".", ",")))
    ax2.set_xlabel(ax2_xlabel, fontsize=9.4)
    ax2.set_title(ax2_title, fontsize=10.8, fontweight="bold", loc="left", pad=10)
    ax2.grid(axis="x", color=p["grid"], linestyle=":", linewidth=0.9, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    for yi, mv, (mlo, mhi) in zip(ym, g_vals, g_ci):
        txt = f"{_fmt_num(mv, 2, lang)} [{_fmt_num(mlo, 2, lang)}–{_fmt_num(mhi, 2, lang)}]"
        ax2.text(mhi + 0.03, yi, txt, va="center", fontsize=8.3, fontweight="bold", color=p["good"])

    fig.suptitle(title, x=0.04, y=0.955, ha="left", fontsize=14.2, fontweight="bold", color=p["ink"])
    fig.text(0.04, 0.892, subtitle, ha="left", fontsize=9.7, color=p["muted"])
    fig.text(0.04, 0.03, foot, ha="left", fontsize=8.0, color=p["muted"])

    out = OUT_DIR / f"fig1-capa1-latencia-pareto-{lang}-{mode}.svg"
    fig.savefig(out, format="svg", facecolor=p["bg"])
    plt.close(fig)
    return out


def build_fig2(lang: str, mode: str) -> Path:
    """Layer 3 longitudinal speedup 95% CIs across 4 regimes vs 3x/2x gates + 3-family sequential audit."""
    p = apply_theme(mode)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.8, 6.6), gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.subplots_adjust(left=0.19, right=0.96, top=0.81, bottom=0.18, wspace=0.38)

    # Real paired regimes (n=10 queries, 10/10 exact parity, 10/10 Rust wins, sign test p=0.00195):
    # 1. Cold page-cache initial run (moderate load): 3.12x [2.64, 3.78] (12.75 s -> 3.71 s)
    # 2. Warm page-cache medium load (load 5.08): 2.01x [1.77, 2.27] (9.11 s -> 4.24 s)
    # 3. Warm page-cache idle host (load 1.40-1.59): 1.92x [1.78, 2.24] (5.97 s -> 2.79 s) -> triggers rollback_candidate (<2.0x)
    # 4. Saturated host (load 12, 9 R jobs + LLM): 1.88x [1.62, 2.15] (11.0 s -> 5.86 s)
    speedups = [3.12, 2.01, 1.92, 1.88]
    cis = [(2.64, 3.78), (1.77, 2.27), (1.78, 2.24), (1.62, 2.15)]
    cols_r = [p["opt"], p["warn"], p["alert"], p["muted"]]

    if lang == "es":
        title = "Migraciones bajo revisión en el tiempo (IC 95 %) y auditoría de tres familias"
        subtitle = "Izquierda: aceleración de Rust en Capa 3 (n=10, paridad 10/10) frente a metas 3× y 2× · Derecha: 68 fallos en código cerrados"
        ax1_title = "A. Aceleración mediana Rust vs. Python con IC 95 % (mayor es mejor)"
        ax1_xlabel = "Factor de aceleración mediana (×, escala desde 0)"
        regimes = [
            "Prueba 1 · disco frío\n(12,75 s → 3,71 s)",
            "Prueba 2 · carga media\ncarga 5,1 (9,11 → 4,24 s)",
            "Prueba 3 · reposo real\ncarga 1,5 (5,97 → 2,79 s)",
            "Prueba 4 · saturado\ncarga 12 (→ 5,86 s)",
        ]
        lbl_3x = "Meta adopción (3,0×)"
        lbl_2x = "Alerta revisión (2,0×)"
        ax2_title = "B. Fallos P0/P1 cerrados en código (auditoría secuencial)"
        ax2_xlabel = "Fallos en código reproducidos y cerrados"
        fams = [
            "OpenAI\nCodex MCP\n(17 rondas)",
            "Anthropic\nClaude\n(6 rondas)",
            "Google\nAgy Carbon\n(1 ronda)",
        ]
        fam_notes = [
            "53 P1 (14 base + 21 IC 95 %\n+ 18 DuckDB/telemetría)",
            "9 P1 (5 base/TTL +\n4 DuckDB/rotación)",
            "6 P0/P1 (anti-amnesia,\ncruce proyectos, enlaces)",
        ]
        foot = (
            "Fuente: bench_pareto_idle.py y autopoiesis_longitudinal.py (n=10 pareado, paridad 10/10, p=0,00195 en prueba de signos).\n"
            "En Prueba 3 el monitor marcó Capa 3 como rollback_candidate (< 2,0×). Panel B cuenta fallos en código (además de 9 P0 interceptados en diseño previo)."
        )
    else:
        title = "Migrations under ongoing review (95% CIs) and three-family hostile audit"
        subtitle = "Left: Layer 3 Rust speedup (n=10, 10/10 parity) against 3x and 2x gates · Right: 68 code bugs closed"
        ax1_title = "A. Median Rust vs. Python speedup with 95% CIs (higher is better)"
        ax1_xlabel = "Median speedup factor (x, zero-based scale)"
        regimes = [
            "Run 1 · cold disk cache\n(12.75 s → 3.71 s)",
            "Run 2 · medium load\nload 5.1 (9.11 → 4.24 s)",
            "Run 3 · idle warm cache\nload 1.5 (5.97 → 2.79 s)",
            "Run 4 · saturated host\nload 12 (→ 5.86 s)",
        ]
        lbl_3x = "Adoption bar (3.0x)"
        lbl_2x = "Review/rollback bar (2.0x)"
        ax2_title = "B. Real P0/P1 code defects closed in sequential review"
        ax2_xlabel = "Reproduced and closed high-severity code bugs"
        fams = [
            "OpenAI\nCodex MCP\n(17 rounds)",
            "Anthropic\nClaude\n(6 rounds)",
            "Google\nAgy Carbon\n(1 round)",
        ]
        fam_notes = [
            "53 P1 (14 core + 21 CI/watch\n+ 18 DuckDB/telemetry)",
            "9 P1 (5 core/TTL +\n4 DuckDB/rotation)",
            "6 P0/P1 (anti-amnesia,\nproject bleed, symlinks)",
        ]
        foot = (
            "Source: bench_pareto_idle.py and autopoiesis_longitudinal.py (n=10 paired, 10/10 exact parity, sign test p=0.00195).\n"
            "In Run 3 (idle warm cache) the monitor flagged Layer 3 as rollback_candidate (< 2.0x). Panel B counts code bugs (plus 9 pre-code design P0s)."
        )

    y = np.arange(len(regimes))[::-1]
    ax1.axvline(1.0, color=p["grid"], linestyle="-", linewidth=1.1, zorder=1)
    ax1.axvline(2.0, color=p["alert"], linestyle="--", linewidth=1.3, alpha=0.85, zorder=1)
    ax1.axvline(3.0, color=p["good"], linestyle="--", linewidth=1.3, alpha=0.85, zorder=1)
    ax1.set_ylim(-0.55, 3.85)
    ax1.text(2.04, 3.72, lbl_2x, color=p["alert"], fontsize=8.4, fontweight="bold", va="center")
    ax1.text(3.04, 3.48, lbl_3x, color=p["good"], fontsize=8.4, fontweight="bold", va="center")

    for yi, sp, (lo, hi), col in zip(y, speedups, cis, cols_r):
        ax1.errorbar(sp, yi, xerr=[[sp - lo], [hi - sp]], fmt="D", color=col, ecolor=col, elinewidth=2.3, capsize=5, markersize=7.5, zorder=4)
        txt = f"{_fmt_num(sp, 2, lang)}× [{_fmt_num(lo, 2, lang)}–{_fmt_num(hi, 2, lang)}]"
        ax1.text(
            hi + 0.12,
            yi,
            txt,
            va="center",
            fontsize=8.4,
            fontweight="bold",
            color=col,
            bbox={"facecolor": p["panel"], "edgecolor": "none", "pad": 1.4, "alpha": 0.92},
            zorder=5,
        )

    ax1.set_yticks(y)
    ax1.set_yticklabels(regimes, fontsize=8.8)
    ax1.set_xlim(0, 5.15)
    ax1.set_xlabel(ax1_xlabel, fontsize=9.4)
    ax1.set_title(ax1_title, fontsize=10.8, fontweight="bold", loc="left", pad=10)
    ax1.grid(axis="x", color=p["grid"], linestyle=":", linewidth=0.9, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    counts = [53, 9, 6]
    colors = [p["opt"], p["alert"], p["accent"]]
    yf = np.arange(len(fams))[::-1]
    ax2.barh(yf, counts, height=0.52, color=colors, alpha=0.92, zorder=3)
    ax2.set_yticks(yf)
    ax2.set_yticklabels(fams, fontsize=9.1)
    ax2.set_xlim(0, 98)
    ax2.set_xlabel(ax2_xlabel, fontsize=9.4)
    ax2.set_title(ax2_title, fontsize=10.8, fontweight="bold", loc="left", pad=10)
    ax2.grid(axis="x", color=p["grid"], linestyle=":", linewidth=0.9, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    for yi, c, note, col in zip(yf, counts, fam_notes, colors):
        ax2.text(c + 1.3, yi, note, va="center", fontsize=8.0, fontweight="bold", color=col)

    fig.suptitle(title, x=0.04, y=0.955, ha="left", fontsize=14.0, fontweight="bold", color=p["ink"])
    fig.text(0.04, 0.892, subtitle, ha="left", fontsize=9.6, color=p["muted"])
    fig.text(0.04, 0.03, foot, ha="left", fontsize=8.0, color=p["muted"])

    out = OUT_DIR / f"fig2-capa3-rust-y-tridente-{lang}-{mode}.svg"
    fig.savefig(out, format="svg", facecolor=p["bg"])
    plt.close(fig)
    return out


def main() -> None:
    generated = []
    for lang in ("es", "en"):
        for mode in ("light", "dark"):
            generated.append(str(build_fig1(lang, mode)))
            generated.append(str(build_fig2(lang, mode)))
    print(json.dumps({"generated": generated, "count": len(generated)}, indent=2))


if __name__ == "__main__":
    main()
