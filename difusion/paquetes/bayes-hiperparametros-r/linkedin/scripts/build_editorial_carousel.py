#!/usr/bin/env python3
"""Build the 5-slide Editorial Claro + Placa Oscura LinkedIn PDF carousel for
'Hiperparámetros con Bayes en 3 cucharadas (II)' (ES).

Editorial invariants:
  - Exactly 5 slides (4:5 vertical: 1080 x 1350 CSS px = 810 x 1012.5 pt)
  - Zero AI clickbait hooks: calm, scientific, pedagogical tone grounded in data
  - Slide 01 presents Chile's public RSH sample (BIDAT) with a small, quiet SES logo on the right
  - 100 % first-person singular (yo), plain pedagogical Spanish with exact verified figures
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

REPO = Path("/home/ende/Descargas/programaciones/activos/3cucharadas")
PKG_DIR = REPO / "difusion/paquetes/bayes-hiperparametros-r"
LINKEDIN_DIR = PKG_DIR / "linkedin"
ASSETS_DIR = LINKEDIN_DIR / "assets"
OUT_DIR = LINKEDIN_DIR / "out"
POST_PATH = REPO / "_posts/2026-12-28-bayes-hiperparametros-r.md"
RENDER_MJS = REPO / "scripts/linkedin_native/render.mjs"

ARTICLE_URL = (
    "https://3cucharadas.cl/mlops/bayes-hiperparametros-r/"
    "?utm_source=linkedin&utm_medium=carousel&utm_campaign=bayes_hpo_r"
)

VERIFIED_SOURCE_QUOTES = [
    "91.578 hogares",
    "91.782 hogares",
    "171.032 personas",
    "12.500 ajustes",
    "+0,041",
    "0,0333",
    "67,0 %",
    "18,3 %",
    "92,5 %",
    "23,7 %",
    "37 de las 156",
    "256",
    "238–239 hogares",
    "224 por cada 1.000",
    "p ≥ 0,10",
    "48,9 %",
    "33,9 %",
    "13,0 %",
    "4,3 %",
    "43,10",
    "27,18",
    "53,16",
    "239 de cada 1.000",
    "−6,93",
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


def build_impact_ladder_svg() -> str:
    """Slide 02 — Sober Economist-style horizontal impact ladder (932 x 404)."""
    rows = [
        (
            "Incluir indicador de bienes de alto valor",
            "(parte de la regla oficial — excluido de los modelos principales)",
            0.041,
            "+0,041",
            "4× a 10× más que afinar",
            "#B83B4A",
        ),
        (
            "Cambiar de regresión lineal a árboles de gradiente",
            "(captura interacciones y umbrales entre variables del hogar)",
            0.0333,
            "+0,033",
            "−13 a −17 omitidos / 1.000",
            "#176B7B",
        ),
        (
            "Afinar los hiperparámetros de LightGBM",
            "(50 intentos × 5 bloques en 10 repeticiones)",
            0.005,
            "+0,002 a +0,005",
            "Empate entre afinadores",
            "#C4831D",
        ),
    ]
    bar_x = 12
    max_w = 600.0
    max_v = 0.046
    top_y = 20
    row_h = 118

    parts = [
        '<svg viewBox="0 0 932 404" xmlns="http://www.w3.org/2000/svg" '
        'role="img" aria-label="Comparación de magnitud entre regla administrativa, forma funcional y afinado de hiperparámetros">'
    ]
    for tick in (0.00, 0.01, 0.02, 0.03, 0.04):
        tx = bar_x + (tick / max_v) * max_w
        parts.append(
            f'<line x1="{tx:.1f}" y1="12" x2="{tx:.1f}" y2="366" stroke="#DDD6C7" stroke-width="1" />'
        )
        lbl = f"+{tick:.2f}".replace(".", ",") if tick > 0 else "0"
        parts.append(
            f'<text x="{tx:.1f}" y="392" text-anchor="middle" font-family="Fira" '
            f'font-size="16" font-weight="600" fill="#5E6B7A">{lbl}</text>'
        )

    for idx, (title, sub, val, val_lbl, badge, col) in enumerate(rows):
        y = top_y + idx * row_h
        bw = max(24.0, (val / max_v) * max_w)
        parts.append(
            f'<text x="{bar_x}" y="{y + 20}" font-family="Fira" font-size="22.5" font-weight="700" fill="#1C2530">{html.escape(title)}</text>'
        )
        parts.append(
            f'<text x="{bar_x}" y="{y + 44}" font-family="Fira" font-size="16.5" font-weight="400" fill="#5E6B7A">{html.escape(sub)}</text>'
        )
        parts.append(
            f'<rect x="{bar_x}" y="{y + 56}" width="{max_w:.1f}" height="36" rx="5" fill="#EAE2D2" />'
        )
        parts.append(
            f'<rect x="{bar_x}" y="{y + 56}" width="{bw:.1f}" height="36" rx="5" fill="{col}" />'
        )
        rx = bar_x + max_w + 22
        parts.append(
            f'<text x="{rx:.1f}" y="{y + 74}" font-family="Fira" font-size="26.5" font-weight="800" fill="{col}">{html.escape(val_lbl)}</text>'
        )
        parts.append(
            f'<text x="{rx:.1f}" y="{y + 98}" font-family="Fira" font-size="15.5" font-weight="600" fill="#344150">{html.escape(badge)}</text>'
        )

    parts.append("</svg>")
    return "".join(parts)


def build_omissions_svg() -> str:
    """Slide 04 — Omitted bracket-40 households per 1,000 in June 2026 (932 x 446)."""
    rows = [
        ("Logit ordenado (modelo clásico)", 254, "#8A95A2", False, "254"),
        ("Regresión lineal clásica (OLS)", 247, "#8A95A2", False, "247"),
        ("500 árboles sin afinar (sobreajuste)", 227, "#B83B4A", True, "227 · cae en junio 2026"),
        ("Árboles + búsqueda aleatoria", 224, "#176B7B", False, "224"),
        ("Árboles + hipercubo latino (LHS)", 224, "#176B7B", False, "224"),
        ("Árboles + recocido simulado", 224, "#176B7B", False, "224"),
        ("Árboles + Bayes (proceso gaussiano)", 224, "#143C47", True, "224 · empate (< 1 hogar)"),
        ("Árboles + Bayes (bosque aleatorio)", 224, "#176B7B", False, "224"),
    ]
    label_x = 380
    bar_x = 396
    max_w = 322.0
    v_min, v_max = 200.0, 262.0
    row_h = 46
    top_y = 18

    parts = [
        '<svg viewBox="0 0 932 446" xmlns="http://www.w3.org/2000/svg" '
        'role="img" aria-label="Hogares del tramo 40 omitidos por cada 1.000 en junio de 2026 según modelo y afinador">'
    ]
    x_tie = bar_x + ((224 - v_min) / (v_max - v_min)) * max_w
    parts.append(
        f'<rect x="{x_tie - 7:.1f}" y="{top_y + 3*row_h - 4}" width="14" height="{5*row_h + 2}" rx="3" fill="#176B7B" opacity="0.16" />'
    )
    grid_bottom = top_y + len(rows) * row_h - 4
    for tick in (200, 215, 230, 245, 260):
        tx = bar_x + ((tick - v_min) / (v_max - v_min)) * max_w
        parts.append(
            f'<line x1="{tx:.1f}" y1="10" x2="{tx:.1f}" y2="{grid_bottom}" stroke="#DDD6C7" stroke-width="1" />'
        )
        parts.append(
            f'<text x="{tx:.1f}" y="{grid_bottom + 24}" text-anchor="middle" '
            f'font-family="Fira" font-size="15.5" font-weight="600" fill="#5E6B7A">{tick}</text>'
        )

    for idx, (lbl, val, col, emph, txt) in enumerate(rows):
        y = top_y + idx * row_h
        bw = ((val - v_min) / (v_max - v_min)) * max_w
        fw = "700" if emph else "500"
        lcol = "#1C2530" if emph else "#3E4C5C"
        parts.append(
            f'<text x="{label_x}" y="{y + 26}" text-anchor="end" font-family="Fira" '
            f'font-size="19" font-weight="{fw}" fill="{lcol}">{html.escape(lbl)}</text>'
        )
        parts.append(
            f'<rect x="{bar_x}" y="{y + 7}" width="{bw:.1f}" height="26" rx="4" fill="{col}" />'
        )
        parts.append(
            f'<text x="{bar_x + bw + 12:.1f}" y="{y + 26}" font-family="Fira" '
            f'font-size="18" font-weight="{"800" if emph else "700"}" fill="{col}">{html.escape(txt)}</text>'
        )

    parts.append(
        '<text x="12" y="438" font-family="Fira" font-size="14.5" font-weight="500" fill="#5E6B7A">'
        'Eje iniciado en 200 · Menor barra = menos hogares del tramo 40 omitidos por cada 1.000 (corte junio 2026, 91.782 hogares)</text>'
    )
    parts.append("</svg>")
    return "".join(parts)


def build_shap_ribbon_svg() -> str:
    """Slide 05 — Proportional ribbon of the 4 policy blocks (932 x 74)."""
    segs = [
        (48.9, "Trabajo y educación · 48,9 %", "#176B7B", "#FAF7F0"),
        (33.9, "Demografía y cuidados · 33,9 %", "#B83B4A", "#FAF7F0"),
        (13.0, "Vivienda · 13 %", "#C4831D", "#FAF7F0"),
        (4.3, "4,3 %", "#6C7886", "#FAF7F0"),
    ]
    total = sum(v for v, _, _, _ in segs)
    w = 932.0
    gap = 4.0
    usable = w - gap * (len(segs) - 1)
    x = 0.0
    parts = [
        '<svg viewBox="0 0 932 74" xmlns="http://www.w3.org/2000/svg" '
        'role="img" aria-label="Peso relativo de los cuatro bloques del hogar en el modelo ganador">'
    ]
    for pct, lbl, col, tcol in segs:
        sw = usable * (pct / total)
        parts.append(f'<rect x="{x:.1f}" y="2" width="{sw:.1f}" height="42" rx="5" fill="{col}" />')
        fs = "16" if sw >= 115 else "13"
        parts.append(
            f'<text x="{x + sw/2:.1f}" y="29" text-anchor="middle" font-family="Fira" '
            f'font-size="{fs}" font-weight="700" fill="{tcol}">{html.escape(lbl)}</text>'
        )
        x += sw + gap

    parts.append(
        '<text x="0" y="68" font-family="Fira" font-size="15" font-weight="500" fill="#465464">'
        'Principales señales: 1.º escolaridad adultos · 2.º ocupados · 4.º jefatura femenina · 8.º discapacidad o dependencia</text>'
    )
    parts.append("</svg>")
    return "".join(parts)


def build_html() -> str:
    impact_svg = build_impact_ladder_svg()
    omissions_svg = build_omissions_svg()
    shap_svg = build_shap_ribbon_svg()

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
      font-size: 48px;
      line-height: 1.08;
      font-weight: 800;
      letter-spacing: -0.022em;
      color: #1C2530;
      margin-bottom: 12px;
    }
    h2 {
      font-size: 46px;
      line-height: 1.07;
      font-weight: 800;
      letter-spacing: -0.022em;
      color: #1C2530;
      margin-bottom: 13px;
    }
    .plate h2 { color: #F4F1EA; }

    .lead {
      font-size: 22.5px;
      line-height: 1.38;
      font-weight: 400;
      color: #344150;
      margin-bottom: 18px;
    }
    .plate .lead { color: #CFD7E2; }
    .lead strong { font-weight: 700; color: #1C2530; }
    .plate .lead strong { color: #FFFFFF; }

    /* SLIDE 01 — RSH open sample intro + quiet small SES logo on the right */
    .s1-header-row {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 24px;
      margin-bottom: 6px;
    }
    .s1-title-col { flex: 1; }
    .ses-badge {
      flex-shrink: 0;
      width: 112px;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 6px;
      padding: 8px;
      background: #FFFFFF;
      border: 1px solid #DCD4C4;
      border-radius: 8px;
    }
    .ses-badge img {
      width: 92px;
      height: 92px;
      object-fit: contain;
      display: block;
    }
    .ses-badge span {
      font-size: 11px;
      line-height: 1.2;
      text-align: center;
      color: #5E6B7A;
      font-weight: 600;
    }

    .mod-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 15px;
      margin-bottom: 18px;
    }
    .mod-card {
      background: #F2ECE0;
      border: 1px solid #DCD4C4;
      border-top: 4px solid #176B7B;
      border-radius: 8px;
      padding: 18px 20px;
    }
    .mod-card.c2 { border-top-color: #B83B4A; }
    .mod-card.c3 { border-top-color: #C4831D; }
    .mod-card.c4 { border-top-color: #2C6E52; }
    .mod-title {
      font-size: 20px;
      font-weight: 800;
      color: #1C2530;
      margin-bottom: 6px;
    }
    .mod-desc {
      font-size: 17.5px;
      line-height: 1.35;
      color: #344150;
    }

    .eq-box {
      background: #143C47;
      color: #F4F8FA;
      border-radius: 10px;
      padding: 20px 24px;
      margin-bottom: 18px;
    }
    .eq-kicker {
      font-size: 13.5px;
      font-weight: 700;
      letter-spacing: 0.11em;
      text-transform: uppercase;
      color: #88DCE6;
      margin-bottom: 6px;
    }
    .eq-formula {
      font-size: 23px;
      font-weight: 700;
      color: #FFFFFF;
      margin-bottom: 8px;
    }
    .eq-desc {
      font-size: 17.5px;
      line-height: 1.36;
      color: #D4E6EA;
    }

    .s1-stats {
      display: grid;
      grid-template-columns: 1fr 1fr 1fr;
      gap: 14px;
    }
    .s1-stat {
      background: #F2ECE0;
      border: 1px solid #DCD4C4;
      border-radius: 8px;
      padding: 15px 18px;
    }
    .s1-stat strong {
      display: block;
      font-size: 30px;
      font-weight: 800;
      color: #176B7B;
      line-height: 1.1;
      margin-bottom: 4px;
    }
    .s1-stat span {
      font-size: 16px;
      line-height: 1.3;
      color: #344150;
      font-weight: 500;
    }

    /* Shared editorial components */
    .panel {
      background: #F2ECE0;
      border: 1px solid #DCD4C4;
      border-radius: 10px;
      padding: 20px 22px;
    }
    .kpi-grid-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 18px;
      margin-top: 20px;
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
      padding: 22px 22px;
    }
    .kpi-card.alert { border-top-color: #B83B4A; }
    .kpi-card.ochre { border-top-color: #C4831D; }
    .kpi-num {
      font-size: 42px;
      line-height: 1.06;
      font-weight: 800;
      color: #176B7B;
      letter-spacing: -0.02em;
      margin-bottom: 8px;
    }
    .kpi-card.alert .kpi-num { color: #B83B4A; }
    .kpi-card.ochre .kpi-num { color: #A66A0D; }
    .kpi-lbl {
      font-size: 18.5px;
      line-height: 1.34;
      color: #2E3B4A;
      font-weight: 500;
    }

    /* Dark plate (Slide 03) */
    .plate .kpi-card {
      background: #141C2B;
      border: 1px solid #26354E;
      border-top: 4px solid #64D8E9;
      padding: 18px 18px;
    }
    .plate .kpi-card.amber { border-top-color: #E8A66D; }
    .plate .kpi-card.green { border-top-color: #6CE5B1; }
    .plate .kpi-num { color: #64D8E9; font-size: 38px; }
    .plate .kpi-card.amber .kpi-num { color: #E8A66D; }
    .plate .kpi-card.green .kpi-num { color: #6CE5B1; }
    .plate .kpi-lbl { color: #CFD7E2; font-size: 17px; }

    .fig-frame {
      background: #111827;
      border: 1.5px solid #2A3A54;
      border-radius: 10px;
      padding: 12px 12px 10px;
    }
    .fig-frame img {
      width: 100%;
      height: 416px;
      object-fit: contain;
      display: block;
      border-radius: 6px;
      background: #0F141D;
    }
    .fig-legend {
      display: grid;
      grid-template-columns: 1fr 1fr 1fr;
      gap: 10px;
      margin-top: 8px;
      padding-top: 8px;
      border-top: 1px solid #25334A;
      font-size: 15.5px;
      color: #C2CDDC;
    }
    .fig-legend strong { color: #FFFFFF; }

    /* Slide 05 compact glassbox + rule + limits + CTA */
    .case-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 14px;
      margin-top: 14px;
      margin-bottom: 14px;
    }
    .case-card {
      background: #F2ECE0;
      border: 1px solid #D8D0C0;
      border-radius: 9px;
      padding: 15px 18px;
      display: flex;
      flex-direction: column;
      gap: 7px;
    }
    .case-card.hit { border-top: 4px solid #2C6E52; }
    .case-card.miss { border-top: 4px solid #B83B4A; }
    .case-head {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
    }
    .case-tag {
      font-size: 13px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      padding: 3px 9px;
      border-radius: 4px;
    }
    .hit .case-tag { background: #DCEEE5; color: #1E563E; }
    .miss .case-tag { background: #F5DCDE; color: #962634; }
    .case-score {
      font-size: 30px;
      font-weight: 800;
      letter-spacing: -0.02em;
    }
    .hit .case-score { color: #2C6E52; }
    .miss .case-score { color: #B83B4A; }
    .case-body {
      font-size: 16.5px;
      line-height: 1.34;
      color: #2B3746;
    }
    .case-body strong { color: #1C2530; }
    .case-verdict {
      margin-top: auto;
      padding-top: 7px;
      border-top: 1px solid #D5CEC0;
      font-size: 15.5px;
      line-height: 1.3;
      font-weight: 700;
    }
    .hit .case-verdict { color: #1E563E; }
    .miss .case-verdict { color: #962634; }

    .closing-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 14px;
      margin-bottom: 16px;
    }
    .closing-box {
      background: #F5F0E5;
      border: 1px solid #DDD6C7;
      border-left: 4px solid #176B7B;
      border-radius: 0 8px 8px 0;
      padding: 15px 18px;
      font-size: 16px;
      line-height: 1.35;
      color: #2E3B4A;
    }
    .closing-box.lim { border-left-color: #C4831D; }
    .closing-title {
      font-size: 17px;
      font-weight: 800;
      color: #176B7B;
      margin-bottom: 6px;
    }
    .closing-box.lim .closing-title { color: #9D6309; }
    .closing-box p + p { margin-top: 6px; }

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
      font-size: 23.5px;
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

    /* Footer takeaway + scientific note */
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
      font-size: 20.5px;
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
<title>Muestra RSH y optimización bayesiana en R · 3 Cucharadas</title>
<style>{css}</style>
</head>
<body>

<!-- SLIDE 01: RSH OPEN SAMPLE INTRO + QUIET SES LOGO ON RIGHT -->
<section class="slide paper" data-page="1">
  <header class="masthead">
    <span class="brand">3 Cucharadas · Datos abiertos y modelos en R</span>
    <span class="folio">01 / 05</span>
  </header>
  <div class="s1-header-row">
    <div class="s1-title-col">
      <div class="kicker">Muestra pública del Registro Social de Hogares (BIDAT)</div>
      <h1>Un laboratorio abierto para estudiar hogares y probar modelos en R</h1>
    </div>
    <div class="ses-badge">
      <img src="assets/logo-ses.png" alt="Logo Subsecretaría de Evaluación Social">
      <span>Datos abiertos BIDAT · CC BY</span>
    </div>
  </div>
  <p class="lead">A través del portal abierto <strong>BIDAT</strong>, el Ministerio de Desarrollo Social y Familia y la Subsecretaría de Evaluación Social publican una muestra estratificada del 1 % del <strong>Registro Social de Hogares</strong>: sin exponer identidades ni ingresos, conserva cuatro módulos clave del formulario real.</p>
  <div class="mod-grid">
    <div class="mod-card">
      <div class="mod-title">Trabajo y educación</div>
      <div class="mod-desc">Situación laboral de cada integrante, años de escolaridad (0 a 21), nivel educativo y asistencia escolar.</div>
    </div>
    <div class="mod-card c2">
      <div class="mod-title">Demografía y cuidados</div>
      <div class="mod-desc">Tamaño del hogar, tramos de edad, sexo, jefatura, nacionalidad y presencia de discapacidad o dependencia.</div>
    </div>
    <div class="mod-card c3">
      <div class="mod-title">Vivienda y servicios</div>
      <div class="mod-desc">Tipo de vivienda, tenencia del sitio y la vivienda, dormitorios ocupados, agua potable y alcantarillado o baño.</div>
    </div>
    <div class="mod-card c4">
      <div class="mod-title">Territorio y tramo oficial</div>
      <div class="mod-desc">Las 16 regiones, zona urbana o rural y el tramo de Calificación Socioeconómica (del 40 al 100).</div>
    </div>
  </div>
  <div class="eq-box">
    <div class="eq-kicker">Pregunta científica del estudio</div>
    <div class="eq-formula">Tramo del hogar ≈ f( Demografía y cuidados, Trabajo, Vivienda, Territorio )</div>
    <div class="eq-desc">Usé esta muestra para estimar el tramo sin mirar ingresos (<em>proxy means test</em>) y probar en R mi propia hipótesis: cuánto aporta la optimización bayesiana frente a estrategias más simples al ajustar un modelo de árboles.</div>
  </div>
  <div class="s1-stats">
    <div class="s1-stat"><strong>91.578</strong><span>hogares en dic. 2025 (171.032 personas)</span></div>
    <div class="s1-stat"><strong>91.782</strong><span>hogares en jun. 2026 (segundo corte)</span></div>
    <div class="s1-stat"><strong>12.500</strong><span>ajustes de LightGBM (5 afinadores × 10 semillas)</span></div>
  </div>
  <footer class="slide-foot">
    <div class="takeaway">Recorrido de esta síntesis: especificación de la ecuación, funcionamiento de Bayes en R, evaluación fuera de muestra y radiografía del modelo ganador.</div>
    <div class="sci-note">Cristián Labra Olivares · Datos públicos CC BY (MDSF / Subsecretaría de Evaluación Social, BIDAT) · Código reproducible en R 4.5.3.</div>
  </footer>
</section>

<!-- SLIDE 02: SPECIFICATION & FUNCTIONAL FORM FIRST -->
<section class="slide paper" data-page="2">
  <header class="masthead">
    <span class="brand">3 Cucharadas · Especificación y forma funcional</span>
    <span class="folio">02 / 05</span>
  </header>
  <div class="kicker">1 · Antes de ajustar hiperparámetros</div>
  <h2>La ecuación y el tipo de modelo pesan mucho más que el afinador</h2>
  <p class="lead">Antes de comparar algoritmos de búsqueda, separé tres efectos en orden de magnitud: retirar un indicador de bienes de alto valor ligado a la regla oficial del Estado, cambiar de modelos lineales a árboles de gradiente (LightGBM) y afinar sus hiperparámetros.</p>
  <div class="panel">
    {impact_svg}
  </div>
  <div class="kpi-grid-2">
    <div class="kpi-card">
      <div class="kpi-num">256 → 238</div>
      <div class="kpi-lbl">Hogares del tramo 40 omitidos por cada 1.000 en diciembre al pasar de regresión lineal a árboles afinados (247 → 224 en junio).</div>
    </div>
    <div class="kpi-card alert">
      <div class="kpi-num">4× a 10×</div>
      <div class="kpi-lbl">Peso de una sola columna ligada a la regla oficial frente a toda la búsqueda de hiperparámetros: auditar las variables va siempre primero.</div>
    </div>
  </div>
  <footer class="slide-foot">
    <div class="takeaway">Cambiar de forma lineal a árboles de gradiente explica casi toda la mejora útil en el ordenamiento de hogares.</div>
    <div class="sci-note">Evidencia: concordancia de rangos (tau-b de Kendall) en la muestra reservada de dic. 2025 (18.319 hogares). Salto a árboles vs. regresión lineal: +0,0333 (IC 95 % bootstrap: +0,0299 a +0,0367); vs. logit ordenado: +0,0306.</div>
  </footer>
</section>

<!-- SLIDE 03: HOW BAYES SEARCHES + PLATEAU GEOMETRY (DARK PLATE) -->
<section class="slide plate" data-page="3">
  <header class="masthead">
    <span class="brand">3 Cucharadas · Optimización bayesiana en R</span>
    <span class="folio">03 / 05</span>
  </header>
  <div class="kicker">2 · Cómo funciona el algoritmo sobre este terreno</div>
  <h2>Bayes apunta 4 veces mejor, pero la meseta buena es ancha</h2>
  <p class="lead">Con presupuesto fijo de 50 intentos, la optimización bayesiana construye un mapa probabilístico del error después de cada prueba y evita zonas malas. Al mapear por fuerza bruta las dos perillas principales se entiende por qué todas las estrategias llegan rápido:</p>
  <div class="fig-frame">
    <img src="assets/fig2-surrogate-dark.png" alt="Mapa de tres paneles: error estimado por Bayes, incertidumbre restante y mapa real de 156 configuraciones">
    <div class="fig-legend">
      <span><strong>1. Error esperado:</strong> amarillo indica zona de menor error.</span>
      <span><strong>2. Incertidumbre:</strong> se reduce alrededor de cada punto medido.</span>
      <span><strong>3. Mapa real oculto:</strong> 37 de 156 casillas igualan al óptimo.</span>
    </div>
  </div>
  <div class="kpi-grid-3">
    <div class="kpi-card">
      <div class="kpi-num">67,0 %</div>
      <div class="kpi-lbl">de los intentos de Bayes cayeron en la zona buena, frente a <strong>18,3 %</strong> sin adaptación.</div>
    </div>
    <div class="kpi-card amber">
      <div class="kpi-num">92,5 %</div>
      <div class="kpi-lbl">de la importancia relativa se concentra en una sola perilla: la velocidad de aprendizaje.</div>
    </div>
    <div class="kpi-card green">
      <div class="kpi-num">23,7 %</div>
      <div class="kpi-lbl">del tablero real (37 de 156 pruebas) empata con la mejor configuración.</div>
    </div>
  </div>
  <footer class="slide-foot">
    <div class="takeaway">Cuando casi 1 de cada 5 pruebas sin memoria ya aterriza en la meseta buena, las cinco estrategias convergen antes del intento 15.</div>
    <div class="sci-note">Carrera replicada en R 4.5.3 (tidymodels + mlr3mbo): 5 estrategias × 10 semillas × 50 pruebas × 5 folds (2.500 evaluaciones válidas, 12.500 ajustes sin folds caídos).</div>
  </footer>
</section>

<!-- SLIDE 04: OUT-OF-SAMPLE EVALUATION -->
<section class="slide paper" data-page="4">
  <header class="masthead">
    <span class="brand">3 Cucharadas · Evaluación fuera de muestra</span>
    <span class="folio">04 / 05</span>
  </header>
  <div class="kicker">3 · Hogares reservados y segundo corte (junio 2026)</div>
  <h2>Afinar evita el sobreajuste, pero los afinadores empatan fuera de muestra</h2>
  <p class="lead">Reentrené los 50 modelos ganadores y los evalué en <strong>18.319 hogares nuevos</strong> de diciembre y en el corte de <strong>junio de 2026</strong> (91.782 hogares). Afinar corrige la caída del modelo grande sin afinar, mientras las cinco estrategias cierran en el mismo nivel.</p>
  <div class="panel">
    {omissions_svg}
  </div>
  <div class="kpi-grid-2">
    <div class="kpi-card ochre">
      <div class="kpi-num">0,005–0,007</div>
      <div class="kpi-lbl">Ventaja mínima de Bayes en validación cruzada (RMSE), del mismo orden que el ruido de particionar los datos en folds.</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-num">p ≥ 0,10</div>
      <div class="kpi-lbl">Prueba de Wilcoxon entre los 10 pares en junio de 2026 (y p ≥ 0,21 para Bayes en dic.): brecha menor a 1 hogar por 1.000.</div>
    </div>
  </div>
  <footer class="slide-foot">
    <div class="takeaway">La precisión adicional de Bayes dentro de validación cruzada no produjo un ganador consistente en hogares nuevos.</div>
    <div class="sci-note">Hogares del tramo 40 omitidos bajo cobertura fija. No detectar diferencia con 10 semillas no prueba equivalencia formal, pero acota la distancia operativa entre estrategias.</div>
  </footer>
</section>

<!-- SLIDE 05: GLASSBOX ON RSH + PRACTICAL FRONTIER + LIMITS + CTA -->
<section class="slide paper" data-page="5">
  <header class="masthead">
    <span class="brand">3 Cucharadas · Interpretabilidad y frontera práctica</span>
    <span class="folio">05 / 05</span>
  </header>
  <div class="kicker">4 · Qué señales usa el modelo y cuándo conviene Bayes</div>
  <h2>Radiografía del modelo ganador y límites del ejercicio</h2>
  <p class="lead">Al descomponer el mejor modelo sobre <strong>18.319 hogares</strong> (TreeSHAP exacto), trabajo y educación más demografía y cuidados concentran 82,8 % de la atribución. Dos hogares reales del tramo 40 (regla fija de mediana; corte <strong>43,10</strong>) ilustran cómo opera:</p>
  <div class="panel" style="padding: 15px 18px;">
    {shap_svg}
  </div>
  <div class="case-grid">
    <div class="case-card hit">
      <div class="case-head">
        <span class="case-tag">Caso A · Acertado</span>
        <span class="case-score">27,18</span>
      </div>
      <div class="case-body"><strong>Adulto mayor (65+) solo, sin empleo, 6 años de estudio.</strong> Escolaridad (−6,81) y cero ocupados (−6,09) empujan desde la media base (44,62) por debajo del corte.</div>
      <div class="case-verdict">Entra al tramo 40 (&lt; 43,10) con señales alineadas.</div>
    </div>
    <div class="case-card miss">
      <div class="case-head">
        <span class="case-tag">Caso C · Omitido</span>
        <span class="case-score">53,16</span>
      </div>
      <div class="case-body"><strong>Hombre extranjero (25–44) solo, ocupado, en pieza arrendada.</strong> Vivir solo (+3,03) y trabajar (+5,47) superan los factores de vulnerabilidad al no observarse ingresos ni formalidad.</div>
      <div class="case-verdict">Queda fuera (&gt; 43,10). LIME invirtió ocupación (−6,93 vs. +1,06).</div>
    </div>
  </div>
  <div class="closing-grid">
    <div class="closing-box">
      <div class="closing-title">Cuándo sí y cuándo no usar Bayes</div>
      <p><strong>Usa Bayes</strong> cuando cada ajuste demora varios minutos u horas, el modelo tiene alta afinabilidad (valles estrechos) y evalúas en serie.</p>
      <p><strong>Usa hipercubo latino o búsqueda aleatoria</strong> cuando cada ajuste demora segundos, tienes núcleos en paralelo y la meseta es ancha (ganancia aquí: 0,075 RMSE).</p>
    </div>
    <div class="closing-box lim">
      <div class="closing-title">Límites explícitos del estudio</div>
      <p><strong>Alcance:</strong> una base tabular (~73.000 hogares) y 50 pruebas; las muestras de prueba se revisaron una sola vez en depuración previa y junio puede repetir hogares.</p>
      <p><strong>Epistemología:</strong> TreeSHAP y LIME no estiman causalidad, y ningún proxy reemplaza los registros reales de ingreso (~239 omitidos por cada 1.000).</p>
    </div>
  </div>
  <div class="cta-banner">
    <div>
      <div class="cta-kicker">Artículo completo · Videos HD · Código reproducible en R</div>
      <div class="cta-title">Te invito a replicar este protocolo en tus propios casos de uso</div>
      <div class="cta-sub">Incluye las 7 figuras, animaciones paso a paso y descarga directa de la muestra RSH en BIDAT (español e inglés).</div>
    </div>
    <a class="cta-btn" href="{ARTICLE_URL}">3cucharadas.cl →</a>
  </div>
</section>

</body>
</html>
"""
    return html_doc


