#!/usr/bin/env python3
"""Build the 5-slide Editorial Claro + Placa Oscura LinkedIn PDF carousel for
'Multiagentes en 3 cucharadas (parte V): autopoiesis bajo cuotas, memoria
trazable y migraciones a prueba' (ES-CL).

Editorial invariants:
  - Exactly 5 slides (4:5 vertical: 1080 x 1350 CSS px = 810 x 1012.5 pt)
  - Zero AI clickbait hooks: calm, scientific, didactic tone grounded in data
  - 100 % first-person singular (yo) + sober Chilean Spanish (una caché, etc.)
  - 100 % embedded 5-weight Fira Sans (400-800, zero fallback fonts), clickable UTM link
  - Automated gates: DOM layout (render.mjs), pdffonts, pdftotext -bbox, /Annots,
    verbatim source-number audit against the canonical ES draft, and 960px PNG export
"""
from __future__ import annotations

import hashlib
import html
import json
import os
import re
import subprocess
import unicodedata
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

from pypdf import PdfReader, PdfWriter

REPO = Path(__file__).resolve().parents[5]
PKG_DIR = REPO / "difusion/paquetes/multiagente-penta-agent-autopoiesis-parte-v"
LINKEDIN_DIR = PKG_DIR / "linkedin"
ASSETS_DIR = LINKEDIN_DIR / "assets"
OUT_DIR = LINKEDIN_DIR / "out"
POST_PATH = REPO / "_posts/2026-12-27-multiagente-penta-agent-autopoiesis-parte-v.md"
RENDER_MJS = REPO / "scripts/linkedin_native/render.mjs"

ARTICLE_URL = (
    "https://3cucharadas.cl/ia/productividad/desarrollo/"
    "multiagente-penta-agent-autopoiesis-parte-v/"
    "?utm_source=linkedin&utm_medium=carousel&utm_campaign=autopoiesis_parte_v"
)

VERIFIED_SOURCE_QUOTES = [
    "483 propuestas idénticas seguidas",
    "3.702",
    "7,64 gigabytes",
    "573 fuentes monitoreadas",
    "90,3",
    "88,7–91,9",
    "67,4",
    "64,2–70,5",
    "26,4",
    "2,4",
    "11× más rápida",
    "0,97",
    "0,80 a 1,00",
    "3,12×",
    "2,64–3,78",
    "1,92×",
    "1,78–2,24",
    "p = 0,00195",
    "2,91 s",
    "rollback_candidate",
    "183.157 filas",
    "3,3 a 3,8 segundos",
    "68 fallos P0/P1",
    "4 de enero de 2027",
]


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def norm(s: str) -> str:
    return "".join(
        unicodedata.normalize("NFKC", s)
        .replace("−", "-")
        .replace("–", "-")
        .replace("\u00ad", "")
        .split()
    )


def build_layer1_svg() -> str:
    """Slide 02 — Paired Layer 1 latency comparison with 95% CI error bars (932 x 430)."""
    groups = [
        (
            "Tiempo estable (media, n=155)",
            (90.3, 88.7, 91.9, "90,3 [88,7–91,9] ms"),
            (67.4, 64.2, 70.5, "67,4 [64,2–70,5] ms (−25 %)"),
        ),
        (
            "Latencia total (mediana p50)",
            (69.5, 68.6, 71.0, "69,5 [68,6–71,0] ms"),
            (50.0, 46.8, 54.4, "50,0 [46,8–54,4] ms (−28 %)"),
        ),
        (
            "Carga de filas RAG (mediana p50)",
            (26.4, 26.2, 26.8, "26,4 [26,2–26,8] ms"),
            (2.4, 2.3, 2.5, "2,4 [2,3–2,5] ms (11× más rápida)"),
        ),
    ]
    bar_x = 16.0
    max_w = 572.0
    max_v = 110.0
    top_y = 50.0
    grp_h = 108.0

    def x_pos(val: float) -> float:
        return bar_x + (val / max_v) * max_w

    parts = [
        '<svg viewBox="0 0 932 430" xmlns="http://www.w3.org/2000/svg" '
        'role="img" aria-label="Comparación de latencia en Capa 1 sin caché frente a caché con revalidación stat, con intervalos de confianza al 95 por ciento">'
    ]
    # Legend row
    parts.append('<rect x="16" y="8" width="22" height="14" rx="3" fill="#9AA5B1" />')
    parts.append('<text x="46" y="21" font-family="Fira" font-size="16" font-weight="600" fill="#3E4C5C">Sin caché (línea base)</text>')
    parts.append('<rect x="268" y="8" width="22" height="14" rx="3" fill="#176B7B" />')
    parts.append('<text x="298" y="21" font-family="Fira" font-size="16" font-weight="700" fill="#143C47">Caché Python + revalidación stat (sin TTL fijo entre consultas)</text>')

    grid_top = 36.0
    grid_bot = top_y + len(groups) * grp_h - 6.0
    for tick in (0, 25, 50, 75, 100):
        tx = x_pos(tick)
        parts.append(
            f'<line x1="{tx:.1f}" y1="{grid_top:.1f}" x2="{tx:.1f}" y2="{grid_bot:.1f}" stroke="#DDD6C7" stroke-width="1" />'
        )
        parts.append(
            f'<text x="{tx:.1f}" y="{grid_bot + 24:.1f}" text-anchor="middle" font-family="Fira" font-size="15.5" font-weight="600" fill="#5E6B7A">{tick} ms</text>'
        )

    # Meta 100 ms reference line
    x100 = x_pos(100.0)
    parts.append(
        f'<line x1="{x100:.1f}" y1="{grid_top:.1f}" x2="{x100:.1f}" y2="{grid_bot:.1f}" stroke="#C4831D" stroke-width="2" stroke-dasharray="6,4" />'
    )
    parts.append(
        f'<text x="{x100 + 8:.1f}" y="{grid_top + 15:.1f}" font-family="Fira" font-size="14.5" font-weight="700" fill="#9D6309">Meta 100 ms</text>'
    )

    for idx, (title, base, cached) in enumerate(groups):
        y = top_y + idx * grp_h
        parts.append(
            f'<text x="{bar_x:.1f}" y="{y + 18:.1f}" font-family="Fira" font-size="19.5" font-weight="700" fill="#1C2530">{html.escape(title)}</text>'
        )
        # Base bar
        b_val, b_lo, b_hi, b_lbl = base
        bw = max(8.0, (b_val / max_v) * max_w)
        parts.append(f'<rect x="{bar_x:.1f}" y="{y + 28:.1f}" width="{bw:.1f}" height="24" rx="4" fill="#9AA5B1" />')
        x_lo, x_hi = x_pos(b_lo), x_pos(b_hi)
        cy = y + 40.0
        parts.append(f'<line x1="{x_lo:.1f}" y1="{cy:.1f}" x2="{x_hi:.1f}" y2="{cy:.1f}" stroke="#2B3746" stroke-width="2.2" />')
        parts.append(f'<line x1="{x_lo:.1f}" y1="{cy-5:.1f}" x2="{x_lo:.1f}" y2="{cy+5:.1f}" stroke="#2B3746" stroke-width="2" />')
        parts.append(f'<line x1="{x_hi:.1f}" y1="{cy-5:.1f}" x2="{x_hi:.1f}" y2="{cy+5:.1f}" stroke="#2B3746" stroke-width="2" />')
        parts.append(
            f'<text x="{bar_x + max_w + 18:.1f}" y="{y + 46:.1f}" font-family="Fira" font-size="16.5" font-weight="600" fill="#465464">{html.escape(b_lbl)}</text>'
        )

        # Cached bar
        c_val, c_lo, c_hi, c_lbl = cached
        cw = max(12.0, (c_val / max_v) * max_w)
        parts.append(f'<rect x="{bar_x:.1f}" y="{y + 58:.1f}" width="{cw:.1f}" height="26" rx="4" fill="#176B7B" />')
        cx_lo, cx_hi = x_pos(c_lo), x_pos(c_hi)
        cy2 = y + 71.0
        parts.append(f'<line x1="{cx_lo:.1f}" y1="{cy2:.1f}" x2="{cx_hi:.1f}" y2="{cy2:.1f}" stroke="#0E252D" stroke-width="2.2" />')
        parts.append(f'<line x1="{cx_lo:.1f}" y1="{cy2-5:.1f}" x2="{cx_lo:.1f}" y2="{cy2+5:.1f}" stroke="#0E252D" stroke-width="2" />')
        parts.append(f'<line x1="{cx_hi:.1f}" y1="{cy2-5:.1f}" x2="{cx_hi:.1f}" y2="{cy2+5:.1f}" stroke="#0E252D" stroke-width="2" />')
        parts.append(
            f'<text x="{bar_x + max_w + 18:.1f}" y="{y + 77:.1f}" font-family="Fira" font-size="17" font-weight="800" fill="#143C47">{html.escape(c_lbl)}</text>'
        )

    parts.append(
        '<text x="16" y="422" font-family="Fira" font-size="14.5" font-weight="500" fill="#5E6B7A">'
        'Reposo real (carga 1,40–1,59 en 8 núcleos) · 156 llamadas sobre 52 consultas · IC 95 % agrupado por consulta (cluster bootstrap)</text>'
    )
    parts.append("</svg>")
    return "".join(parts)


