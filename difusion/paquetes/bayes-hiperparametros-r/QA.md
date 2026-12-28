# QA del paquete de difusión · `bayes-hiperparametros-r`

Fecha de verificación: 2026-12-28 · Estado del post: **promovido a `_posts/2026-12-28-bayes-hiperparametros-r{,-en}.md`**, listo para despliegue en `3cucharadas.cl`. **Ningún canal externo ha sido enviado automáticamente.**

## Clasificación editorial (Paso 1 `publicacion-externa`)
- **Tipo:** bitácora técnica con resultados + análisis de datos y política pública.
- **Reclamo central:** sobre 91.578 hogares de la muestra pública del RSH de Chile en R (12.500 ajustes de LightGBM), pasar de econometría lineal a árboles de gradiente mejora sustantivamente el ordenamiento (+0,031 a +0,033 tau-b), mientras que entre cinco afinadores la optimización bayesiana apunta mejor a la meseta buena (67,0 % vs 18,3 %) pero no produce un ganador consistente fuera de muestra.
- **Términos locales glosados en todas las piezas EN:** RSH (*Registro Social de Hogares*), CSE (*Socioeconomic Classification*), BIDAT (portal abierto del Ministerio de Desarrollo Social y Familia), tramo 40.

## Comprobaciones ejecutadas y verificadas
- [x] **No duplicación entre piezas EN:** `01-en-source.md` (síntesis estructurada), `medium.md` (ensayo narrativo autónomo en primera persona sin CTA de tráfico) y `devto.md` (guía operativa centrada en código R `tidymodels`/`lightgbm`/`data.table` con `published: false` y `canonical_url`) tienen cuerpos distintos.
- [x] **Cifras verificadas contra el borrador canónico:** `91.578`, `91.782`, `18.319`, `12.500`, `67,0 %`, `18,3 %`, `92,5 %`, `+0,0333`, `+0,0306`, `+0,041`, `256`, `238–239`, `224`, `p ≥ 0,10`, `48,9 %`, `33,9 %`, `13,0 %`, `4,3 %`, `27,18`, `53,16`, `43,10`, `0,075`.
- [x] **Sin `{% include meme.html %}` en piezas externas:** xkcd #1838 se referencia solo mediante su ironía en texto + enlace a `https://xkcd.com/1838/`.
- [x] **Carrusel nativo LinkedIn PDF (`linkedin/out/carrusel-linkedin.pdf`, edición Editorial Claro de 5 láminas con presentación RSH + logo SES):**
  - [x] Construido y verificado con `linkedin/scripts/build_editorial_carousel.py` (`passed: true`, 5 páginas 810×1012,5 pt, 5 pesos puros de FiraSans embebidos sin fuentes de respaldo, `tagged: true`, enlace clickable con UTM `bayes_hpo_r`, PNGs de 960 px exportados).
  - [x] Trazabilidad verificada directamente contra `_posts/2026-12-28-bayes-hiperparametros-r.md` vía 24 citas/cifras textuales **sin insertar comentarios `<!-- CLAIM -->` en el post**.
  - [x] Tono científico y pedagógico sin ganchos tipo IA, primera persona singular (`yo`), Lámina 01 presentando la muestra pública RSH (BIDAT) con logo pequeño de la Subsecretaría de Evaluación Social (SES) a la derecha, gráficos SVG nativos (láminas 2, 4 y 5) y Figura 2 real (lámina 3).
  - [x] Pasada final de español de Chile (registro profesional: `indicador`, `árboles de gradiente`, `corte`, `prueba de Wilcoxon`, `demora`, `particionar`, `muestra reservada`, `base tabular`) aplicada en paridad al borrador ES, carrusel y `linkedin.md` ES, junto con la corrección aritmética del pie de la Lámina 03 (`2.500 evaluaciones válidas, 12.500 ajustes`).
  - [x] Revisión visual página por página (1 a 5, incluyendo tercera ronda tras la pasada `es-CL` hasta 0 solapes/cortes) registrada en `linkedin/out/visual-review.json`.
- [x] **Compatibilidad R-bloggers / R Weekly:** `feed-r.xml` migrado a contenido completo (`content:encoded`) con URLs absolutizadas (`poster="/` incluido) y fallback PNG en `<img src>` de las figuras EN; verificado con `scripts/verify_topic_feeds.rb` (`PASSED`).
- [x] **Límites declarados conservados en todas las piezas:** un dataset tabular, baja afinabilidad (0,075 RMSE), depuración previa sobre exámenes, posible solapamiento dic. 2025 / jun. 2026, partición fresca ≠ CV anidada, TreeSHAP/LIME no causales, omisión ~239/1.000 de todo PMT.
- [x] **HN (`hn.txt`):** envío normal (no Show HN), título neutro sin nombre del sitio ni exclamaciones, primer comentario técnico y 3 respuestas preparadas a objeciones probables.
- [x] **LinkedIn (`linkedin.md`):** valor completo y enlace en el cuerpo (no primer comentario), en ES y EN.
- [x] **Redes cortas (`social-corto.md`):** hilos `4 + 2` diferenciados para Bluesky, Mastodon (con alt-text explícito) y X.
- [x] **Podcast NotebookLM (`podcast/`):** fuente autónoma, personalización es-ES/es-CL y guía manual listos.

## Pendiente (requiere acción humana / posterior a publicación)
- [x] Promovido `_posts/2026-12-28-bayes-hiperparametros-r*.md` y actualizado `linkedin/content.json` + `source-lock.json` apuntando a `_posts/`; tras `git push`, verificar `HTTP 200` en `3cucharadas.cl/mlops/bayes-hiperparametros-r/`, `/en/mlops/bayes-hiperparametros-r/` y `/feed-r.xml`.
- [ ] **Reddit (`reddit-pendiente-reglas.md`):** bloqueado hasta que el usuario pegue las reglas vigentes desde `old.reddit.com/r/<sub>/about/rules`.
- [ ] **NotebookLM:** generar audio manualmente en `notebook.google.com`, medir duración con `ffprobe` y escuchar acentos/cifras.
- [ ] **Envío manual a canales externos:** R Weekly PR, R-bloggers, LinkedIn, Bluesky/Mastodon/X, HN, dev.to (D+7–10) y Medium (D+10).
