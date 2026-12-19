# QA · Paquete de difusión `vaciamiento-escolar-reconversion-cuidados`

Fecha de preparación: `2026-12-19` · Commit productivo: `71edd44f5ce85568f103074f8ea4868ef056be2c` (fecha Post V `2026-12-18`, incluye cruce BIP al `2026-11-30`, Res. N.º 2/2026 PRLAC y paquete `podcast/` para NotebookLM).

## Verificaciones ejecutadas (marcadas solo las comprobadas)

- [x] **Canónico vivo verificado (`HTTP 200` + paridad de contenido):** Post V ES/EN, Anexo V ES/EN, `/vaciamiento_escolar_cuidados/`, `manifest.json`, `main-BdTNsAMT.js`, `main-BMRNlwwO.css`, `assets/maplibre-gl-worker-B8XjT_cB.js`, `viewer_data.json` y `chile_comunas_basemap.geojson`.
- [x] **No duplicación EN:** `medium.md` es ensayo narrativo distinto de `01-en-source.md` (transcreado para audiencia internacional con glosas de siglas chilenas y enlaces en línea, sin KaTeX ni notas al pie).
- [x] **Límites declarados y sensibilidad BIP 2024–2027 preservados en todos los canales:** carácter estrictamente descriptivo, no recomienda cierres, cupos proxy ≠ salas vacías/m², cruce BIP al 30-11-2026 (`158` IDIs en `54` comunas; `0` ELEAM nuevos en 36 sin ELEAM, `131` jardines en 46 comunas / `52` nueva capacidad), expansión PRLAC Res. N.º 2/2026 (`215` → `309` comunas, domiciliaria), `76+` CCCP inaugurados rumbo a `100` sin WFS abierto, DS N.º 20/2021 MINSAL (vigente desde oct. 2025) y régimen SLEP Ley N.º 21.040.
- [x] **Paquete NotebookLM (`podcast/`):** `01-fuente.md` (oralidad limpia), `personalizacion.txt` (Deep Dive media, A es-ES / B es-CL), `guion.md`, `QA.md` y `README.md` preparados localmente (paso manual pendiente en `notebook.google.com`).
- [x] **Carrusel LinkedIn PDF nativo (`8` láminas, 4:5 = 810 × 1012,5 pt):**
  - `source-lock.json` congelado con SHA-256 de fuente, `content.json` y 5 assets.
  - `scripts/render_linkedin_native.py` y `--verify-only`: `passed: true`, `errors: []`, `tagged: true`, Fira Sans incrustada, `pdf_sha256: 7348d7fbcc8a423c9177a924a72b16fcdf4dbb44102dbb2ce67812a49498b0e5`.
  - 6/6 pruebas negativas de falsación (`missing-page`, `raster-only`, `overflow`, `wrong-number`, `frozen-content`, `green-original`): `passed: true`.
  - Inspección visual individual de las 8 páginas PNG (`pdftoppm -scale-to 900`, registrada en `linkedin/out/visual-review.json`); corregidos 2 cortes huérfanos de `%)` en láminas 2 y 5 con espacio duro `\u00a0`.
- [x] **Coherencia numérica (`verify_difusion_coherente.rb`):** `PASS` en `vaciamiento-escolar-reconversion-cuidados` (`2 posts, 2 anexos, 9 piezas, 399 cifras`) y `PASS` en `--all-declared` (`10 ref(s) explícitas`).
- [x] **Auditoría en vivo de `@arrobas` (`2026-12-19`):**
  - Bluesky (`public.api.bsky.app`): `@gob.cl` (`0` posts), `@mineduc.bsky.social` (`0` posts), `@ciper.bsky.social` (`0` posts), `@cepal.bsky.social` (último `2024-11-25`) y `@supereduc.bsky.social` (último `2025-08-11`) descartadas por inactividad; incluida únicamente `@condatos.cl` (activa en 2026) en Bluesky ES.
  - Mastodon (`mastodon.social/api/v2/search`): sin cuentas institucionales chilenas activas; se usan solo hashtags CamelCase (no mencionar `@chile@feddit.cl` para no autopublicar en grupo Lemmy).
  - DEV.to: mantenido excluido por política editorial (política pública/territorio, no tutorial de código); `distribution.social: false` mantenido hasta integrar cápsula de audio NotebookLM.
- [x] **Límites de longitud verificados:** 5/5 entradas de `x.md` ≤ 280 caracteres efectivos (`t.co`), `social.json` ES/EN ≤ 300 caracteres, textos Bluesky ≤ 300 caracteres (tarjeta de enlace) y Mastodon ES/EN ≤ 500 caracteres.
- [x] **Preflight `post_push_difusion.sh` (dry-run sin `--live`):** verificado localmente (`ERROR: No existe borrador para vaciamiento-escolar-reconversion-cuidados`, comportamiento esperado antes de ejecutar `prepare`/autorizar publicación).
- [x] **Cero publicaciones externas enviadas:** ningún borrador remoto, programación ni post fue ejecutado.

## Pendientes explícitos (NO marcados como hechos)

- [ ] **Reglas vigentes de Reddit (`r/dataisbeautiful` y `r/publicpolicy`) no leídas todavía:** el agente no puede consultarlas automáticamente; antes de abrir cualquier formulario prellenado, abrir `https://old.reddit.com/r/dataisbeautiful/about/rules` (y/o `r/publicpolicy`) en el navegador del autor, pegar aquí las reglas vigentes y contrastar el borrador.
- [ ] **Autorización humana explícita para publicar** en LinkedIn, Bluesky, Mastodon, X, Medium y (opcional) HN/Reddit.
- [ ] **Verificación en ventana privada** tras cualquier envío futuro a Reddit (para descartar retiro silencioso por AutoModerator).