def build_rust_regimes_dark_svg() -> str:
    """Slide 03 (Dark Plate) — Rust speedup with 95% CIs across 4 regimes (932 x 404)."""
    rows = [
        ("Prueba 1 · disco frío", "12,75 s → 3,71 s", 3.12, 2.64, 3.78, "3,12× [2,64–3,78]", "#64D8E9"),
        ("Prueba 2 · carga media 5,1", "9,11 s → 4,24 s", 2.01, 1.77, 2.27, "2,01× [1,77–2,27]", "#E8A66D"),
        ("Prueba 3 · reposo real (caliente)", "5,97 s → 2,79 s", 1.92, 1.78, 2.24, "1,92× [1,78–2,24] · alerta", "#F2747E"),
        ("Prueba 4 · equipo saturado (12)", "~11,0 s → 5,86 s", 1.88, 1.62, 2.15, "1,88× [1,62–2,15]", "#9BA7B8"),
    ]
    label_x = 292.0
    plot_x = 312.0
    plot_w = 408.0
    v_max = 4.2
    top_y = 48.0
    row_h = 76.0

    def x_pos(v: float) -> float:
        return plot_x + (v / v_max) * plot_w

    parts = [
        '<svg viewBox="0 0 932 404" xmlns="http://www.w3.org/2000/svg" '
        'role="img" aria-label="Factor de aceleración de Rust frente a Python con intervalos de confianza al 95 por ciento en cuatro regímenes reales">'
    ]
    grid_top = 34.0
    grid_bot = top_y + len(rows) * row_h - 10.0

    # Shaded rollback zone (< 2.0x)
    x2 = x_pos(2.0)
    parts.append(
        f'<rect x="{plot_x:.1f}" y="{grid_top:.1f}" width="{x2 - plot_x:.1f}" height="{grid_bot - grid_top:.1f}" fill="#F2747E" opacity="0.08" />'
    )

    for tick in (0, 1, 2, 3, 4):
        tx = x_pos(float(tick))
        parts.append(
            f'<line x1="{tx:.1f}" y1="{grid_top:.1f}" x2="{tx:.1f}" y2="{grid_bot:.1f}" stroke="#25334A" stroke-width="1" />'
        )
        parts.append(
            f'<text x="{tx:.1f}" y="{grid_bot + 26:.1f}" text-anchor="middle" font-family="Fira" font-size="16" font-weight="600" fill="#9BA7B8">{tick}×</text>'
        )

    # Threshold vertical lines
    x3 = x_pos(3.0)
    parts.append(
        f'<line x1="{x2:.1f}" y1="{grid_top:.1f}" x2="{x2:.1f}" y2="{grid_bot:.1f}" stroke="#F2747E" stroke-width="2.2" stroke-dasharray="6,4" />'
    )
    parts.append(
        f'<text x="{x2 - 8:.1f}" y="22" text-anchor="end" font-family="Fira" font-size="14.5" font-weight="700" fill="#F2747E">Alerta revisión (2,0×)</text>'
    )
    parts.append(
        f'<line x1="{x3:.1f}" y1="{grid_top:.1f}" x2="{x3:.1f}" y2="{grid_bot:.1f}" stroke="#6CE5B1" stroke-width="2.2" stroke-dasharray="6,4" />'
    )
    parts.append(
        f'<text x="{x3 + 8:.1f}" y="22" text-anchor="start" font-family="Fira" font-size="14.5" font-weight="700" fill="#6CE5B1">Meta adopción (3,0×)</text>'
    )

    for idx, (title, sub, val, lo, hi, lbl, col) in enumerate(rows):
        cy = top_y + idx * row_h + 26.0
        parts.append(
            f'<text x="{label_x:.1f}" y="{cy - 2:.1f}" text-anchor="end" font-family="Fira" font-size="18" font-weight="700" fill="#F4F1EA">{html.escape(title)}</text>'
        )
        parts.append(
            f'<text x="{label_x:.1f}" y="{cy + 20:.1f}" text-anchor="end" font-family="Fira" font-size="15" font-weight="500" fill="#9BA7B8">{html.escape(sub)}</text>'
        )
        x_lo, x_val, x_hi = x_pos(lo), x_pos(val), x_pos(hi)
        parts.append(
            f'<line x1="{x_lo:.1f}" y1="{cy:.1f}" x2="{x_hi:.1f}" y2="{cy:.1f}" stroke="{col}" stroke-width="4" stroke-linecap="round" />'
        )
        parts.append(f'<line x1="{x_lo:.1f}" y1="{cy - 9:.1f}" x2="{x_lo:.1f}" y2="{cy + 9:.1f}" stroke="{col}" stroke-width="2.6" />')
        parts.append(f'<line x1="{x_hi:.1f}" y1="{cy - 9:.1f}" x2="{x_hi:.1f}" y2="{cy + 9:.1f}" stroke="{col}" stroke-width="2.6" />')
        parts.append(f'<circle cx="{x_val:.1f}" cy="{cy:.1f}" r="8.5" fill="{col}" stroke="#0D121B" stroke-width="2.5" />')
        parts.append(
            f'<text x="{plot_x + plot_w + 14:.1f}" y="{cy + 6:.1f}" font-family="Fira" font-size="16.5" font-weight="800" fill="{col}">{html.escape(lbl)}</text>'
        )

    parts.append(
        '<text x="12" y="395" font-family="Fira" font-size="13.8" font-weight="500" fill="#9BA7B8">'
        '7,64 GB · n=10 consultas pareadas · paridad exacta 10/10 · prueba exacta de signos bilateral p = 0,00195 bajo H0</text>'
    )
    parts.append("</svg>")
    return "".join(parts)


