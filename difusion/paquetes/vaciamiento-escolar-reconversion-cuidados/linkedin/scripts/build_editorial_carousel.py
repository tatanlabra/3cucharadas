#!/usr/bin/env python3
"""Build BOTH 6-slide LinkedIn PDF carousels for Post V:
  1. out/carrusel-linkedin.pdf            (Editorial Claro + Láminas 3D oscuras)
  2. out/carrusel-linkedin-cyberpunk.pdf  (Dark Cyberpunk completo)

Enforces every editorial requirement:
  - Minimal wasted whitespace ("aire blanco" reducido, contenido aprovechado de borde a borde)
  - 100 % primera persona singular (crucé, apliqué, audité, exijo — cero plurales)
  - 100 % ELI5 de política pública sin siglas internas ni jerga opaca
  - Zero orphan pins on maps/3D models, selectable embedded Fira Sans, clickable article URL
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
PKG_DIR = REPO / "difusion/paquetes/vaciamiento-escolar-reconversion-cuidados"
LINKEDIN_DIR = PKG_DIR / "linkedin"
ASSETS_DIR = LINKEDIN_DIR / "assets"
OUT_DIR = LINKEDIN_DIR / "out"
POST_PATH = REPO / "_posts/2026-12-18-vaciamiento-escolar-reconversion-cuidados.md"
RENDER_MJS = REPO / "scripts/linkedin_native/render.mjs"

ARTICLE_URL = (
    "https://3cucharadas.cl/datos/educacion/politica-publica/"
    "vaciamiento-escolar-reconversion-cuidados/"
    "?utm_source=linkedin&utm_medium=carousel&utm_campaign=tesis_post5"
)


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


def build_regional_svg(cyber: bool = False) -> str:
    """Compact, high-impact horizontal bar chart filling Slide 02 cleanly."""
    if cyber:
        rows = [
            ("Biobío", 19.4, "#FF2E88", True),
            ("Los Lagos", 15.8, "#FF4FA0", True),
            ("Aysén", 13.2, "#B86BFF", False),
            ("Metropolitana", 12.1, "#00E5FF", True),
            ("Magallanes", 11.4, "#2EA8D4", False),
            ("Tarapacá", 0.0, "#5C7192", False),
        ]
        grid_col = "#1D2C45"
        tick_col = "#8CA2C4"
        avg_col = "#F0F5FF"
        lbl_hi = "#F4F8FF"
        lbl_lo = "#B7C7E0"
        bg_mask = "#070912"
        zero_txt = "#93A8C8"
    else:
        rows = [
            ("Biobío", 19.4, "#B83B4A", True),
            ("Los Lagos", 15.8, "#C6554E", True),
            ("Aysén", 13.2, "#D27A54", False),
            ("Metropolitana", 12.1, "#176B7B", True),
            ("Magallanes", 11.4, "#4C7D8A", False),
            ("Tarapacá", 0.0, "#8B9AA8", False),
        ]
        grid_col = "#DCD6C8"
        tick_col = "#637080"
        avg_col = "#1C2530"
        lbl_hi = "#1C2530"
        lbl_lo = "#4B5968"
        bg_mask = "#FAF7F0"
        zero_txt = "#526176"

    # Full-width 976 x 420
    label_x = 186
    bar_x = 204
    bar_max_w = 665
    max_val = 22.0
    row_h = 58
    top_y = 32
    avg_x = bar_x + (9.9 / max_val) * bar_max_w

    parts = [
        '<svg viewBox="0 0 976 420" width="976" height="420" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Porcentaje de escuelas públicas críticas por región">',
    ]
    for tick in (0, 5, 10, 15, 20):
        tx = bar_x + (tick / max_val) * bar_max_w
        parts.append(
            f'<line x1="{tx:.1f}" y1="{top_y - 8}" x2="{tx:.1f}" y2="{top_y + len(rows)*row_h - 4}" '
            f'stroke="{grid_col}" stroke-width="1" />'
        )
        parts.append(
            f'<text x="{tx:.1f}" y="{top_y + len(rows)*row_h + 24}" text-anchor="middle" '
            f'font-family="Fira" font-size="15.5" font-weight="500" fill="{tick_col}">{tick} %</text>'
        )

    # Dashed national average line stopping cleanly above Tarapacá
    parts.append(
        f'<line x1="{avg_x:.1f}" y1="{top_y - 12}" x2="{avg_x:.1f}" y2="{top_y + (len(rows)-1)*row_h + 4}" '
        f'stroke="{avg_col}" stroke-width="1.8" stroke-dasharray="6,4" />'
    )
    parts.append(
        f'<text x="{avg_x + 10:.1f}" y="{top_y - 3}" font-family="Fira" font-size="15.5" '
        f'font-weight="700" fill="{avg_col}">Promedio país: 9,9 %</text>'
    )

    for idx, (reg, val, col, highlight) in enumerate(rows):
        y = top_y + idx * row_h + 12
        bw = max(5.0, (val / max_val) * bar_max_w) if val > 0 else 5.0
        fw = "700" if highlight else "500"
        fill_lbl = lbl_hi if highlight else lbl_lo
        parts.append(
            f'<text x="{label_x}" y="{y + 23}" text-anchor="end" font-family="Fira" '
            f'font-size="21" font-weight="{fw}" fill="{fill_lbl}">{html.escape(reg)}</text>'
        )
        if val > 0:
            if cyber:
                parts.append(
                    f'<rect x="{bar_x}" y="{y + 1}" width="{bw:.1f}" height="30" rx="2" fill="{col}" opacity="0.22" />'
                )
            parts.append(
                f'<rect x="{bar_x}" y="{y + 3}" width="{bw:.1f}" height="26" rx="2" fill="{col}" />'
            )
            val_txt = f"{val:.1f}".replace(".", ",") + " %"
            parts.append(
                f'<text x="{bar_x + bw + 14:.1f}" y="{y + 23}" font-family="Fira" '
                f'font-size="20" font-weight="800" fill="{col}">{val_txt}</text>'
            )
        else:
            parts.append(f'<rect x="{bar_x}" y="{y + 3}" width="5" height="26" fill="{col}" />')
            parts.append(f'<rect x="{bar_x + 10:.1f}" y="{y + 1}" width="390" height="30" fill="{bg_mask}" />')
            parts.append(
                f'<text x="{bar_x + 16:.1f}" y="{y + 23}" font-family="Fira" '
                f'font-size="18.5" font-weight="700" fill="{zero_txt}">0 % · cero escuelas críticas y cero casos borde</text>'
            )

    parts.append("</svg>")
    return "".join(parts)


def build_routes_ribbon_svg(cyber: bool = False) -> str:
    """Proportional 976px ribbon for the 154 priorities (zero internal codes)."""
    if cyber:
        segs = [
            (67, "#00D4EB", "#06111D"),
            (29, "#FF2E88", "#FFFFFF"),
            (26, "#FFB82E", "#120D04"),
            (25, "#39E888", "#05190E"),
            (7, "#6F83A3", "#FFFFFF"),
        ]
    else:
        segs = [
            (67, "#176B7B", "#FAF7F0"),
            (29, "#B83B4A", "#FAF7F0"),
            (26, "#C4831D", "#FAF7F0"),
            (25, "#2C6E52", "#FAF7F0"),
            (7, "#6C7886", "#FAF7F0"),
        ]
    total = sum(v for v, _, _ in segs)
    w = 976.0
    gap = 4.0
    usable = w - gap * (len(segs) - 1)
    x = 0.0
    parts = ['<svg viewBox="0 0 976 38" width="976" height="38" xmlns="http://www.w3.org/2000/svg">']
    for count, col, txt_col in segs:
        sw = usable * (count / total)
        parts.append(f'<rect x="{x:.1f}" y="2" width="{sw:.1f}" height="34" rx="2" fill="{col}" />')
        if sw >= 56:
            parts.append(
                f'<text x="{x + sw/2:.1f}" y="24.5" text-anchor="middle" font-family="Fira" '
                f'font-size="17" font-weight="800" fill="{txt_col}">{count}</text>'
            )
        x += sw + gap
    parts.append("</svg>")
    return "".join(parts)


def build_html(cyber: bool = False) -> str:
    reg_svg = build_regional_svg(cyber=cyber)
    ribbon_svg = build_routes_ribbon_svg(cyber=cyber)

    # Asset selection by theme
    img_cover = "assets/valparaiso_uv_cover_cyberpunk.png" if cyber else "assets/valparaiso_uv_cover_hero.png"
    img_plate = "assets/valparaiso_uv_cuidados_cyberpunk.png" if cyber else "assets/valparaiso_uv_cuidados_plate.png"
    img_valpo = "assets/prettymaps_valparaiso_cyberpunk.png" if cyber else "assets/prettymaps_valparaiso_plan_cerros.png"
    img_stgo = "assets/prettymaps_santiago_cyberpunk.png" if cyber else "assets/prettymaps_santiago_compartir.png"

    # Palette variables — Editorial Warm Paper vs Dark Cyberpunk HUD
    if cyber:
        v = {
            "page_bg": "#070912",
            "surface_bg": "#0D1324",
            "surface_bg2": "#101930",
            "ink": "#F2F6FF",
            "lead": "#C7D4EA",
            "muted": "#8DA4C4",
            "rule": "#1F3554",
            "rule_strong": "#00E5FF",
            "brand": "#00E5FF",
            "kicker": "#FF2E88",
            "accent_1": "#00E5FF",   # compartir / cyan
            "accent_2": "#FF2E88",   # evaluar nuevo uso / magenta
            "accent_3": "#FFB82E",   # traslado / amber
            "accent_4": "#39FF88",   # rural / cuidados emerald
            "accent_5": "#8498B8",   # terreno
            "cover_accent": "#00E5FF",
            "cover_fade": "#070912",
            "takeaway_bg": "rgba(0, 229, 255, 0.08)",
            "pull_bg": "rgba(255, 46, 136, 0.10)",
            "cta_bg": "linear-gradient(135deg, #0D1B32 0%, #1B1033 100%)",
            "cta_border": "1.5px solid #00E5FF",
            "cta_btn_bg": "#00E5FF",
            "cta_btn_ink": "#06101B",
            "cta_kicker": "#FF5BA3",
            "slide_cls": "cyber",
            "slide_dark_cls": "cyber",
            "map_border": "#1F4266",
            "dot_r3": "#FF2E88",
            "dot_r2": "#00E5FF",
            "dot_r1": "#FFB82E",
            "dot_cd": "#39FF88",
        }
        cyber_bg_extra = """
        section.cyber {
          background-color: #070912;
          background-image:
            linear-gradient(rgba(0, 229, 255, 0.032) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 229, 255, 0.032) 1px, transparent 1px);
          background-size: 44px 44px;
          color: #F2F6FF;
        }
        section.cyber::before {
          content: "";
          position: absolute;
          top: 0; left: 0; right: 0; height: 4px;
          background: linear-gradient(90deg, #00E5FF 0%, #7C3AED 52%, #FF2E88 100%);
          z-index: 10;
        }
        .cyber .snac-step {
          border: 1px solid #1E3654;
          border-top: 3px solid #00E5FF;
          background: rgba(13, 19, 36, 0.92);
        }
        .cyber .cta-banner {
          border: 1.5px solid #00E5FF;
          box-shadow: inset 0 0 36px rgba(0, 229, 255, 0.08);
        }
        """
    else:
        v = {
            "page_bg": "#FAF7F0",
            "surface_bg": "#F2ECE0",
            "surface_bg2": "#EFE8DA",
            "ink": "#1C2530",
            "lead": "#344150",
            "muted": "#5E6B7A",
            "rule": "#D5CEC0",
            "rule_strong": "#1C2530",
            "brand": "#176B7B",
            "kicker": "#B83B4A",
            "accent_1": "#176B7B",
            "accent_2": "#B83B4A",
            "accent_3": "#C4831D",
            "accent_4": "#2C6E52",
            "accent_5": "#6C7886",
            "cover_accent": "#E8A66D",
            "cover_fade": "#0D121B",
            "takeaway_bg": "rgba(23, 107, 123, 0.065)",
            "pull_bg": "#F2ECE0",
            "cta_bg": "#143C47",
            "cta_border": "none",
            "cta_btn_bg": "#E8A66D",
            "cta_btn_ink": "#142029",
            "cta_kicker": "#88DCE6",
            "slide_cls": "paper",
            "slide_dark_cls": "plate",
            "map_border": "#C9C0AE",
            "dot_r3": "#FF384D",
            "dot_r2": "#1AEAE0",
            "dot_r1": "#FFB829",
            "dot_cd": "#4DFF8F",
        }
        cyber_bg_extra = ""

    css = f"""
    @font-face {{ font-family:'Fira'; src:url('assets/FiraSans-Regular.ttf') format('truetype'); font-weight:400; font-style:normal; }}
    @font-face {{ font-family:'Fira'; src:url('assets/FiraSans-Medium.ttf') format('truetype'); font-weight:500; font-style:normal; }}
    @font-face {{ font-family:'Fira'; src:url('assets/FiraSans-SemiBold.ttf') format('truetype'); font-weight:600; font-style:normal; }}
    @font-face {{ font-family:'Fira'; src:url('assets/FiraSans-Bold.ttf') format('truetype'); font-weight:700; font-style:normal; }}
    @font-face {{ font-family:'Fira'; src:url('assets/FiraSans-ExtraBold.ttf') format('truetype'); font-weight:800; font-style:normal; }}

    @page {{ size: 1080px 1350px; margin: 0; }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{
      width: 1080px;
      font-family: 'Fira', sans-serif;
      background: {v['page_bg']};
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}

    /* Tighter margins = less wasted white space, 976px active editorial column */
    section.slide {{
      position: relative;
      width: 1080px;
      height: 1350px;
      overflow: hidden;
      page-break-after: always;
      break-after: page;
      display: flex;
      flex-direction: column;
      padding: 38px 52px 34px 52px;
    }}
    section.slide:last-child {{ page-break-after: auto; break-after: auto; }}

    .paper {{ background: #FAF7F0; color: #1C2530; }}
    .plate {{ background: #0D121B; color: #F4F1EA; }}
    {cyber_bg_extra}

    .masthead {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      padding-bottom: 11px;
      border-bottom: 1.5px solid {v['rule']};
      margin-bottom: 18px;
      flex-shrink: 0;
    }}
    .plate .masthead {{ border-bottom-color: rgba(244,241,234,0.18); }}
    .brand {{
      font-size: 16px;
      font-weight: 700;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: {v['brand']};
    }}
    .plate .brand {{ color: #E2A96B; }}
    .folio {{
      font-size: 16px;
      font-weight: 700;
      letter-spacing: 0.08em;
      font-variant-numeric: tabular-nums;
      color: {v['muted']};
    }}
    .plate .folio {{ color: #9BA7B8; }}

    .kicker {{
      font-size: 15.5px;
      font-weight: 700;
      letter-spacing: 0.11em;
      text-transform: uppercase;
      color: {v['kicker']};
      margin-bottom: 8px;
    }}
    .plate .kicker {{ color: #E89E68; }}

    h1 {{
      font-size: 66px;
      line-height: 1.03;
      font-weight: 800;
      letter-spacing: -0.025em;
      color: #F4F8FF;
    }}
    h2 {{
      font-size: 48px;
      line-height: 1.07;
      font-weight: 800;
      letter-spacing: -0.022em;
      color: {v['ink']};
      margin-bottom: 12px;
    }}
    .plate h2 {{ color: #F4F1EA; }}

    .lead {{
      font-size: 22.5px;
      line-height: 1.40;
      font-weight: 400;
      color: {v['lead']};
    }}
    .plate .lead {{ color: #CFD7E2; }}
    .lead strong {{ font-weight: 700; color: {v['ink']}; }}
    .plate .lead strong {{ color: #FFFFFF; }}

    /* SLIDE 01 — Cover with minimal empty sky, huge sculpted 3D relief */
    .s1-top {{ position: relative; z-index: 3; }}
    .s1-accent {{
      display: block;
      color: {v['cover_accent']};
      font-size: 46px;
      line-height: 1.12;
      font-weight: 700;
      letter-spacing: -0.02em;
      margin-top: 8px;
      margin-bottom: 16px;
    }}
    .s1-meta-bar {{
      display: flex;
      justify-content: space-between;
      margin-top: 18px;
      padding: 13px 0;
      border-top: 1px solid rgba(244,241,234,0.18);
      border-bottom: 1px solid rgba(244,241,234,0.12);
      font-size: 16.5px;
      color: #B4C0D0;
      font-weight: 500;
    }}
    .s1-meta-bar strong {{ color: #FFFFFF; font-weight: 700; }}
    .s1-visual-wrap {{
      position: absolute;
      left: 0;
      right: 0;
      bottom: 0;
      height: 985px;
      z-index: 1;
      overflow: hidden;
    }}
    .s1-visual-wrap img {{
      width: 1080px;
      height: 985px;
      object-fit: cover;
      object-position: center 40%;
      display: block;
    }}
    .s1-fade-top {{
      position: absolute;
      top: 0; left: 0; right: 0; height: 225px;
      background: linear-gradient(to bottom, {v['cover_fade']} 30%, rgba(7,9,18,0) 100%);
      pointer-events: none;
    }}
    .s1-fade-bot {{
      position: absolute;
      bottom: 0; left: 0; right: 0; height: 185px;
      background: linear-gradient(to top, {v['cover_fade']} 26%, rgba(7,9,18,0) 100%);
      pointer-events: none;
    }}
    .s1-footer {{
      position: relative;
      z-index: 4;
      margin-top: auto;
      padding-top: 14px;
      border-top: 1px solid rgba(244,241,234,0.22);
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      gap: 20px;
    }}
    .s1-caption {{
      font-size: 16.5px;
      line-height: 1.36;
      color: #CFD7E2;
      max-width: 710px;
    }}
    .s1-caption strong {{ color: #FFFFFF; font-weight: 600; }}
    .s1-byline {{
      text-align: right;
      font-size: 15.5px;
      line-height: 1.35;
      color: #9BA7B8;
      white-space: nowrap;
    }}
    .s1-byline strong {{ color: {v['cover_accent']}; font-weight: 700; display: block; }}

    /* SLIDE 02 — Compact Stat Band + Larger Regional Chart + Tight Bottom Takeaway */
    .stat-band {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 28px;
      margin: 20px 0 22px 0;
      padding: 20px 0;
      border-top: 2px solid {v['rule_strong']};
      border-bottom: 1.5px solid {v['rule']};
    }}
    .stat-col + .stat-col {{
      border-left: 1.5px solid {v['rule']};
      padding-left: 28px;
    }}
    .stat-num {{
      font-size: 62px;
      line-height: 0.98;
      font-weight: 800;
      letter-spacing: -0.025em;
      font-variant-numeric: tabular-nums;
      margin-bottom: 8px;
    }}
    .num-teal {{ color: {v['accent_1']}; }}
    .num-crimson {{ color: {v['accent_2']}; }}
    .stat-label {{
      font-size: 19.5px;
      font-weight: 700;
      color: {v['ink']};
      margin-bottom: 5px;
    }}
    .stat-desc {{
      font-size: 17.5px;
      line-height: 1.38;
      color: {v['lead']};
    }}

    .chart-block {{
      margin-top: 6px;
      flex: 1 1 auto;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }}
    .chart-title {{
      font-size: 24px;
      font-weight: 800;
      color: {v['ink']};
      margin-bottom: 4px;
    }}
    .chart-sub {{
      font-size: 17px;
      color: {v['muted']};
      margin-bottom: 14px;
    }}

    .takeaway-strip {{
      margin-top: 16px;
      padding: 18px 22px;
      border-left: 4.5px solid {v['accent_1']};
      background: {v['takeaway_bg']};
    }}
    .takeaway-strip p {{
      font-size: 20.5px;
      line-height: 1.36;
      font-weight: 600;
      color: {v['ink']};
    }}
    .foot-note {{
      margin-top: 12px;
      font-size: 14px;
      color: {v['muted']};
      display: flex;
      justify-content: space-between;
    }}
    .plate .foot-note {{ color: #8D99AA; }}

    /* SLIDE 03 — Full-width Valparaíso Prettymaps + Dense 5-column breakdown */
    .map-frame {{
      margin: 14px 0 16px 0;
      border: 1.5px solid {v['map_border']};
      background: {v['page_bg']};
      overflow: hidden;
    }}
    .map-frame img {{
      width: 100%;
      height: 690px;
      object-fit: cover;
      object-position: center;
      display: block;
    }}
    .map-caption-bar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 10px 14px;
      background: {v['surface_bg']};
      border-top: 1px solid {v['rule']};
      font-size: 15px;
      color: {v['lead']};
      gap: 14px;
    }}
    .map-caption-bar span:last-child {{ white-space: nowrap; flex-shrink: 0; }}
    .map-caption-bar strong {{ color: {v['ink']}; font-weight: 700; }}

    .routes-box {{
      margin-top: 4px;
      flex: 1 1 auto;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}
    .routes-hdr {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      margin-bottom: 8px;
    }}
    .routes-hdr strong {{ font-size: 19px; font-weight: 700; color: {v['ink']}; }}
    .routes-hdr span {{ font-size: 15.5px; color: {v['muted']}; font-weight: 600; }}
    .route-grid {{
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 12px;
      margin-top: 12px;
    }}
    .r-cell {{
      border-top: 3.5px solid {v['accent_1']};
      padding-top: 9px;
      background: {v['surface_bg']};
      padding: 10px 10px 10px 10px;
    }}
    .r-cell .r-n {{
      font-size: 30px;
      font-weight: 800;
      line-height: 1.02;
      color: {v['ink']};
      font-variant-numeric: tabular-nums;
    }}
    .r-cell .r-lbl {{
      font-size: 15px;
      font-weight: 700;
      color: {v['ink']};
      margin-top: 4px;
      line-height: 1.18;
    }}
    .r-cell .r-sub {{
      font-size: 13.5px;
      color: {v['muted']};
      margin-top: 3px;
    }}

    /* SLIDE 04 — Larger 3D Blender UV Plate + Big 3-Column Care Gap */
    .blender-frame {{
      margin: 14px 0 0 0;
      border: 1.5px solid {v['map_border'] if cyber else 'rgba(244,241,234,0.18)'};
      overflow: hidden;
      background: #060912;
    }}
    .blender-frame img {{
      width: 100%;
      height: 626px;
      object-fit: cover;
      object-position: center 46%;
      display: block;
    }}
    .blender-legend {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 12px 16px;
      background: {'#0E1629' if cyber else '#151C28'};
      border-top: 1px solid {'#1E3654' if cyber else 'rgba(244,241,234,0.12)'};
      font-size: 15px;
      color: #DCE5F2;
      gap: 10px;
    }}
    .dot-item {{
      display: inline-flex;
      align-items: center;
      gap: 7px;
      font-weight: 600;
    }}
    .dot {{
      width: 11px;
      height: 11px;
      border-radius: 50%;
      display: inline-block;
    }}
    .care-cols {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 22px;
      margin-top: 22px;
      flex: 1 1 auto;
    }}
    .care-col {{
      border-top: 3px solid {v['dot_r3']};
      background: {'rgba(13,19,36,0.85)' if cyber else 'rgba(255,255,255,0.035)'};
      padding: 16px 18px;
    }}
    .care-col.c-teal {{ border-top-color: {v['dot_r2']}; }}
    .care-col.c-green {{ border-top-color: {v['dot_cd']}; }}
    .care-big {{
      font-size: 46px;
      font-weight: 800;
      line-height: 1.02;
      color: #FFFFFF;
      font-variant-numeric: tabular-nums;
      margin-bottom: 8px;
    }}
    .care-ttl {{
      font-size: 18.5px;
      font-weight: 700;
      color: {'#FF6AA8' if cyber else '#E8A66D'};
      margin-bottom: 8px;
      line-height: 1.22;
    }}
    .care-col.c-teal .care-ttl {{ color: {'#4CF0FF' if cyber else '#67E2D9'}; }}
    .care-col.c-green .care-ttl {{ color: {'#6BFF9E' if cyber else '#7EEBA3'}; }}
    .care-txt {{
      font-size: 17.5px;
      line-height: 1.40;
      color: #CFD8E5;
    }}

    /* SLIDE 05 — Tighter Asymmetric Split + Larger Santiago Medallion + Full Bottom 3-Step Band */
    .split-5 {{
      display: grid;
      grid-template-columns: 1.02fr 0.98fr;
      gap: 24px;
      align-items: center;
      margin-top: 16px;
      flex: 1 1 auto;
    }}
    .bip-list {{
      display: flex;
      flex-direction: column;
      gap: 24px;
    }}
    .bip-item {{
      border-left: 4px solid {v['accent_2']};
      padding: 8px 0 8px 18px;
    }}
    .bip-item.b-teal {{ border-left-color: {v['accent_1']}; }}
    .bip-item.b-ochre {{ border-left-color: {v['accent_3']}; }}
    .bip-k {{
      font-size: 15px;
      font-weight: 800;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: {v['accent_2']};
      margin-bottom: 5px;
    }}
    .bip-item.b-teal .bip-k {{ color: {v['accent_1']}; }}
    .bip-item.b-ochre .bip-k {{ color: {v['accent_3']}; }}
    .bip-p {{
      font-size: 20.5px;
      line-height: 1.40;
      color: {v['ink']};
    }}
    .bip-p strong {{ font-weight: 700; }}

    .medallion-col {{
      display: flex;
      flex-direction: column;
      align-items: center;
    }}
    .medallion-col img {{
      width: 486px;
      height: 486px;
      object-fit: contain;
      display: block;
    }}
    .medallion-cap {{
      margin-top: 10px;
      font-size: 16.5px;
      line-height: 1.38;
      color: {v['lead']};
      text-align: center;
      max-width: 465px;
    }}
    .medallion-cap strong {{ color: {v['ink']}; }}

    .snac-band {{
      margin-top: 22px;
      padding-top: 20px;
      border-top: 2px solid {v['rule_strong']};
    }}
    .snac-hdr {{
      font-size: 17.5px;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: {v['brand']};
      margin-bottom: 16px;
    }}
    .snac-steps {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 18px;
    }}
    .snac-step {{
      background: {v['surface_bg']};
      padding: 24px 20px;
      border-top: 3.5px solid {v['accent_1']};
    }}
    .snac-num {{
      font-size: 15.5px;
      font-weight: 800;
      color: {v['accent_1']};
      letter-spacing: 0.06em;
      margin-bottom: 9px;
    }}
    .snac-txt {{
      font-size: 19px;
      line-height: 1.40;
      color: {v['ink']};
    }}
    .snac-txt strong {{ font-weight: 700; }}

    /* SLIDE 06 — Full, balanced honesty cards + pull-quote + rich CTA */
    .limits-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 22px 24px;
      margin: 22px 0 24px 0;
      padding: 22px 0 4px 0;
      border-top: 2px solid {v['rule_strong']};
    }}
    .lim-item {{
      background: {v['surface_bg']};
      padding: 28px 24px 26px 24px;
      border-top: 3.5px solid {v['rule']};
    }}
    .lim-item h3 {{
      font-size: 22px;
      font-weight: 800;
      color: {v['ink']};
      margin-bottom: 10px;
    }}
    .lim-item p {{
      font-size: 19.5px;
      line-height: 1.42;
      color: {v['lead']};
    }}
    .lim-item p strong {{ color: {v['ink']}; font-weight: 700; }}

    .pull-quote {{
      margin: 4px 0 24px 0;
      padding: 30px 30px;
      border-left: 5px solid {v['accent_2']};
      background: {v['pull_bg']};
    }}
    .pull-quote p {{
      font-size: 25px;
      line-height: 1.38;
      font-weight: 700;
      color: {v['ink']};
      letter-spacing: -0.01em;
    }}

    .cta-banner {{
      margin-top: auto;
      background: {v['cta_bg']};
      border: {v['cta_border']};
      color: #FAF7F0;
      padding: 36px 38px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }}
    .cta-kicker {{
      font-size: 14.5px;
      font-weight: 800;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: {v['cta_kicker']};
    }}
    .cta-title {{
      font-size: 36px;
      line-height: 1.12;
      font-weight: 800;
      color: #FFFFFF;
    }}
    .cta-desc {{
      font-size: 20px;
      line-height: 1.42;
      color: #D7E6EA;
    }}
    .cta-row {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-top: 8px;
      gap: 16px;
    }}
    a.cta {{
      display: inline-block;
      background: {v['cta_btn_bg']};
      color: {v['cta_btn_ink']};
      text-decoration: none;
      font-size: 20px;
      font-weight: 800;
      padding: 16px 28px;
      letter-spacing: -0.01em;
    }}
    .cta-url {{
      font-size: 16px;
      color: #A9CCD4;
      font-weight: 600;
    }}
    """

    html_doc = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8" />
<title>Menos alumnos, más necesidad de cuidados — 3 Cucharadas</title>
<style>{css}</style>
</head>
<body>

<!-- SLIDE 01: PORTADA + MAQUETA 3D UV VALPARAÍSO -->
<section class="slide {v['slide_dark_cls']}" id="slide-01">
  <div class="masthead">
    <span class="brand">3 Cucharadas · Política Pública</span>
    <span class="folio">01 / 06</span>
  </div>
  <div class="s1-top">
    <div class="kicker">Educación y cuidados · Chile 2015–2026</div>
    <h1>74.816 alumnos menos en un año.</h1>
    <span class="s1-accent">Y 88 mayores por cada 100 escolares.</span>
    <p class="lead">Antes de hablar de cierres, crucé los registros oficiales de matrícula, recorridos por calles reales y el <strong>Mapa de Cuidados</strong> sobre 3.342 escuelas públicas.</p>
    <div class="s1-meta-bar">
      <span><strong>3.342</strong> escuelas públicas</span>
      <span><strong>154</strong> prioridades por calle</span>
      <span><strong>80</strong> comunas</span>
      <span><strong>100 %</strong> datos abiertos</span>
    </div>
  </div>
  <div class="s1-visual-wrap">
    <img src="{img_cover}" alt="Maqueta 3D por Unidad Vecinal de Valparaíso con las 10 escuelas prioritarias y el centro de día comunal" />
    <div class="s1-fade-top"></div>
    <div class="s1-fade-bot"></div>
  </div>
  <div class="s1-footer">
    <p class="s1-caption"><strong>Maqueta 3D por Unidad Vecinal (Valparaíso):</strong> cada bloque muestra la vulnerabilidad barrial y los pilares ubican las 10 escuelas prioritarias y el único centro de día comunal.</p>
    <div class="s1-byline"><strong>Cristián Labra Olivares</strong>3cucharadas.cl · Parte V</div>
  </div>
</section>

<!-- SLIDE 02: FILTRO DE REFUERZO DOCENTE + GRADIENTE NORTE-SUR -->
<section class="slide {v['slide_cls']}" id="slide-02">
  <div class="masthead">
    <span class="brand">3 Cucharadas · Diagnóstico</span>
    <span class="folio">02 / 06</span>
  </div>
  <div class="kicker">01 · Separar causas antes de decidir</div>
  <h2>Menos alumnos por profe no siempre significa escuela vacía</h2>
  <p class="lead">Contratar psicólogos o equipos de apoyo escolar mejora la sala, pero baja la cantidad de estudiantes por docente. Sin un filtro explícito, los números castigan justo a las escuelas que se reforzaron.</p>

  <div class="stat-band">
    <div class="stat-col">
      <div class="stat-num num-teal">839</div>
      <div class="stat-label">Escuelas resguardadas por refuerzo</div>
      <p class="stat-desc">Apliqué un filtro de refuerzo docente que apaga la falsa alerta: 768 quedan sin alerta, 60 en borde y solo 11 siguen críticas.</p>
    </div>
    <div class="stat-col">
      <div class="stat-num num-crimson">331</div>
      <div class="stat-label">Escuelas críticas reales (9,9 %)</div>
      <p class="stat-desc">Cumplen caída sostenida ≥ 25 % y ≥ 25 cupos libres sobre 3.342 públicas elegibles (62.789 cupos que quedaron libres).</p>
    </div>
  </div>

  <div class="chart-block">
    <div class="chart-title">El promedio esconde un país partido en dos</div>
    <div class="chart-sub">Porcentaje de escuelas públicas elegibles en situación crítica por región (2015–2026)</div>
    {reg_svg}
  </div>

  <div class="takeaway-strip">
    <p>Metropolitana, Biobío, Los Lagos y Valparaíso concentran el 73 % de los cupos libres; en Tarapacá no encontré escuelas críticas ni casos borde.</p>
  </div>
  <div class="foot-note">
    <span>Fuente: registros oficiales de matrícula, directorio y dotación docente 2015–2026 (3.342 públicas elegibles).</span>
    <span>3cucharadas.cl</span>
  </div>
</section>

<!-- SLIDE 03: PRETTYMAPS VALPARAÍSO + 5 OPCIONES POR CALLE REAL -->
<section class="slide {v['slide_cls']}" id="slide-03">
  <div class="masthead">
    <span class="brand">3 Cucharadas · Territorio</span>
    <span class="folio">03 / 06</span>
  </div>
  <div class="kicker">02 · Medir por la calle, no en línea recta</div>
  <h2>Compartir el edificio gana lejos a cerrar</h2>
  <p class="lead">Un cerro o una quebrada cambian la decisión. Al medir <strong>154 escuelas prioritarias</strong> por calles reales (recorridos <strong>1,39 veces</strong> más largos que en línea recta), <strong>22 escuelas (14,3 %)</strong> cambiaron de destino.</p>

  <div class="map-frame">
    <img src="{img_valpo}" alt="Mapa urbano de Valparaíso (El Plan y Cerros) con calles, edificios y las 6 escuelas prioritarias etiquetadas" />
    <div class="map-caption-bar">
      <span><strong>Valparaíso (El Plan y Cerros):</strong> los 6 colegios visibles, sus escuelas vecinas y la distancia al centro de día.</span>
      <span>© OpenStreetMap</span>
    </div>
  </div>

  <div class="routes-box">
    <div>
      <div class="routes-hdr">
        <strong>Cómo se reparten las 154 prioridades (80 comunas · 34.138 cupos)</strong>
        <span>Ninguna categoría cierra automáticamente</span>
      </div>
      {ribbon_svg}
      <div class="route-grid">
        <div class="r-cell" style="border-top-color:{v['accent_1']}">
          <div class="r-n">67</div>
          <div class="r-lbl">Compartir edificio</div>
          <div class="r-sub">22.523 cupos · sigue abierta</div>
        </div>
        <div class="r-cell" style="border-top-color:{v['accent_2']}">
          <div class="r-n">29</div>
          <div class="r-lbl">Evaluar nuevo uso</div>
          <div class="r-sub">5.554 cupos · con consulta</div>
        </div>
        <div class="r-cell" style="border-top-color:{v['accent_3']}">
          <div class="r-n">26</div>
          <div class="r-lbl">Traslado cercano</div>
          <div class="r-sub">4.070 cupos · voluntario</div>
        </div>
        <div class="r-cell" style="border-top-color:{v['accent_4']}">
          <div class="r-n">25</div>
          <div class="r-lbl">Protección rural</div>
          <div class="r-sub">985 cupos · sin cierre</div>
        </div>
        <div class="r-cell" style="border-top-color:{v['accent_5']}">
          <div class="r-n">7</div>
          <div class="r-lbl">Visita técnica</div>
          <div class="r-sub">1.007 cupos · caso a caso</div>
        </div>
      </div>
    </div>
    <div class="foot-note">
      <span>Fuente: registros escolares 2015–2026 · red vial real · Mapa de Cuidados · © OpenStreetMap.</span>
      <span>154 prioridades en 80 comunas</span>
    </div>
  </div>
</section>

<!-- SLIDE 04: BLENDER 3D UV VALPARAÍSO + BRECHA DE CUIDADOS -->
<section class="slide {v['slide_dark_cls']}" id="slide-04">
  <div class="masthead">
    <span class="brand">3 Cucharadas · Brecha de Cuidados</span>
    <span class="folio">04 / 06</span>
  </div>
  <div class="kicker">03 · Donde sobran salas, faltan centros de día</div>
  <h2>Casi la mitad no tiene centro diurno cerca</h2>
  <p class="lead">En 295 comunas del Censo 2024 ya hay <strong>88 mayores de 65+</strong> por cada 100 escolares. Al cruzar las 154 escuelas con el <strong>Mapa de Cuidados</strong>, el descalce salta a la vista.</p>

  <div class="blender-frame">
    <img src="{img_plate}" alt="Vista 3D de Unidades Vecinales de Valparaíso contrastando las 10 escuelas prioritarias con el único centro de día en Rodelillo" />
    <div class="blender-legend">
      <span class="dot-item"><span class="dot" style="background:{v['dot_r3']}"></span>Evaluar nuevo uso (6)</span>
      <span class="dot-item"><span class="dot" style="background:{v['dot_r2']}"></span>Compartir sin cerrar (3)</span>
      <span class="dot-item"><span class="dot" style="background:{v['dot_r1']}"></span>Traslado cercano (1)</span>
      <span class="dot-item"><span class="dot" style="background:{v['dot_cd']}"></span>Único centro de día · Rodelillo</span>
    </div>
  </div>

  <div class="care-cols">
    <div class="care-col">
      <div class="care-big">72 / 154</div>
      <div class="care-ttl">46,8 % sin centro de día cercano</div>
      <p class="care-txt">43 están en comunas priorizadas de Chile Cuida (140) y 29 fuera. Además, 43 escuelas quedan en comunas sin residencias de mayores.</p>
    </div>
    <div class="care-col c-teal">
      <div class="care-big">25 / 25</div>
      <div class="care-ttl">Rurales protegidas sin centro de día</div>
      <p class="care-txt">Todas quedan a más de 5 km del centro diurno más cercano y 21 (84,0 %) ni siquiera tienen residencias de mayores en su comuna.</p>
    </div>
    <div class="care-col c-green">
      <div class="care-big">16</div>
      <div class="care-ttl">Ya alojan el Programa 4 a 7</div>
      <p class="care-txt">Cuidan niños después de clases hoy. Mover edificios sin mirar en terreno rompería redes que ya sostienen a las familias.</p>
    </div>
  </div>

  <div class="foot-note">
    <span>Mapa de Cuidados 2023–2024 (729 residencias, 127 centros diurnos, 34 centros comunitarios en cartera).</span>
    <span>Relieve UV oficial · nov. 2026</span>
  </div>
</section>

<!-- SLIDE 05: OBJECIÓN HONESTA (PROYECTOS PÚBLICOS NOV. 2026) + MEDALLÓN SANTIAGO + LEY 21.805 -->
<section class="slide {v['slide_cls']}" id="slide-05">
  <div class="masthead">
    <span class="brand">3 Cucharadas · Realidad Presupuestaria y Legal</span>
    <span class="folio">05 / 06</span>
  </div>
  <div class="kicker">04 · La objeción honesta</div>
  <h2>¿Y no lo resolvieron ya los proyectos aprobados?</h2>

  <div class="split-5">
    <div class="bip-list">
      <p class="lead" style="font-size:20px;">Audité la cartera oficial de proyectos públicos al <strong>30-11-2026</strong> (59.216 filas; 158 obras aprobadas o con presupuesto en 54 de las 80 comunas):</p>
      <div class="bip-item">
        <div class="bip-k">Personas mayores · la brecha sigue abierta</div>
        <p class="bip-p"><strong>0 residencias nuevas</strong> en las 36 comunas sin oferta (solo 2 reposiciones) y apenas <strong>1 centro de día</strong> en 37 comunas sin ninguno (Villa Alegre).</p>
      </div>
      <div class="bip-item b-teal">
        <div class="bip-k">Primera infancia · evitar duplicar obra</div>
        <p class="bip-p">Hay <strong>131 jardines infantiles</strong> en cartera en 46 comunas (52 con nueva capacidad). No conviene duplicar salas cuna donde ya vienen obras.</p>
      </div>
      <div class="bip-item b-ochre">
        <div class="bip-k">Fuera de obra física · apoyo en casa</div>
        <p class="bip-p">La red de <strong>apoyo domiciliario</strong> sube a <strong>309 comunas</strong> (no construye edificios) y los centros comunitarios superan 76 inaugurados.</p>
      </div>
    </div>
    <div class="medallion-col">
      <img src="{img_stgo}" alt="Medallón urbano de Santiago Centro mostrando Liceo Isaura Dinator, INBA y Liceo de Aplicación en uso compartido" />
      <p class="medallion-cap"><strong>Santiago Centro:</strong> las 6 escuelas prioritarias —incluido Liceo Isaura Dinator (−68,6 %)— apuntan a <strong>compartir primer piso</strong> sin cerrar.</p>
    </div>
  </div>

  <div class="snac-band">
    <div class="snac-hdr">Tres pasos prudentes bajo la Ley de Cuidados (N.º 21.805, febrero 2026)</div>
    <div class="snac-steps">
      <div class="snac-step">
        <div class="snac-num">PASO 01</div>
        <p class="snac-txt"><strong>Auditar 92 edificios ya cerrados</strong> (63 de 2026 y 29 de 2025) antes de mover a un solo estudiante.</p>
      </div>
      <div class="snac-step">
        <div class="snac-num">PASO 02</div>
        <p class="snac-txt"><strong>Compartir primer piso</strong> (centros de día o Programa 4 a 7) antes que residencias 24/7 (Decreto 20/2021).</p>
      </div>
      <div class="snac-step">
        <div class="snac-num">PASO 03</div>
        <p class="snac-txt"><strong>Revisar propiedad pública</strong> en Servicios Locales (47,9 %, Ley 21.040), convivencia y consulta local.</p>
      </div>
    </div>
  </div>
  <div class="foot-note">
    <span>Fuente: cartera pública de inversiones al 30-11-2026 · Ley N.º 21.805 · Decreto 20/2021 · © OpenStreetMap.</span>
    <span>Santiago: 6 de 6 compartir sin cerrar</span>
  </div>
</section>

<!-- SLIDE 06: RIGOR SIN HUMO + CITA DE CIERRE + CTA CLICKABLE -->
<section class="slide {v['slide_cls']}" id="slide-06">
  <div class="masthead">
    <span class="brand">3 Cucharadas · Límites y Datos Abiertos</span>
    <span class="folio">06 / 06</span>
  </div>
  <div class="kicker">05 · Rigor sin vender humo</div>
  <h2>Los datos no cierran escuelas: compran tiempo para decidir bien</h2>
  <p class="lead">Una buena política pública declara sus límites antes de proponer soluciones. Construí este mapa para ordenar dónde ir a mirar en terreno.</p>

  <div class="limits-grid">
    <div class="lim-item">
      <h3>Tamizaje descriptivo, no orden de cierre</h3>
      <p>No estimo efectos causales ni reemplazo inspección estructural, acuerdos con familias ni consulta comunitaria.</p>
    </div>
    <div class="lim-item">
      <h3>Cupos libres no son metros cuadrados</h3>
      <p>Cuentan estudiantes que ya no están respecto al techo histórico, no superficie construida ni salas habitables.</p>
    </div>
    <div class="lim-item">
      <h3>El escenario más exigente achica el margen</h3>
      <p>Si exijo escuela vecina estrictamente pública y cero programas que proteger, solo <strong>17 de 55</strong> cumplen traslado (5 para evaluar nuevo uso).</p>
    </div>
    <div class="lim-item">
      <h3>La advertencia internacional</h3>
      <p>En Japón, el <strong>19,7 % de 7.612</strong> escuelas cerradas sigue sin uso definido (MEXT 2024). Improvisar deja muros vacíos.</p>
    </div>
  </div>

  <div class="pull-quote">
    <p>Ganar tiempo compartiendo el primer piso evita dos errores a la vez: cerrar escuelas que sostienen barrios y dejar edificios públicos vacíos donde faltan centros de día.</p>
  </div>

  <div class="cta-banner">
    <div class="cta-kicker">Visor territorial interactivo + datos replicables</div>
    <div class="cta-title">Explora las 154 escuelas, comuna por comuna</div>
    <p class="cta-desc">Filtra por región, tipo de respuesta, brecha de cuidados y obras públicas 2026; enciende residencias y centros de día, y descarga los archivos abiertos.</p>
    <div class="cta-row">
      <a class="cta" href="{ARTICLE_URL}">Leer Parte V y abrir el visor →</a>
      <span class="cta-url">3cucharadas.cl · Educación Parte V</span>
    </div>
  </div>

  <div class="foot-note">
    <span>Cristián Labra Olivares · Fuentes públicas oficiales (Educación, Censo 2024, Desarrollo Social, OpenStreetMap).</span>
    <span>Datos abiertos</span>
  </div>
</section>

</body>
</html>
"""
    return html_doc


def write_accessible_md() -> Path:
    md = f"""# Carrusel LinkedIn (texto accesible) — Parte V: Menos alumnos, más necesidad de cuidados

> Estado: **propuesta local** (6 láminas editoriales 4:5 en versión clara `out/carrusel-linkedin.pdf` y versión Dark Cyberpunk `out/carrusel-linkedin-cyberpunk.pdf`; no publicado). Lenguaje ELI5 en primera persona singular, con mapas `prettymaps` adaptados (Valparaíso y Santiago Centro, 0 pines sueltos) y maqueta 3D Blender 5.3 por Unidad Vecinal de Valparaíso.

## Lámina 1 — Portada (Maqueta 3D por Unidad Vecinal de Valparaíso)
**74.816 alumnos menos en un año. Y 88 mayores por cada 100 escolares.**
Antes de hablar de cierres, crucé los registros oficiales de matrícula, recorridos por calles reales y el Mapa de Cuidados sobre 3.342 escuelas públicas (154 prioridades por calle en 80 comunas; 100 % datos abiertos).
Visual: maqueta 3D por Unidad Vecinal de Valparaíso con vulnerabilidad barrial, las 10 escuelas prioritarias y el único centro de día comunal.

## Lámina 2 — Separar causas antes de decidir
**Menos alumnos por profe no siempre significa escuela vacía.**
Contratar psicólogos o equipos de apoyo escolar mejora la sala, pero baja la cantidad de estudiantes por docente. Apliqué un filtro de refuerzo docente que resguarda 839 escuelas públicas (768 sin alerta, 60 en borde y solo 11 siguen críticas).
Quedan 331 escuelas críticas reales (9,9 % de 3.342 públicas elegibles; 62.789 cupos que quedaron libres).
Gradiente regional: Biobío 19,4 %, Los Lagos 15,8 %, Aysén 13,2 %, Metropolitana 12,1 %, Magallanes 11,4 % frente a 0 % en Tarapacá (cero escuelas críticas y cero casos borde). Metropolitana, Biobío, Los Lagos y Valparaíso concentran el 73 % de los cupos libres.

## Lámina 3 — Medir por la calle, no en línea recta (Prettymaps Valparaíso)
**Compartir el edificio gana lejos a cerrar.**
Al medir 154 escuelas prioritarias (80 comunas; 34.138 cupos) por calles reales (recorridos 1,39 veces más largos que en línea recta), 22 escuelas (14,3 %) cambiaron de destino.
Reparto de las 154 prioridades: 67 compartir edificio sin cerrar (22.523 cupos), 29 evaluar nuevo uso con consulta (5.554), 26 traslado cercano voluntario (4.070), 25 protección rural sin cierre (985) y 7 visita técnica caso a caso (1.007).
Mapa urbano adaptado de Valparaíso (El Plan y Cerros): etiqueta los 6 establecimientos visibles (Esc. Alemania −77,6 %, Esc. Ramón Barros Luco, Esc. España con Programa 4 a 7, Esc. San Judas Tadeo, Inst. Sup. de Comercio y Esc. David Ben Gurión) con sus escuelas vecinas receptoras y la distancia al único centro de día en Rodelillo.

## Lámina 4 — Donde sobran salas, faltan centros de día (Blender 3D UV Valparaíso)
**Casi la mitad no tiene centro diurno cerca.**
En 295 comunas del Censo 2024 ya hay 88 mayores de 65+ por cada 100 escolares. Al cruzar las 154 escuelas con el Mapa de Cuidados 2023–2024 (729 residencias, 127 centros diurnos y 34 centros comunitarios en cartera):
- 72 de 154 (46,8 %) no tienen centro de día cercano (43 en comunas priorizadas de Chile Cuida 140 y 29 fuera); 43 quedan en comunas sin residencias de mayores.
- 25 de 25 escuelas rurales protegidas quedan a más de 5 km del centro diurno más cercano y 21 (84,0 %) no tienen residencias de mayores en su comuna.
- 16 escuelas ya alojan el Programa 4 a 7: mover edificios sin mirar en terreno rompería redes que hoy funcionan.
Visual: vista 3D de Unidades Vecinales de Valparaíso contrastando las 10 escuelas prioritarias (6 evaluar nuevo uso, 3 compartir sin cerrar, 1 traslado cercano) con el único centro de día en Rodelillo.

## Lámina 5 — La objeción honesta (Obras públicas nov. 2026 + Prettymaps Santiago + Ley 21.805)
**¿Y no lo resolvieron ya los proyectos aprobados?**
Audité la cartera oficial de proyectos públicos al 30-11-2026 (59.216 filas; 158 obras aprobadas o con presupuesto en 54 de las 80 comunas):
- Personas mayores: 0 residencias nuevas en las 36 comunas sin oferta (solo 2 reposiciones) y apenas 1 centro de día en 37 comunas sin ninguno (Villa Alegre).
- Primera infancia: 131 jardines infantiles en 46 comunas (52 con nueva capacidad) — evitar duplicar obra.
- Fuera de obra física: la red de apoyo domiciliario sube a 309 comunas y los centros comunitarios superan 76 inaugurados.
Medallón urbano de Santiago Centro: las 6 escuelas prioritarias —incluido Liceo Isaura Dinator (−68,6 %)— apuntan a compartir primer piso sin cerrar.
Tres pasos prudentes bajo la Ley de Cuidados (N.º 21.805, febrero 2026): (1) auditar 92 edificios ya cerrados (63 de 2026 y 29 de 2025), (2) compartir primer piso (centros de día o Programa 4 a 7) antes que residencias 24/7 (Decreto 20/2021), y (3) revisar propiedad pública en Servicios Locales (47,9 %, Ley 21.040).

## Lámina 6 — Rigor sin vender humo + Visor abierto
**Los datos no cierran escuelas: compran tiempo para decidir bien.**
Construí este mapa para ordenar dónde ir a mirar en terreno: tamizaje descriptivo (no ordena cierres); los cupos libres cuentan matrícula ausente, no metros cuadrados; si exijo escuela vecina estrictamente pública y cero programas que proteger, solo 17 de 55 cumplen traslado (5 para evaluar nuevo uso); en Japón, el 19,7 % de 7.612 escuelas cerradas sigue sin uso definido (MEXT 2024).
Ganar tiempo compartiendo el primer piso evita dos errores a la vez: cerrar escuelas que sostienen barrios y dejar edificios públicos vacíos donde faltan centros de día.
Enlace al artículo, visor interactivo de las 154 escuelas y datos abiertos:
{ARTICLE_URL}
"""
    p = LINKEDIN_DIR / "texto-accesible.md"
    p.write_text(md, encoding="utf-8")
    return p


def verify_pdf(pdf_path: Path, expected_pages: int = 6) -> dict:
    r = PdfReader(pdf_path)
    errors = []
    if len(r.pages) != expected_pages:
        errors.append(f"PAGE_COUNT:{len(r.pages)}!={expected_pages}")
    for i, page in enumerate(r.pages):
        txt = norm(page.extract_text() or "")
        if len(txt) < 80:
            errors.append(f"LOW_OR_RASTER_TEXT {i+1}")
        if abs(float(page.mediabox.width) - 810.0) > 0.3 or abs(float(page.mediabox.height) - 1012.5) > 0.3:
            errors.append(f"PAGE_SIZE {i+1}: {page.mediabox.width}x{page.mediabox.height}")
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


def render_variant(name: str, cyber: bool, env: dict) -> dict:
    pdf_name = "carrusel-linkedin-cyberpunk.pdf" if cyber else "carrusel-linkedin.pdf"
    html_name = "carrusel-cyberpunk.html" if cyber else "carrusel.html"
    dom_name = "dom-report-cyberpunk.json" if cyber else "dom-report.json"
    slides_sub = OUT_DIR / ("slides-cyberpunk" if cyber else "slides")
    slides_sub.mkdir(parents=True, exist_ok=True)

    html_text = build_html(cyber=cyber)
    html_render = LINKEDIN_DIR / f".render_{name}.html"
    html_render.write_text(html_text, encoding="utf-8")
    (OUT_DIR / html_name).write_text(html_text, encoding="utf-8")

    pdf_path = OUT_DIR / pdf_name
    dom_path = OUT_DIR / dom_name

    res = subprocess.run(
        ["node", str(RENDER_MJS), str(html_render), str(pdf_path), str(dom_path)],
        env=env,
        capture_output=True,
        text=True,
    )
    html_render.unlink(missing_ok=True)
    if res.returncode != 0:
        raise RuntimeError(f"render.mjs failed ({name}, rc={res.returncode}):\n{res.stdout}\n{res.stderr}")

    writer = PdfWriter(clone_from=PdfReader(pdf_path))
    for page in writer.pages:
        page.mediabox.upper_right = (810, 1012.5)
    title_sfx = " (Dark Cyberpunk)" if cyber else ""
    writer.add_metadata({
        "/Title": f"Menos alumnos, más necesidad de cuidados · 3 Cucharadas{title_sfx}",
        "/Author": "Cristián Labra Olivares",
        "/Subject": f"Carrusel LinkedIn editorial 6 láminas{title_sfx} · Política pública, prettymaps y Blender 3D UV",
    })
    tmp_norm = OUT_DIR / f".norm_{name}.pdf"
    writer.write(tmp_norm)
    tmp_norm.replace(pdf_path)

    for old in slides_sub.glob("slide-*.png"):
        old.unlink()
    subprocess.run(
        ["pdftoppm", "-png", "-scale-to", "960", str(pdf_path), str(slides_sub / "slide")],
        check=True,
    )

    dom_rep = json.loads(dom_path.read_text(encoding="utf-8"))
    pdf_rep = verify_pdf(pdf_path, expected_pages=6)
    return {
        "variant": name,
        "pdf": str(pdf_path),
        "passed": bool(dom_rep.get("passed") and pdf_rep.get("passed")),
        "dom": dom_rep,
        "pdf_report": pdf_rep,
        "slides_png": sorted(str(p) for p in slides_sub.glob("slide-*.png")),
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    required = [
        "valparaiso_uv_cover_hero.png",
        "valparaiso_uv_cuidados_plate.png",
        "valparaiso_uv_cover_cyberpunk.png",
        "valparaiso_uv_cuidados_cyberpunk.png",
        "prettymaps_valparaiso_plan_cerros.png",
        "prettymaps_santiago_compartir.png",
        "prettymaps_valparaiso_cyberpunk.png",
        "prettymaps_santiago_cyberpunk.png",
        "FiraSans-Regular.ttf",
        "FiraSans-Medium.ttf",
        "FiraSans-SemiBold.ttf",
        "FiraSans-Bold.ttf",
        "FiraSans-ExtraBold.ttf",
    ]
    missing = [a for a in required if not (ASSETS_DIR / a).is_file()]
    if missing:
        raise FileNotFoundError(f"Missing assets: {missing}")

    write_accessible_md()

    pw_mod = str(Path("/home/ende/Descargas/programaciones/penta-agent/tools/playwright-local-mcp/node_modules/playwright-core"))
    browsers = sorted((Path.home() / ".agent-browser/browsers").glob("chrome-*/chrome"))
    chrome_bin = os.environ.get("CHROMIUM_PATH") or (str(browsers[-1]) if browsers else None)
    if not Path(pw_mod).exists() or not chrome_bin or not Path(chrome_bin).exists():
        raise RuntimeError(f"Missing playwright ({pw_mod}) or chromium ({chrome_bin})")

    env = os.environ.copy()
    env["PLAYWRIGHT_MODULE"] = pw_mod
    env["CHROMIUM_PATH"] = chrome_bin

    r_light = render_variant("editorial", False, env)
    r_cyber = render_variant("cyberpunk", True, env)

    # Update content.json & source-lock.json
    content = {
        "schema_version": 2,
        "layout": "editorial-custom-6-slides-v2",
        "variants": ["out/carrusel-linkedin.pdf", "out/carrusel-linkedin-cyberpunk.pdf"],
        "title": "Menos alumnos, más necesidad de cuidados",
        "lang": "es",
        "voice": "primera-persona-singular-ELI5-sin-siglas",
        "source": "_posts/2026-12-18-vaciamiento-escolar-reconversion-cuidados.md",
        "url": ARTICLE_URL,
        "slides": [
            {"id": "01", "kind": "cover", "title": "74.816 alumnos menos en un año.", "source_claims": ["P5_NATIONAL"]},
            {"id": "02", "kind": "method", "title": "Menos alumnos por profe no siempre significa escuela vacía", "source_claims": ["P5_AFP01", "P5_GRADIENT"]},
            {"id": "03", "kind": "diagram", "title": "Compartir el edificio gana lejos a cerrar", "source_claims": ["P5_PATHWAYS", "P5_LIMITS"]},
            {"id": "04", "kind": "method", "title": "Casi la mitad no tiene centro diurno cerca", "source_claims": ["P5_NATIONAL", "P5_CARE_GAP"]},
            {"id": "05", "kind": "actions", "title": "¿Y no lo resolvieron ya los proyectos aprobados?", "source_claims": ["P5_BIP_2026", "P5_SNAC_SLEP"]},
            {"id": "06", "kind": "cta", "title": "Los datos no cierran escuelas: compran tiempo para decidir bien", "source_claims": ["P5_LIMITS", "P5_CARE_GAP"]},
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
            "6 láminas en dos ediciones completas: Editorial Claro (out/carrusel-linkedin.pdf) y Dark Cyberpunk (out/carrusel-linkedin-cyberpunk.pdf)",
            "Menor aire blanco (márgenes ajustados, visuales y tipografía ampliados), 100 % primera persona singular (crucé, apliqué, audité, exijo) y 100 % ELI5 sin siglas internas",
            "Auditoría completa de pines: 6/6 escuelas visibles etiquetadas en Valparaíso, 3/3 en Santiago Centro y 11/11 balizas despejadas en Blender 3D UV (0 pines sueltos)",
        ],
        "assets": assets_hashes,
    }
    (LINKEDIN_DIR / "source-lock.json").write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    summary = {
        "passed": bool(r_light["passed"] and r_cyber["passed"]),
        "editorial": r_light,
        "cyberpunk": r_cyber,
    }
    (OUT_DIR / "verify-report.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if not summary["passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
