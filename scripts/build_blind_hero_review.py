#!/usr/bin/env python3
"""Generate an anonymized blind Left-vs-Right HTML review for two hero images."""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import random
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageOps


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_box(raw: str | None, width: int, height: int, default_frac: tuple[float, float, float, float]) -> tuple[int, int, int, int]:
    if not raw:
        x0 = round(width * default_frac[0])
        y0 = round(height * default_frac[1])
        x1 = round(width * default_frac[2])
        y1 = round(height * default_frac[3])
    else:
        parts = [int(v.strip()) for v in raw.split(',')]
        if len(parts) != 4:
            raise ValueError(f'Crop box must have 4 comma-separated ints: {raw}')
        x0, y0, x1, y1 = parts
    if not (0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height):
        raise ValueError(f'Crop box {(x0, y0, x1, y1)} out of bounds for {(width, height)}')
    return (x0, y0, x1, y1)


def render_html(title: str) -> str:
    safe_title = html.escape(title)
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Quiz visual ciego — Izquierda vs Derecha</title>
<style>
  body {{ margin: 0; padding: 20px; background: #0b0e17; color: #e8ecf8; font-family: system-ui, sans-serif; }}
  h1 {{ font-size: 20px; margin: 0 0 6px; }}
  p {{ margin: 0 0 16px; color: #9fb0d0; font-size: 14px; }}
  .grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 24px; }}
  .card {{ background: #141928; border: 1px solid #26314c; border-radius: 10px; padding: 12px; }}
  .badge {{ display: inline-block; font-weight: 700; font-size: 15px; padding: 4px 12px; border-radius: 6px; margin-bottom: 10px; letter-spacing: 0.04em; }}
  .left {{ background: #1e3a5f; color: #7dd3fc; }}
  .right {{ background: #3b1f4a; color: #e879f9; }}
  img {{ width: 100%; height: auto; display: block; border-radius: 6px; }}
  .crop img {{ max-height: 520px; object-fit: contain; background: #05070e; }}
  .sec {{ font-size: 15px; font-weight: 600; margin: 14px 0 8px; color: #cbd5f5; }}
  .hero-sim {{ position: relative; overflow: hidden; border-radius: 6px; }}
  .hero-sim::after {{ content: ""; position: absolute; inset: 0; background: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%); pointer-events: none; }}
  .hero-title {{ position: absolute; left: 5%; top: 18%; width: 46%; z-index: 2; font-size: clamp(16px, 2vw, 26px); font-weight: 700; line-height: 1.18; color: #fff; text-shadow: 0 2px 12px rgba(0,0,0,0.6); pointer-events: none; }}
</style>
</head>
<body>
  <h1>Quiz visual ciego — Izquierda vs Derecha</h1>
  <p>Orden aleatorio sin etiquetas de origen ni proveedor. Compara el encuadre completo, la lectura del título HTML y los recortes 1:1.</p>

  <div class="sec">1. Hero completo</div>
  <div class="grid">
    <div class="card"><span class="badge left">IZQUIERDA</span><img src="left.webp" alt="Opción izquierda"></div>
    <div class="card"><span class="badge right">DERECHA</span><img src="right.webp" alt="Opción derecha"></div>
  </div>

  <div class="sec">2. Simulación con gradiente y título real</div>
  <div class="grid">
    <div class="card"><span class="badge left">IZQUIERDA</span><div class="hero-sim"><img src="left.webp" alt="Izquierda con título"><div class="hero-title">{safe_title}</div></div></div>
    <div class="card"><span class="badge right">DERECHA</span><div class="hero-sim"><img src="right.webp" alt="Derecha con título"><div class="hero-title">{safe_title}</div></div></div>
  </div>

  <div class="sec">3. Recorte 1:1 — Zona del sujeto</div>
  <div class="grid crop">
    <div class="card"><span class="badge left">IZQUIERDA (sujeto 1:1)</span><img src="left_subject_crop.png" alt="Zoom sujeto izquierda"></div>
    <div class="card"><span class="badge right">DERECHA (sujeto 1:1)</span><img src="right_subject_crop.png" alt="Zoom sujeto derecha"></div>
  </div>

  <div class="sec">4. Recorte 1:1 — Zona izquierda del título</div>
  <div class="grid crop">
    <div class="card"><span class="badge left">IZQUIERDA (fondo título 1:1)</span><img src="left_titlezone_crop.png" alt="Zoom fondo izquierda"></div>
    <div class="card"><span class="badge right">DERECHA (fondo título 1:1)</span><img src="right_titlezone_crop.png" alt="Zoom fondo derecha"></div>
  </div>
</body>
</html>
"""


def build_review(
    baseline: Path,
    candidate: Path,
    title: str,
    output_dir: Path,
    seed: int | None = None,
    subject_box: str | None = None,
    title_box: str | None = None,
) -> dict:
    baseline = baseline.resolve()
    candidate = candidate.resolve()
    if not baseline.is_file():
        raise FileNotFoundError(baseline)
    if not candidate.is_file():
        raise FileNotFoundError(candidate)

    output_dir.mkdir(parents=True, exist_ok=True)
    rng = random.Random(seed)
    order = [('baseline', baseline), ('candidate', candidate)]
    rng.shuffle(order)
    mapping = {'left': order[0], 'right': order[1]}

    key: dict = {'seed': seed, 'sides': {}}
    for side, (role, src) in mapping.items():
        dst = output_dir / f'{side}.webp'
        im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
        if src.suffix.lower() == '.webp':
            shutil.copyfile(src, dst)
        else:
            im.save(dst, 'WEBP', lossless=True)
        w, h = im.size
        s_box = parse_box(subject_box, w, h, (0.45, 0.20, 0.85, 0.80))
        t_box = parse_box(title_box, w, h, (0.0, 0.15, 0.42, 0.85))
        im.crop(s_box).save(output_dir / f'{side}_subject_crop.png')
        im.crop(t_box).save(output_dir / f'{side}_titlezone_crop.png')
        key['sides'][side] = {
            'role': role,
            'source': str(src),
            'sha256': digest(src),
            'dimensions': [w, h],
        }

    review_html = output_dir / 'review.html'
    review_html.write_text(render_html(title), encoding='utf-8')
    key_path = output_dir / 'key.json'
    key_path.write_text(json.dumps(key, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return {'html': str(review_html), 'key': str(key_path), 'sides': key['sides']}


def main() -> None:
    parser = argparse.ArgumentParser(description='Build an anonymized blind Left-vs-Right hero comparison.')
    parser.add_argument('--baseline', type=Path, required=True)
    parser.add_argument('--candidate', type=Path, required=True)
    parser.add_argument('--title', required=True)
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--seed', type=int, default=None)
    parser.add_argument('--crop-box', default=None, help='x0,y0,x1,y1 for subject 1:1 crop')
    parser.add_argument('--title-crop-box', default=None, help='x0,y0,x1,y1 for left title-zone 1:1 crop')
    parser.add_argument('--open', action='store_true', help='Open review.html synchronously via xdg-open')
    args = parser.parse_args()

    result = build_review(
        baseline=args.baseline,
        candidate=args.candidate,
        title=args.title,
        output_dir=args.output_dir,
        seed=args.seed,
        subject_box=args.crop_box,
        title_box=args.title_crop_box,
    )
    if args.open:
        subprocess.run(['xdg-open', result['html']], check=True)
    print(json.dumps({'html': result['html'], 'key': result['key']}, ensure_ascii=False))


if __name__ == '__main__':
    main()
