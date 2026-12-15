# Capa B — Revisión técnica activa (crítica metodológica puntual)

> Separada estrictamente de la Capa A (agregadores RSS pasivos). Reglas transversales: URLs canónicas limpias **sin parámetros `utm_*`**, carácter personal/independiente, abrir con **una pregunta metodológica concreta** (no un inventario de herramientas que parezca autopromoción) y **cero envío automático**.

## 1. OSGeo Discourse (`https://discourse.osgeo.org/`) — para `fronteras-chile` (Parte I, ya publicado)

- **Categoría real verificada:** **`General`** (`https://discourse.osgeo.org/c/general/4`, `id=4`, 128 temas activos).
- **No usar:** `QGIS` raíz (`id=11`, contenedor de grupos nacionales), `Announce` (`id=60`, solo lanzamientos oficiales OSGeo).
- **Título sugerido:** `Comparing boundary jumps across adjacent polygons of very different areas (6,862 Chilean Neighborhood Units)`
- **Borrador del post (directo a una pregunta comprobable):**

```markdown
Hi everyone,

When comparing adjacent small-area polygons across administrative borders, what diagnostics work best to separate genuine socioeconomic discontinuities from geometric artifacts (sharp differences in polygon area, rural/urban scale, or population size)?

Context: I recently analyzed Chile's official open November 2026 SIVUST dataset (19 vulnerability series across 6,862 Neighborhood Units, published on BIDAT at https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/bases-de-datos-noviembre-2026, with municipal borders overlaid in QGIS 4.4 and figure data downloadable here):
https://3cucharadas.cl/en/fronteras-chile/

One thing that stood out is how sensitive border-jump comparisons are once you restrict adjacent pairs by minimum population size (e.g., RSH >= 250 or >= 1,000) and remove commune-level variables that inject artificial jumps along municipal boundaries.

If anyone has pointers on robust wombling / boundary-discontinuity diagnostics or spatial null models for heterogeneous urban–rural polygon meshes, I would appreciate the critique.
```

## 2. PySAL / `spopt` (`https://github.com/pysal/spopt/discussions`) — reservado para Post II (regionalización)

- **Categoría real verificada:** **`Q&A`** (`https://github.com/pysal/spopt/discussions/categories/q-a`, `isAnswerable: true`) para dudas metodológicas sobre `SKATER` / `Max-p` / modelos nulos espaciales; luego **`Show and tell`** (`show-and-tell`) una vez publicado Post II.
- **No usar:** GitHub Issues (reservado a bugs/cambios de código).
- **Complemento:** Discord oficial de PySAL (`https://discord.gg/BxFTEPFFZn`).
- **Plantilla de consulta para cuando se afine Post II:**
  - Pregunta técnica cerrada: estabilidad y nulidad espacial al regionalizar ~6.862 unidades vecinales heterogéneas (islas/componentes desconectados) con `SKATER` vs `MaxPHeuristic` en `spopt`, comparando grafos de contiguidad (Queen + kNN bridge para islas) y baselines nulos.

## 3. `#GISChat` (Mastodon / Bluesky) y Hacker News

- **Estado de redes Parte I:** Mastodon ES/EN (`8/8`), Bluesky ES/EN (`15/15`), DEV.to `#5255251`, LinkedIn y Reddit `r/gis` ya están publicados (evitar duplicar en `r/gis`).
- Si se publica un hilo puntual `#GISChat`, máximo 3–4 entradas con mapa limpio y enlace canónico `https://3cucharadas.cl/en/fronteras-chile/` sin `utm_*`.
- **Hacker News (`news.ycombinator.com`):** título seco y factual (p. ej. `What Chile looks like without communes and regions (6,862 neighborhood units)`).

## 4. Anti-patrón explícito (NO usar)

- **`gis.stackexchange.com`:** cierra como *off-topic* solicitudes abiertas de feedback o difusión de blogs. Solo usar ante una pregunta técnica estrictamente cerrada y reproducible.