def build_audit_trident_svg() -> str:
    """Slide 04 — Horizontal bars for the 68 P0/P1 code defects closed by 3 AI families (932 x 326)."""
    rows = [
        ("OpenAI · Codex MCP (17 rondas)", 53, "#176B7B", "53 P0/P1 · 14 base + 21 IC 95 % + 18 DuckDB"),
        ("Anthropic · Claude Opus/Sonnet (6 rondas)", 9, "#B83B4A", "9 P0/P1 · ventana TTL + 4 DuckDB/rotación"),
        ("Google · Agy Carbon (1 ronda)", 6, "#5B4DB3", "6 P0/P1 · anti-amnesia + cruce + symlinks Rust"),
    ]
    bar_x = 16.0
    max_w = 490.0
    max_v = 60.0
    top_y = 18.0
    row_h = 92.0

    parts = [
        '<svg viewBox="0 0 932 326" xmlns="http://www.w3.org/2000/svg" '
        'role="img" aria-label="68 fallos graves P0 y P1 reproducidos y cerrados en código por tres familias de inteligencia artificial">'
    ]
    for idx, (title, val, col, note) in enumerate(rows):
        y = top_y + idx * row_h
        bw = max(26.0, (val / max_v) * max_w)
        parts.append(
            f'<text x="{bar_x:.1f}" y="{y + 22:.1f}" font-family="Fira" font-size="20.5" font-weight="700" fill="#1C2530">{html.escape(title)}</text>'
        )
        parts.append(f'<rect x="{bar_x:.1f}" y="{y + 34:.1f}" width="{max_w:.1f}" height="34" rx="5" fill="#EAE2D2" />')
        parts.append(f'<rect x="{bar_x:.1f}" y="{y + 34:.1f}" width="{bw:.1f}" height="34" rx="5" fill="{col}" />')
        parts.append(
            f'<text x="{bar_x + max_w + 18:.1f}" y="{y + 57:.1f}" font-family="Fira" font-size="16.8" font-weight="700" fill="{col}">{html.escape(note)}</text>'
        )

    parts.append(
        '<text x="16" y="314" font-family="Fira" font-size="14.8" font-weight="500" fill="#5E6B7A">'
        'Total: 68 fallos P0/P1 cerrados en código (más 9 P0 interceptados en diseño previo) · Aprobación final unánime (OpenAI + Anthropic).</text>'
    )
    parts.append("</svg>")
    return "".join(parts)


