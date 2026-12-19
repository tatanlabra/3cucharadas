# Carrusel LinkedIn (6 láminas · 2 ediciones) — Parte V

- **Edición Editorial Clara:** `out/carrusel-linkedin.pdf` (`810 × 1012,5 pt`, 6 páginas, 5 pesos `Fira Sans` incrustados, texto seleccionable, PDF etiquetado, enlace clickable).
- **Edición Dark Cyberpunk:** `out/carrusel-linkedin-cyberpunk.pdf` (`810 × 1012,5 pt`, 6 páginas, estética Dark Cyberpunk completa con `prettymaps` nocturnos neón y maqueta 3D Tokyo-Night en Blender Cycles).
- **Texto accesible:** `texto-accesible.md` (100 % primera persona singular, ELI5 sin siglas internas).
- **Auditoría y lock:** `content.json`, `source-lock.json`, `out/verify-report.json`, `out/visual-review.json`.
- **Estado:** propuesta local lista para revisión humana (no publicada).

## Reproducción

```bash
# 1. Cartografía prettymaps adaptada (4 mapas: Claro + Dark Cyberpunk, 0 pines sueltos)
PROJ_DATA=/usr/share/proj /opt/entornos/catastros-sii-predial/bin/python \
  difusion/paquetes/vaciamiento-escolar-reconversion-cuidados/linkedin/scripts/render_prettymaps.py

# 2. Maqueta 3D Blender 5.3 Cycles por Unidad Vecinal de Valparaíso (Editorial + Dark Cyberpunk)
/usr/bin/blender --background --factory-startup --disable-autoexec --python-exit-code 17 \
  --python difusion/paquetes/vaciamiento-escolar-reconversion-cuidados/linkedin/scripts/render_valparaiso_uv_blender.py -- --style both

# 3. Compilar y verificar ambos PDFs de 6 láminas
/usr/bin/python3 \
  difusion/paquetes/vaciamiento-escolar-reconversion-cuidados/linkedin/scripts/build_editorial_carousel.py
```
