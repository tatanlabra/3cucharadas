#!/usr/bin/env python3
"""Install static figures, HD MP4 animations, WebP posters, CSVs, and deterministic hero
variants into the Jekyll blog tree, and generate V13 manifest.json + _data/visuales YAML."""
import hashlib, json, shutil, pathlib
from PIL import Image, ImageOps
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]       # research/bayes-hpo-r
BLOG = ROOT.parents[1]                                   # activos/3cucharadas
SLUG = "bayes-hiperparametros-r"

IMG_DST  = BLOG / "assets/images" / SLUG
HERO_DST = BLOG / "assets/images/heroes-v2" / SLUG
DATA_YML = BLOG / "_data/visuales" / f"{SLUG}.yml"

def sha256(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

def encode_webp(im: Image.Image, out: pathlib.Path, size, budget: int, compact: bool, centering=(0.72, 0.5), mobile_scrim: float = 0.0):
    frame = im
    if compact:
        w, h = frame.size
        frame = frame.crop((round(w * 0.25), round(h * 0.04), w, round(h * 0.96)))
    frame = ImageOps.fit(frame, size, method=Image.Resampling.LANCZOS, centering=centering)
    if mobile_scrim > 0:
        scrim = Image.new("RGB", size, (9, 11, 24))
        frame = Image.blend(frame, scrim, alpha=mobile_scrim)
    for q in (90, 86, 82, 78, 74):
        frame.save(out, "WEBP", quality=q, method=6, exact=True)
        if out.stat().st_size <= budget:
            return q
    raise RuntimeError(f"Weight budget exceeded for {out}: {out.stat().st_size} > {budget}")

def write_manifest(folder: pathlib.Path):
    files = []
    for p in sorted(folder.rglob("*")):
        if p.is_file() and p.name != "manifest.json":
            rel = p.relative_to(folder).as_posix()
            files.append({"path": rel, "bytes": p.stat().st_size, "sha256": sha256(p)})
    (folder / "manifest.json").write_text(json.dumps({"files": files}, indent=2) + "\n")
    return files

# 1. Copy figures, MP4s, CSVs; convert PNG posters -> WebP posters (preserving editorial memes like xkcd-*)
IMG_DST.mkdir(parents=True, exist_ok=True)
for old in list(IMG_DST.iterdir()):
    if old.is_file() and not old.name.startswith("xkcd-"):
        old.unlink()

for src in sorted((ROOT / "output/figures").glob("*")):
    if any(x in src.name for x in ("k05", "k10", "k20")):
        continue
    if src.name.endswith("-poster.png"):
        im = Image.open(src).convert("RGB")
        dst = IMG_DST / src.name.replace("-poster.png", "-poster.webp")
        im.save(dst, "WEBP", quality=86, method=6)
    elif src.suffix in (".png", ".mp4"):
        shutil.copy2(src, IMG_DST / src.name)

for csv_src in sorted((ROOT / "output/csv").glob("*.csv")):
    shutil.copy2(csv_src, IMG_DST / csv_src.name)

img_files = write_manifest(IMG_DST)

# 2. Encode hero variants from deterministic data-art master
if HERO_DST.exists():
    shutil.rmtree(HERO_DST)
HERO_DST.mkdir(parents=True)

hero_master = ROOT / "output/hero/hero-master-3200x1800.png"
im_hero = Image.open(hero_master).convert("RGB")
hero_specs = [
    ("editorial-v2-hero",          "hero",   "hero-1600x900.webp",         (1600, 900), 250000, False),
    ("editorial-v2-hero-mobile",   "hero",   "hero-mobile-800x450.webp",   (800, 450),  100000, False),
    ("editorial-v2-teaser",        "teaser", "teaser-1280x720.webp",       (1280, 720), 180000, True),
    ("editorial-v2-teaser-mobile", "teaser", "teaser-mobile-640x360.webp", (640, 360),   70000, True),
    ("editorial-v2-og",            "og",     "og-1200x630.webp",           (1200, 630), 180000, True),
]

hero_alt = {
    "es": "Superficie topográfica del proceso gaussiano (GauPro Matérn 3/2) sobre la tasa de aprendizaje y la profundidad de árboles en LightGBM, con la trayectoria de 30 evaluaciones de optimización bayesiana en tonos cian, violeta y rosa sobre azul marino oscuro.",
    "en": "Topographic surface of the Gaussian-process surrogate (GauPro Matérn 3/2) over LightGBM learning rate and tree depth, with the 30-evaluation Bayesian optimisation path rendered in cyan, violet, and rose over deep navy."
}
hero_note = {
    "es": "Arte de datos determinista en R (ggplot2 + ragg, master 3200x1800) sobre la superficie real del proceso gaussiano de tune 2.1.0 en la muestra RSH dic. 2025; cero píxeles generados por IA.",
    "en": "Deterministic data art rendered in R (ggplot2 + ragg, 3200x1800 master) from the actual tune 2.1.0 Gaussian-process surface on the Dec 2025 RSH sample; zero AI-generated pixels."
}

piezas = []
master_sha = sha256(hero_master)
for pid, rol, fname, (w, h), budget, compact in hero_specs:
    out = HERO_DST / fname
    scrim = 0.48 if pid == "editorial-v2-hero-mobile" else 0.0
    q = encode_webp(im_hero, out, (w, h), budget, compact, mobile_scrim=scrim)
    enc_note = (
        f"WebP quality={q}; Lanczos {w}x{h} + 48% #090B18 mobile scrim for WCAG AA title contrast"
        if scrim > 0
        else f"WebP quality={q}; Lanczos downscale from 3200x1800 R/ragg master"
    )
    piezas.append({
        "id": pid,
        "rol": rol,
        "archivo": f"assets/images/heroes-v2/{SLUG}/{fname}",
        "estado": "publicable",
        "origen": "humano",
        "ancho": w,
        "alto": h,
        "bytes": out.stat().st_size,
        "sha256": sha256(out),
        "alt": hero_alt,
        "provenance": {
            "status": "generated_this_revision",
            "source_sha256": master_sha,
            "note": hero_note,
            "encoding": enc_note,
            "tool": "R 4.5.3 + ggplot2 + ragg (R/08_hero.R)",
            "provider": "Local",
            "interface": "Rscript"
        }
    })

hero_files = write_manifest(HERO_DST)

# 3. Write _data/visuales/<slug>.yml (posts key once promoted to _posts/)
catalog = {
    "slug": SLUG,
    "ref": SLUG,
    "posts": [
        f"_posts/2026-12-28-{SLUG}.md",
        f"_posts/2026-12-28-{SLUG}-en.md",
    ],
    "piezas": piezas,
}
DATA_YML.write_text(yaml.safe_dump(catalog, sort_keys=False, allow_unicode=True))
print(f"Installed {len(img_files)} data assets, {len(hero_files)} hero variants, and {DATA_YML.name}")