def build_html() -> str:
    layer1_svg = build_layer1_svg()
    rust_svg = build_rust_regimes_dark_svg()
    audit_svg = build_audit_trident_svg()

    css = """
    @font-face { font-family:'Fira'; src:url('assets/FiraSans-Regular.ttf') format('truetype'); font-weight:400; font-style:normal; }
    @font-face { font-family:'Fira'; src:url('assets/FiraSans-Medium.ttf') format('truetype'); font-weight:500; font-style:normal; }
    @font-face { font-family:'Fira'; src:url('assets/FiraSans-SemiBold.ttf') format('truetype'); font-weight:600; font-style:normal; }
    @font-face { font-family:'Fira'; src:url('assets/FiraSans-Bold.ttf') format('truetype'); font-weight:700; font-style:normal; }
    @font-face { font-family:'Fira'; src:url('assets/FiraSans-ExtraBold.ttf') format('truetype'); font-weight:800; font-style:normal; }

    @page { size: 1080px 1350px; margin: 0; }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    html, body {
      width: 1080px;
      font-family: 'Fira', sans-serif;
      background: #FAF7F0;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }
    svg { width: 100%; height: auto; display: block; }

    section.slide {
      position: relative;
      width: 1080px;
      height: 1350px;
      overflow: hidden;
      page-break-after: always;
      break-after: page;
      display: flex;
      flex-direction: column;
      padding: 38px 52px 34px 52px;
    }
    section.slide:last-child { page-break-after: auto; break-after: auto; }

    .paper { background: #FAF7F0; color: #1C2530; }
    .plate { background: #0D121B; color: #F4F1EA; }

    .masthead {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      padding-bottom: 11px;
      border-bottom: 1.5px solid #D5CEC0;
      margin-bottom: 18px;
      flex-shrink: 0;
    }
    .plate .masthead { border-bottom-color: rgba(244,241,234,0.18); }
    .brand {
      font-size: 16px;
      font-weight: 700;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: #176B7B;
    }
    .plate .brand { color: #E8A66D; }
    .folio {
      font-size: 16px;
      font-weight: 700;
      letter-spacing: 0.08em;
      font-variant-numeric: tabular-nums;
      color: #5E6B7A;
    }
    .plate .folio { color: #9BA7B8; }

    .kicker {
      font-size: 15.5px;
      font-weight: 700;
      letter-spacing: 0.11em;
      text-transform: uppercase;
      color: #B83B4A;
      margin-bottom: 8px;
    }
    .plate .kicker { color: #E8A66D; }

    h1 {
      font-size: 46px;
      line-height: 1.08;
      font-weight: 800;
      letter-spacing: -0.022em;
      color: #1C2530;
      margin-bottom: 14px;
    }
    h2 {
      font-size: 44px;
      line-height: 1.08;
      font-weight: 800;
      letter-spacing: -0.022em;
      color: #1C2530;
      margin-bottom: 13px;
    }
    .plate h2 { color: #F4F1EA; }

    .lead {
      font-size: 21.5px;
      line-height: 1.38;
      font-weight: 400;
      color: #344150;
      margin-bottom: 18px;
    }
    .plate .lead { color: #CFD7E2; }
    .lead strong { font-weight: 700; color: #1C2530; }
    .plate .lead strong { color: #FFFFFF; }

    .autopsy-box {
      background: #F5E6E8;
      border: 1px solid #DFB8BE;
      border-left: 5px solid #B83B4A;
      border-radius: 0 10px 10px 0;
      padding: 22px 24px;
      margin-bottom: 22px;
    }
    .autopsy-kicker {
      font-size: 13.5px;
      font-weight: 800;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: #962634;
      margin-bottom: 6px;
    }
    .autopsy-text {
      font-size: 20px;
      line-height: 1.4;
      color: #2B1A1D;
    }
    .autopsy-text strong { font-weight: 800; color: #8A1E2B; }

    .rule-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 18px;
      margin-bottom: 24px;
    }
    .rule-card {
      background: #F2ECE0;
      border: 1px solid #DCD4C4;
      border-top: 4px solid #176B7B;
      border-radius: 8px;
      padding: 20px 22px;
    }
    .rule-card.c2 { border-top-color: #C4831D; }
    .rule-card.c3 { border-top-color: #B83B4A; }
    .rule-card.c4 { border-top-color: #2C6E52; }
    .rule-title {
      font-size: 20px;
      font-weight: 800;
      color: #1C2530;
      margin-bottom: 7px;
    }
    .rule-desc {
      font-size: 17.5px;
      line-height: 1.38;
      color: #344150;
    }

    .s1-stats {
      display: grid;
      grid-template-columns: 1fr 1fr 1fr;
      gap: 16px;
    }
    .s1-stat {
      background: #143C47;
      color: #F4F8FA;
      border-radius: 8px;
      padding: 20px 20px;
    }
    .s1-stat strong {
      display: block;
      font-size: 31px;
      font-weight: 800;
      color: #88DCE6;
      line-height: 1.1;
      margin-bottom: 4px;
    }
    .s1-stat span {
      font-size: 15.5px;
      line-height: 1.3;
      color: #D4E6EA;
      font-weight: 500;
    }

    .panel {
      background: #F2ECE0;
      border: 1px solid #DCD4C4;
      border-radius: 10px;
      padding: 18px 20px;
    }
    .dark-panel {
      background: #141C2B;
      border: 1.5px solid #26354E;
      border-radius: 10px;
      padding: 18px 18px 14px;
    }

    .kpi-grid-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
      margin-top: 18px;
    }
    .kpi-grid-3 {
      display: grid;
      grid-template-columns: 1fr 1fr 1fr;
      gap: 14px;
      margin-top: 18px;
    }
    .kpi-card {
      background: #F2ECE0;
      border: 1px solid #DCD4C4;
      border-top: 5px solid #176B7B;
      border-radius: 8px;
      padding: 18px 20px;
    }
    .kpi-card.alert { border-top-color: #B83B4A; }
    .kpi-card.green { border-top-color: #2C6E52; }
    .kpi-num {
      font-size: 38px;
      line-height: 1.06;
      font-weight: 800;
      color: #176B7B;
      letter-spacing: -0.02em;
      margin-bottom: 7px;
    }
    .kpi-card.alert .kpi-num { color: #B83B4A; }
    .kpi-card.green .kpi-num { color: #2C6E52; }
    .kpi-lbl {
      font-size: 17.5px;
      line-height: 1.34;
      color: #2E3B4A;
      font-weight: 500;
    }

    .plate .kpi-card {
      background: #141C2B;
      border: 1px solid #26354E;
      border-top: 4px solid #64D8E9;
      padding: 17px 18px;
    }
    .plate .kpi-card.amber { border-top-color: #E8A66D; }
    .plate .kpi-card.rose { border-top-color: #F2747E; }
    .plate .kpi-num { color: #64D8E9; font-size: 33px; }
    .plate .kpi-card.amber .kpi-num { color: #E8A66D; }
    .plate .kpi-card.rose .kpi-num { color: #F2747E; font-size: 26px; line-height: 1.25; }
    .plate .kpi-lbl { color: #CFD7E2; font-size: 16px; }

    /* Slide 04 top split */
    .split-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
      margin-bottom: 20px;
    }
    .split-card {
      background: #F2ECE0;
      border: 1px solid #DCD4C4;
      border-top: 4px solid #176B7B;
      border-radius: 9px;
      padding: 20px 22px;
    }
    .split-card.reject { border-top-color: #B83B4A; background: #F5ECEA; border-color: #E0C4C8; }
    .split-tag {
      font-size: 13.5px;
      font-weight: 800;
      letter-spacing: 0.09em;
      text-transform: uppercase;
      margin-bottom: 7px;
      color: #176B7B;
    }
    .split-card.reject .split-tag { color: #962634; }
    .split-head {
      font-size: 22px;
      font-weight: 800;
      color: #1C2530;
      margin-bottom: 8px;
    }
    .split-body {
      font-size: 17.5px;
      line-height: 1.38;
      color: #2E3B4A;
    }

    /* Slide 05 reproducible repo + boundaries + CTA */
    .cmd-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
      margin-bottom: 18px;
    }
    .cmd-card {
      background: #143C47;
      color: #F4F8FA;
      border-radius: 9px;
      padding: 20px 22px;
    }
    .cmd-kicker {
      font-size: 13px;
      font-weight: 800;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: #88DCE6;
      margin-bottom: 8px;
    }
    .cmd-code {
      font-family: 'Fira', sans-serif;
      font-size: 18px;
      font-weight: 800;
      color: #FFFFFF;
      background: rgba(255,255,255,0.12);
      padding: 9px 12px;
      border-radius: 6px;
      margin-bottom: 10px;
      word-break: break-word;
    }
    .cmd-desc {
      font-size: 16.5px;
      line-height: 1.38;
      color: #D4E6EA;
    }

    .closing-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
      margin-bottom: 18px;
    }
    .closing-box {
      background: #F2ECE0;
      border: 1px solid #DDD6C7;
      border-left: 4px solid #2C6E52;
      border-radius: 0 8px 8px 0;
      padding: 20px 22px;
      font-size: 17px;
      line-height: 1.4;
      color: #2E3B4A;
    }
    .closing-box.lim { border-left-color: #C4831D; }
    .closing-title {
      font-size: 18.5px;
      font-weight: 800;
      color: #1E563E;
      margin-bottom: 8px;
    }
    .closing-box.lim .closing-title { color: #9D6309; }
    .closing-box p + p { margin-top: 9px; }

    .repo-strip {
      background: #F5F0E5;
      border: 1px solid #D5CEC0;
      border-radius: 8px;
      padding: 16px 20px;
      font-size: 17px;
      line-height: 1.38;
      color: #2E3B4A;
      margin-bottom: 18px;
    }
    .repo-strip strong { color: #143C47; }
    .rule-strip {
      background: rgba(23, 107, 123, 0.08);
      border-left: 5px solid #176B7B;
      border-radius: 0 8px 8px 0;
      padding: 16px 20px;
      font-size: 17.5px;
      line-height: 1.38;
      color: #143C47;
      font-weight: 600;
      margin-bottom: 18px;
    }

    .cta-banner {
      margin-top: auto;
      background: #143C47;
      color: #FAF7F0;
      border-radius: 12px;
      padding: 22px 26px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 18px;
    }
    .cta-kicker {
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: #88DCE6;
      margin-bottom: 5px;
    }
    .cta-title {
      font-size: 23px;
      line-height: 1.24;
      font-weight: 700;
      color: #FFFFFF;
      margin-bottom: 5px;
    }
    .cta-sub {
      font-size: 15.5px;
      line-height: 1.32;
      color: #C7DEE3;
    }
    .cta-btn {
      flex-shrink: 0;
      display: inline-block;
      text-decoration: none;
      background: #E8A66D;
      color: #142029;
      font-size: 20px;
      font-weight: 800;
      padding: 16px 24px;
      border-radius: 8px;
      white-space: nowrap;
    }

    .slide-foot {
      margin-top: auto;
      padding-top: 14px;
      display: flex;
      flex-direction: column;
      gap: 9px;
    }
    .takeaway {
      border-left: 5px solid #176B7B;
      background: rgba(23, 107, 123, 0.08);
      padding: 14px 18px;
      font-size: 20px;
      line-height: 1.3;
      font-weight: 700;
      color: #143C47;
      border-radius: 0 8px 8px 0;
    }
    .plate .takeaway {
      border-left-color: #E8A66D;
      background: rgba(232, 166, 109, 0.12);
      color: #F4F1EA;
    }
    .sci-note {
      font-size: 14.5px;
      line-height: 1.35;
      color: #5E6B7A;
    }
    .plate .sci-note { color: #9BA7B8; }
    """

    html_doc = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Autopoiesis bajo cuotas y migraciones a prueba · 3 Cucharadas</title>