def verify_source_quotes() -> list[str]:
    text = POST_PATH.read_text(encoding="utf-8")
    text_n = norm(text)
    return [q for q in VERIFIED_SOURCE_QUOTES if norm(q) not in text_n]


def verify_pdf(pdf_path: Path, expected_pages: int = 5) -> dict:
    r = PdfReader(pdf_path)
    errors: list[str] = []
    if len(r.pages) != expected_pages:
        errors.append(f"PAGE_COUNT:{len(r.pages)}!={expected_pages}")
    for i, page in enumerate(r.pages):
        w, h = float(page.mediabox.width), float(page.mediabox.height)
        if abs(w - 810.0) > 0.3 or abs(h - 1012.5) > 0.3:
            errors.append(f"PAGE_SIZE:{i+1}:{w}x{h}")
        if not (page.extract_text() or "").strip():
            errors.append(f"RASTER_ONLY:{i+1}")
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
    for q in verify_source_quotes():
        errors.append(f"SOURCE_QUOTE_MISSING:{q}")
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
        "logo-ses.png",
        "fig2-surrogate-dark.png",
        "FiraSans-Regular.ttf",
        "FiraSans-Medium.ttf",
        "FiraSans-SemiBold.ttf",
        "FiraSans-Bold.ttf",
        "FiraSans-ExtraBold.ttf",
    ]
    missing = [a for a in required if not (ASSETS_DIR / a).is_file()]
    if missing:
        raise FileNotFoundError(f"Missing assets: {missing}")

    pw_mod = str(Path("/home/ende/Descargas/programaciones/penta-agent/tools/playwright-local-mcp/node_modules/playwright-core"))
    browsers = sorted((Path.home() / ".agent-browser/browsers").glob("chrome-*/chrome"))
    chrome_bin = os.environ.get("CHROMIUM_PATH") or (str(browsers[-1]) if browsers else None)
    if not Path(pw_mod).exists() or not chrome_bin or not Path(chrome_bin).exists():
        raise RuntimeError(f"Missing playwright ({pw_mod}) or chromium ({chrome_bin})")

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
        "/Title": "Muestra pública del RSH y optimización bayesiana en R · 3 Cucharadas",
        "/Author": "Cristián Labra Olivares",
        "/Subject": "Carrusel LinkedIn editorial 5 láminas · Muestra RSH BIDAT y optimización bayesiana en R",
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
        "layout": "editorial-claro-5-slides-rsh-ses",
        "title": "Muestra pública del RSH y optimización bayesiana en R",
        "lang": "es",
        "voice": "primera-persona-singular-pedagogico-sin-ganchos-ia",
        "source": str(POST_PATH.relative_to(REPO)),
        "url": ARTICLE_URL,
        "slides": [
            {"id": "01", "kind": "cover", "title": "Un laboratorio abierto para estudiar hogares y probar modelos en R"},
            {"id": "02", "kind": "chart", "title": "La ecuación y el tipo de modelo pesan mucho más que el afinador"},
            {"id": "03", "kind": "diagram", "title": "Bayes apunta 4 veces mejor, pero la meseta buena es ancha"},
            {"id": "04", "kind": "chart", "title": "Afinar evita el sobreajuste, pero los afinadores empatan fuera de muestra"},
            {"id": "05", "kind": "cta", "title": "Radiografía del modelo ganador y límites del ejercicio"},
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
            "Tono estrictamente científico y pedagógico en español de Chile (primera persona singular + tuteo sobrio), sin ganchos tipo IA",
            "Lámina 01 presenta la muestra pública del RSH (BIDAT) con logo pequeño de la Subsecretaría de Evaluación Social (SES) a la derecha como reconocimiento discreto",
            "Cero comentarios <!-- CLAIM --> en el post canónico; 24 citas/cifras verificadas directamente contra el borrador ES",
        ],
        "assets": assets_hashes,
    }
    (LINKEDIN_DIR / "source-lock.json").write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    summary = {
        "passed": bool(dom_rep.get("passed") and pdf_rep.get("passed")),
        "pdf": str(pdf_path),
        "dom": dom_rep,
        "pdf_report": pdf_rep,
        "slides_png": sorted(str(p) for p in slides_dir.glob("slide-*.png")),
    }
    (OUT_DIR / "verify-report.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if not summary["passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
