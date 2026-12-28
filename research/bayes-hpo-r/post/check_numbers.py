#!/usr/bin/env python3
"""Deterministic editorial & factual consistency checker for the ES/EN drafts."""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
BLOG = ROOT.parents[1]

files = {
    "es": BLOG / "_posts/2026-12-28-bayes-hiperparametros-r.md",
    "en": BLOG / "_posts/2026-12-28-bayes-hiperparametros-r-en.md",
}

errors = []
for lang, path in files.items():
    if not path.exists():
        errors.append(f"[{lang}] missing draft {path}")
        continue
    text = path.read_text()
    # 1. No unfilled placeholders
    left = re.findall(r"⟦[A-Z0-9_]+⟧", text)
    if left:
        errors.append(f"[{lang}] unfilled placeholders: {left}")
    # 2. No guillemets « »
    if "«" in text or "»" in text:
        errors.append(f"[{lang}] forbidden guillemets « » found")
    # 3. No first-person plural in ES body (outside quotes/code)
    if lang == "es":
        body = re.sub(r"```.*?```", "", text.split("---", 2)[2], flags=re.S)
        body = re.sub(r"<style>.*?</style>", "", body, flags=re.S)
        plural = re.findall(r"\b(nosotros|nuestro|nuestra|nuestros|nuestras|probamos|encontramos|medimos|descartamos|comparamos|evaluamos|ajustamos|usamos|vemos|tenemos|estamos|afinamos|tratamos)\b", body, flags=re.I)
        if plural:
            errors.append(f"[es] first-person plural words detected: {sorted(set(p.lower() for p in plural))}")
    # 4. Footnote citation integrity (every [^key] used in body is defined, and vice versa)
    body_only = text.split("---", 2)[2]
    defs = set(re.findall(r"^\[\^([a-zA-Z0-9_-]+)\]:", body_only, flags=re.M))
    uses = set(re.findall(r"\[\^([a-zA-Z0-9_-]+)\](?!:)", body_only))
    if uses - defs:
        errors.append(f"[{lang}] undefined footnote refs: {sorted(uses - defs)}")
    if defs - uses:
        errors.append(f"[{lang}] unused footnote defs: {sorted(defs - uses)}")
    # 5. All local asset paths referenced exist on disk (files or directories for asset_dir)
    for m in re.finditer(r"(/assets/images/[^'\")\s]+)", body_only):
        rel = m.group(1).lstrip("/")
        target = BLOG / rel
        ok = target.is_dir() if rel.endswith("/") else target.is_file()
        if not ok:
            errors.append(f"[{lang}] missing local asset: {rel}")
    # 5b. Verify cinema-video.html referenced figure/video variants exist on disk
    for blk in re.findall(r"\{%\s*include\s+cinema-video\.html(.*?)%\}", body_only, flags=re.S):
        kv = dict(re.findall(r'([a-z_]+)="([^"]*)"', blk))
        adir = (kv.get("asset_dir") or "").lstrip("/")
        cl = kv.get("lang", lang)
        fmt = kv.get("img_format", "svg")
        for suf in (
            f"{kv['fig_base']}-{cl}-light-desktop.{fmt}",
            f"{kv['fig_base']}-{cl}-dark-desktop.{fmt}",
            f"{kv['fig_base']}-{cl}-light-mobile.{fmt}",
            f"{kv['fig_base']}-{cl}-dark-mobile.{fmt}",
            f"{kv['fig_base']}-{cl}-light-desktop.png",
            f"{kv['fig_base']}-{cl}-dark-desktop.png",
            f"{kv['video_base']}-{cl}-light.mp4",
            f"{kv['video_base']}-{cl}-dark.mp4",
            f"{kv['video_base']}-{cl}-light-poster.webp",
            f"{kv['video_base']}-{cl}-dark-poster.webp",
        ):
            if not (BLOG / adir / suf).is_file():
                errors.append(f"[{lang}] missing cinema asset: {adir}{suf}")

if errors:
    print("CHECK FAILED:")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print("CHECK OK: drafts pass placeholder, quote, voice, footnote, and asset gates.")