<style>{css}</style>
</head>
<body>

<!-- SLIDE 01: AUTOPSY + CYBERNETICS TO TERMINAL DISCIPLINE -->
<section class="slide paper" data-page="1">
  <header class="masthead">
    <span class="brand">3 Cucharadas · Multiagentes · Parte V</span>
    <span class="folio">01 / 05</span>
  </header>
  <div class="kicker">Auditoría operativa de un sistema de agentes locales</div>
  <h1>Autopoiesis bajo cuotas finitas: cómo pasar del papel a la medición permanente</h1>
  <p class="lead">Meses después de publicar la parte IV, congelé mis bitácoras para responder una pregunta incómoda: <strong>¿mis agentes estaban mejorando mi trabajo real, o solo mostraban luces verdes?</strong></p>

  <div class="autopsy-box">
    <div class="autopsy-kicker">Lo que destapó la autopsia</div>
    <div class="autopsy-text">Mi laboratorio anterior (Harness2) había emitido <strong>483 propuestas idénticas seguidas</strong> y aplicado <strong>exactamente cero</strong> a producción. El error fue tratar la autopoiesis como un módulo terminado en vez de una deriva continua.</div>
  </div>

  <div class="rule-grid">
    <div class="rule-card">
      <div class="rule-title">Clausura operacional</div>
      <div class="rule-desc">No incrusto frameworks como cajas negras: reimplemento solo patrones verificados (Mem0 sin framework, Graphiti, Letta y funes) bajo mis reglas de privacidad.</div>
    </div>
    <div class="rule-card c2">
      <div class="rule-title">Acoplamiento a cuotas</div>
      <div class="rule-desc">Las ventanas finitas de 5 horas y 7 días entre tres proveedores obligan a priorizar herramientas locales sin tokens y rotar ante presión real.</div>
    </div>
    <div class="rule-card c3">
      <div class="rule-title">Deriva natural</div>
      <div class="rule-desc">Ninguna migración queda fija: toda optimización conserva revisión periódica con intervalos de confianza al 95 % y salida atrás en un paso.</div>
    </div>
    <div class="rule-card c4">
      <div class="rule-title">Observación de 2.º orden</div>
      <div class="rule-desc">Ningún modelo audita su propio código: cruzar OpenAI, Anthropic y Google con pruebas falsables reduce la ceguera autorreferencial.</div>
    </div>
  </div>

  <div class="s1-stats">
    <div class="s1-stat"><strong>3.702</strong><span>sesiones reales analizadas (7,64 gigabytes en Capa 3)</span></div>
    <div class="s1-stat"><strong>183.157</strong><span>filas auditadas con DuckDB en memoria sin archivo .duckdb</span></div>
    <div class="s1-stat"><strong>68 P0/P1</strong><span>fallos reales cerrados en código por tres familias de IA</span></div>
  </div>

  <footer class="slide-foot">
    <div class="takeaway">Un sistema solo evoluciona de verdad cuando sus propias mediciones tienen permiso para contradecirte.</div>
    <div class="sci-note">Cristián Labra Olivares · Marco Maturana y Varela (1984), Ashby (1956), Luhmann (1998) y Goodhart (1984) · Código público en tatanlabra/penta-agent (v3.2).</div>
  </footer>
</section>

<!-- SLIDE 02: LAYER 1 ZERO-TOKEN CACHE + 95% CI + SECURITY CATCH -->
<section class="slide paper" data-page="2">
  <header class="masthead">
    <span class="brand">3 Cucharadas · Capa 1 sin tokens</span>
    <span class="folio">02 / 05</span>
  </header>
  <div class="kicker">1 · Alternativas locales con barras de error</div>
  <h2>Una caché en Python puro aceleró 11× la carga sin ventana TTL fija</h2>
  <p class="lead">Durante la auditoría, Claude detectó una vulnerabilidad en el TTL de 1 segundo: un secreto recién escrito podía servirse desde la copia previa. Escribí la prueba roja y añadí <strong>revalidación stat en cada consulta</strong> sobre las <strong>573 fuentes monitoreadas</strong>.</p>

  <div class="panel">
    {layer1_svg}
  </div>

  <div class="kpi-grid-2">
    <div class="kpi-card green">
      <div class="kpi-num">Sin TTL fijo</div>
      <div class="kpi-lbl">Si cambian los metadatos (mtime, tamaño o inodo) entre consultas, la caché se descarta al instante; bajo saturación (carga 12): 4.738 ms vs. 5,56 ms.</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-num">15/15 · [0,80–1,00]</div>
      <div class="kpi-lbl">Abstención negativa perfecta en el banco dorado gold v5 (Recall@5 = 0,97; 0 fallos), reportada con intervalo Wilson al 95 % para no ocultar el tamaño muestral.</div>
    </div>
  </div>

  <footer class="slide-foot">
    <div class="takeaway">Ahorrar cuota sin perder trazabilidad exige medir con incertidumbre explícita y cerrar cualquier grieta antes de celebrar la velocidad.</div>
    <div class="sci-note">Medición A/B en reposo (measure_recall_latency.py, 2026-12-27): tiempo estable 90,3 → 67,4 ms (−25 %); gold v5 n=47 (32 positivas, 15 negativas, Wilson 0,80 a 1,00).</div>
  </footer>
</section>

<!-- SLIDE 03: RUST MIGRATION ON TRIAL (DARK PLATE) -->
<section class="slide plate" data-page="3">
  <header class="masthead">
    <span class="brand">3 Cucharadas · Migraciones a prueba</span>
    <span class="folio">03 / 05</span>
  </header>
  <div class="kicker">2 · Por qué nunca basta el gráfico del primer día</div>
  <h2>Mi propio monitor marcó la migración a Rust para revisión</h2>
  <p class="lead">Para acelerar la búsqueda literal sobre <strong>7,64 gigabytes</strong> de sesiones construí un binario Rust sin dependencias (<em>layer3-fastscan</em>). Al repetir las mismas 10 consultas en cuatro condiciones reales, la ventaja se estrechó en reposo con disco caliente:</p>

  <div class="dark-panel">
    {rust_svg}
  </div>

  <div class="kpi-grid-3">
    <div class="kpi-card">
      <div class="kpi-num">10/10</div>
      <div class="kpi-lbl">Paridad exacta con Python y 10/10 victorias de Rust (prueba exacta de signos bilateral <strong>p = 0,00195</strong> bajo H0).</div>
    </div>
    <div class="kpi-card amber">
      <div class="kpi-num">2,91 s</div>
      <div class="kpi-lbl">Ahorro pareado mediano en reposo (IC 95 %: 2,36–3,48 s), pero el factor relativo bajó de 3,12× a 1,92×.</div>
    </div>
    <div class="kpi-card rose">
      <div class="kpi-num">rollback_candidate</div>
      <div class="kpi-lbl">Estado automático en migrations-watch.json (&lt; 2,0×). Volver a Python puro toma una bandera: PENTA_LAYER3_RUST_BIN=off.</div>
    </div>
  </div>

  <footer class="slide-foot">
    <div class="takeaway">Como el IC 95 % (1,78–2,24) aún cruza 2,0×, el monitor ordena revisión quincenal y no retiro precipitado: ciencia sobre ego.</div>
    <div class="sci-note">Fuente: bench_pareto_idle.py y autopoiesis_longitudinal.py (n=10 pareado). El binario solo filtra y devuelve turnos a Python para aplicar idéntica redacción fail-closed.</div>
  </footer>
</section>

<!-- SLIDE 04: IN-MEMORY DUCKDB + THREE-FAMILY HOSTILE AUDIT -->
<section class="slide paper" data-page="4">
  <header class="masthead">
    <span class="brand">3 Cucharadas · Telemetría y auditoría cruzada</span>
    <span class="folio">04 / 05</span>
  </header>
  <div class="kicker">3 · Auditar errores propios sin duplicar bases de datos</div>
  <h2>Descarté un archivo DuckDB y crucé tres familias de IA sobre el código</h2>
  <p class="lead">Auditar la carpeta de memoria destapó asimetría entre agentes (32.541 eventos de Claude frente a cero directos en Codex y Gemini) y 63.032 registros sin hora UTC. Probé la idea obvia —un archivo .duckdb persistente— y los datos la refutaron:</p>

  <div class="split-grid">
    <div class="split-card reject">
      <div class="split-tag">Idea refutada al medir</div>
      <div class="split-head">Almacén .duckdb materializado</div>
      <div class="split-body">Re-escanear 7,64 GB en Python superó 60 segundos, duplicaba registros canónicos y creaba un binario propenso a quedar obsoleto frente a los JSONL originales.</div>
    </div>
    <div class="split-card">
      <div class="split-tag">Solución implementada</div>
      <div class="split-head">DuckDB en memoria sellado (0 archivos)</div>
      <div class="split-body">Carga <strong>183.157 filas</strong> de 8 fuentes JSONL/.gz en <strong>3,3 a 3,8 segundos</strong> (enable_external_access=false) más hook PostToolUse fail-closed (p95 en reposo &lt; 100 ms, permisos 0600, 40 eventos vivos).</div>
    </div>
  </div>

  <div class="panel">
    {audit_svg}
  </div>

  <footer class="slide-foot">
    <div class="takeaway">Dos familias rivales detectaron errores correlacionados que un solo modelo jamás habría visto revisándose a sí mismo.</div>
    <div class="sci-note">Auditoría secuencial 26–28 dic. 2026: 68 fallos P0/P1 reproducidos y cerrados en código (más 9 P0 interceptados antes de programar telemetría) y aprobación unánime final.</div>
  </footer>
</section>

<!-- SLIDE 05: REPRODUCIBLE V3.2 DEMO + EXPLICIT LIMITS + CTA -->
<section class="slide paper" data-page="5">
  <header class="masthead">
    <span class="brand">3 Cucharadas · Código público v3.2 y límites</span>
    <span class="folio">05 / 05</span>
  </header>
  <div class="kicker">4 · Qué puedes clonar hoy en menos de diez segundos</div>
  <h2>Módulos reproducibles en tatanlabra/penta-agent y fronteras abiertas</h2>
  <p class="lead">Publiqué el perfil saneado <strong>v3.2</strong> separado de mi plano privado, con vigilancia longitudinal, DuckDB en memoria, hooks fail-closed y Capa 3 literal. Sin Qdrant ni claves, con Python 3.11+ corres:</p>

  <div class="cmd-grid">
    <div class="cmd-card">
      <div class="cmd-kicker">Demo sintética integral (&lt; 10 s)</div>
      <div class="cmd-code">python3 examples/demo_parte_v.py</div>
      <div class="cmd-desc">Ejecuta 4 pasos con biblioteca estándar (hooks fail-closed, Capa 3, fichas ≤ 2 KB y rollback_candidate) y suma SQL en memoria si instalas duckdb opcional (omitido de forma explícita si falta).</div>
    </div>
    <div class="cmd-card">
      <div class="cmd-kicker">Verificador estadístico al decimal</div>
      <div class="cmd-code">python3 examples/reproduce_part_v_stats.py</div>
      <div class="cmd-desc">Recalcula los cuatro IC 95 % de la Prueba 3 en reposo, el intervalo Wilson 15/15, p = 0,00195 y el veredicto de revisión desde JSON anonimizado.</div>
    </div>
  </div>

  <div class="repo-strip">
    <strong>Separación estricta de privacidad:</strong> el repositorio público incluye los módulos auditados y la demo reproducible, pero excluye mis sesiones privadas, el indexador Qdrant/Ollama acoplado al equipo y nombres de proyectos internos.
  </div>

  <div class="closing-grid">
    <div class="closing-box">
      <div class="closing-title">Qué está comprobado hoy</div>
      <p>Circuito reproducible que traduce principios sistémicos en compuertas de código con IC 95 % (clúster y Wilson).</p>
      <p>Consulta de 183.157 filas en memoria sin duplicar bases y alerta automática cuando una migración deja de pagarse.</p>
    </div>
    <div class="closing-box lim">
      <div class="closing-title">Qué sigue abierto a prueba</div>
      <p>Faltan meses de serie longitudinal; la ventana de madurez de 30 días de S14 cierra recién el <strong>4 de enero de 2027</strong>.</p>
      <p>El hook de Codex espera su aprobación única en /hooks, su puente MCP sigue pendiente y CSI v2 requiere más habilidades.</p>
    </div>
  </div>

  <div class="rule-strip">
    Regla de salida atrás: si las próximas revisiones quincenales confirman que Rust no paga su mantenimiento frente a Python puro, se apaga con PENTA_LAYER3_RUST_BIN=off; y si vigilar el circuito cuesta más que el ahorro, se poda sin apego.
  </div>

  <div class="cta-banner">
    <div>
      <div class="cta-kicker">Artículo completo · 4 figuras · 25 notas y referencias · Repo v3.2</div>
      <div class="cta-title">Te invito a probar el protocolo y revisar los datos completos</div>
      <div class="cta-sub">Disponible en español e inglés en 3cucharadas.cl, junto al enlace directo a github.com/tatanlabra/penta-agent.</div>
    </div>
    <a class="cta-btn" href="{ARTICLE_URL}">3cucharadas.cl →</a>
  </div>
</section>

</body>
</html>
"""
    return html_doc


def verify_source_quotes(pdf_text: str) -> list[str]:
    source_n = norm(POST_PATH.read_text(encoding="utf-8"))
    pdf_n = norm(pdf_text)
    errs: list[str] = []
    for q in VERIFIED_SOURCE_QUOTES:
        qn = norm(q)
        if qn not in source_n:
            errs.append(f"SOURCE_QUOTE_MISSING:{q}")
        if qn not in pdf_n:
            errs.append(f"PDF_QUOTE_MISSING:{q}")
    return errs


def verify_pdf(pdf_path: Path, expected_pages: int = 5) -> dict:
    r = PdfReader(pdf_path)
    errors: list[str] = []
    if len(r.pages) != expected_pages:
        errors.append(f"PAGE_COUNT:{len(r.pages)}!={expected_pages}")
    extracted_pages: list[str] = []
    for i, page in enumerate(r.pages):
        w, h = float(page.mediabox.width), float(page.mediabox.height)
        if abs(w - 810.0) > 0.3 or abs(h - 1012.5) > 0.3:
            errors.append(f"PAGE_SIZE:{i+1}:{w}x{h}")
        txt = (page.extract_text() or "").strip()
        if not txt:
            errors.append(f"RASTER_ONLY:{i+1}")
        extracted_pages.append(txt)
    fonts = subprocess.check_output(["pdffonts", str(pdf_path)], text=True).splitlines()[2:]
    if not fonts:
        errors.append("NO_EMBEDDED_FONTS")
    for f in fonts:
        if not re.search(r"\s+yes\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", f):
            errors.append(f"FONT_NOT_EMBEDDED:{f}")
        if "FiraSans" not in f and "Fira-Sans" not in f:
            errors.append(f"UNEXPECTED_FONT:{f}")
    links = [
        str(a.get_object().get("/A", {}).get("/URI", ""))
        for page in r.pages
        for a in page.get("/Annots", [])
    ]
    if ARTICLE_URL not in links:
        errors.append("ARTICLE_LINK_MISSING")
    xml = ET.fromstring(subprocess.check_output(["pdftotext", "-bbox", str(pdf_path), "-"], text=True))
    for i, pg in enumerate(xml.findall(".//{*}page")):
        for w in pg.findall(".//{*}word"):
            x, y, x2, y2 = [float(w.attrib[k]) for k in ("xMin", "yMin", "xMax", "yMax")]
            if x < -0.5 or y < -0.5 or x2 > 810.8 or y2 > 1013.3:
                errors.append(f"TEXT_OUTSIDE {i+1}: {w.text} ({x},{y},{x2},{y2})")
    pdf_full_text = "\n".join(extracted_pages)
    errors.extend(verify_source_quotes(pdf_full_text))
    return {
        "passed": not errors,
        "errors": errors,
        "pages": len(r.pages),
        "fonts_count": len(fonts),
        "fonts": fonts,
        "links": links,
        "pdf_sha256": sha256(pdf_path),
        "pdf_bytes": pdf_path.stat().st_size,
        "tagged": bool(r.trailer["/Root"].get("/StructTreeRoot")),
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    slides_dir = OUT_DIR / "slides"
    slides_dir.mkdir(parents=True, exist_ok=True)

    required = [
        "FiraSans-Regular.ttf",
        "FiraSans-Medium.ttf",
        "FiraSans-SemiBold.ttf",
        "FiraSans-Bold.ttf",
        "FiraSans-ExtraBold.ttf",
    ]
    missing = [a for a in required if not (ASSETS_DIR / a).is_file()]
    if missing:
        raise FileNotFoundError(f"Missing assets: {missing}")

    default_pw = REPO.parents[1] / "penta-agent/tools/playwright-local-mcp/node_modules/playwright-core"
    pw_mod = os.environ.get("PLAYWRIGHT_MODULE") or str(default_pw)
    browsers = sorted((Path.home() / ".agent-browser/browsers").glob("chrome-*/chrome"))
    chrome_bin = os.environ.get("CHROMIUM_PATH") or (str(browsers[-1]) if browsers else None)
    if not Path(pw_mod).exists() or not chrome_bin or not Path(chrome_bin).exists():
        raise RuntimeError(f"Missing PLAYWRIGHT_MODULE ({pw_mod}) or CHROMIUM_PATH ({chrome_bin})")

    env = os.environ.copy()
    env["PLAYWRIGHT_MODULE"] = pw_mod
    env["CHROMIUM_PATH"] = chrome_bin

    html_text = build_html()
    html_render = LINKEDIN_DIR / ".render_editorial.html"
    html_render.write_text(html_text, encoding="utf-8")
    (OUT_DIR / "carrusel.html").write_text(html_text, encoding="utf-8")

    pdf_path = OUT_DIR / "carrusel-linkedin.pdf"
    dom_path = OUT_DIR / "dom-report.json"

    res = subprocess.run(
        ["node", str(RENDER_MJS), str(html_render), str(pdf_path), str(dom_path)],
        env=env,
        capture_output=True,
        text=True,
    )
    html_render.unlink(missing_ok=True)
    if res.returncode != 0:
        raise RuntimeError(f"render.mjs failed (rc={res.returncode}):\n{res.stdout}\n{res.stderr}")

    writer = PdfWriter(clone_from=PdfReader(pdf_path))
    for page in writer.pages:
        page.mediabox.upper_right = (810, 1012.5)
    writer.add_metadata({
        "/Title": "Autopoiesis bajo cuotas, memoria trazable y migraciones a prueba · 3 Cucharadas",
        "/Author": "Cristián Labra Olivares",
        "/Subject": "Carrusel LinkedIn editorial 5 láminas · Multiagentes Parte V (v3.2)",
    })
    tmp_norm = OUT_DIR / ".norm_editorial.pdf"
    writer.write(tmp_norm)
    tmp_norm.replace(pdf_path)

    for old in slides_dir.glob("slide-*.png"):
        old.unlink()
    subprocess.run(
        ["pdftoppm", "-png", "-scale-to", "960", str(pdf_path), str(slides_dir / "slide")],
        check=True,
    )

    dom_rep = json.loads(dom_path.read_text(encoding="utf-8"))
    pdf_rep = verify_pdf(pdf_path, expected_pages=5)

    content = {
        "schema_version": 2,
        "layout": "editorial-claro-5-slides-autopoiesis-v32",
        "title": "Autopoiesis bajo cuotas, memoria trazable y migraciones a prueba",
        "lang": "es-CL",
        "voice": "primera-persona-singular-pedagogico-sin-ganchos-ia",
        "source": str(POST_PATH.relative_to(REPO)),
        "url": ARTICLE_URL,
        "slides": [
            {"id": "01", "kind": "cover", "title": "Autopoiesis bajo cuotas finitas: cómo pasar del papel a la medición permanente"},
            {"id": "02", "kind": "chart", "title": "Una caché en Python puro aceleró 11× la carga sin ventana TTL fija"},
            {"id": "03", "kind": "dark-chart", "title": "Mi propio monitor marcó la migración a Rust para revisión"},
            {"id": "04", "kind": "split-chart", "title": "Descarté un archivo DuckDB y crucé tres familias de IA sobre el código"},
            {"id": "05", "kind": "cta", "title": "Módulos reproducibles en tatanlabra/penta-agent y fronteras abiertas"},
        ],
    }
    content_path = LINKEDIN_DIR / "content.json"
    content_path.write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    assets_hashes = {
        str((ASSETS_DIR / a).relative_to(REPO)): sha256(ASSETS_DIR / a)
        for a in required + ["OFL-FiraSans.txt"]
        if (ASSETS_DIR / a).is_file()
    }
    lock = {
        "frozen_at": datetime.now(timezone.utc).isoformat(),
        "source": str(POST_PATH.relative_to(REPO)),
        "source_sha256": sha256(POST_PATH),
        "content_sha256": sha256(content_path),
        "decisions": [
            "5 láminas Editorial Claro (#FAF7F0) + Placa Oscura (#0D121B en lámina 03), 1080x1350 CSS px = 810x1012.5 pt",
            "Tono científico y didáctico en español de Chile (primera persona singular + tuteo sobrio, una caché), sin ganchos tipo IA",
            "Gráficos vectoriales inline con barras de IC 95 % (Capa 1, Rust 4 regímenes, auditoría triple de 68 P0/P1)",
            "Cero comentarios <!-- CLAIM --> en el post canónico; 24 citas/cifras verificadas directamente contra el borrador ES",
        ],
        "assets": assets_hashes,
    }
    (LINKEDIN_DIR / "source-lock.json").write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    summary = {
        "passed": bool(dom_rep.get("passed") and pdf_rep.get("passed")),
        "pdf": str(pdf_path.relative_to(REPO)),
        "dom": dom_rep,
        "pdf_report": pdf_rep,
        "slides_png": sorted(str(p.relative_to(REPO)) for p in slides_dir.glob("slide-*.png")),
    }
    (OUT_DIR / "verify-report.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if not summary["passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
