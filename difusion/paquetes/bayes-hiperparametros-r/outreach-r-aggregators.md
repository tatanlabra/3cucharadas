# Outreach R Weekly y R-bloggers — Propuesta local (sin envío)

Ejecutar después de desplegar `_posts/2026-12-28-bayes-hiperparametros-r*.md` en `3cucharadas.cl` y comprobar `HTTP 200` en la URL EN y en `/feed-r.xml`.

---

## 1. R Weekly (`rweekly/rweekly.org`)

### A. Entrada para el issue de la semana (PR a `draft.md`)
Sección sugerida: `### Insights` (o `### Tutorials`).

```markdown
+ [Bayesian hyperparameters in 3 spoonfuls (II): what happens when you race five tuners in R](https://3cucharadas.cl/en/mlops/bayes-hiperparametros-r/) — A replicated 12,500-fit LightGBM benchmark in `tidymodels` (`tune` 2.1.0 + `GauPro`, `finetune`) and `mlr3mbo` on Chile's public Social Registry sample (91,578 households), with 2-D surrogate animations, a silent fold-drop safeguard, and exact native TreeSHAP vs. tabular LIME.
```

### B. Alta permanente de feed (`rss_feeds.csv`, opcional en PR aparte)
- Al publicar este post EN, `https://3cucharadas.cl/feed-r.xml` pasará a tener **2 posts R en inglés** (`fronteras-chile-en.md` + `bayes-hiperparametros-r-en.md`), cumpliendo el umbral `>= 2` documentado en `difusion/outreach/pr-rweekly.md`.
- Línea para `rss_feeds.csv`:
  ```csv
  "https://3cucharadas.cl/feed-r.xml",1,""
  ```

---

## 2. R-bloggers (`r-bloggers.com/add-your-blog/`)

### Checklist pre-envío (todo preparado en código local; verificar en producción tras deploy)
- [x] **Feed RSS exclusivo de R en inglés:** `/feed-r.xml` filtra estrictamente `lang: en`, `author: clabra` y opt-in R (`distribution.feeds: [r]` o tags `rstats`/`r-lang`).
- [x] **Contenido completo (`content:encoded`) saneado para WordPress/R-bloggers:** migrado en `_plugins/julia_feed.rb` y `feed-r.xml` con URLs absolutizadas (`href`, `src`, `srcset`, `poster`, `data-*`), bloques `<style>`, avisos `fc-gloss-hint`, burbujas ocultas `fc-bubble` y videos duplicados modo oscuro saneados automáticamente (`sanitize_rss_html`), validado por `scripts/verify_topic_feeds.rb`.
- [x] **Imágenes PNG fallback para WordPress/R-bloggers:** todas las figuras EN usan `<picture>` con `.svg` en `<source type="image/svg+xml">` (para la web) y `-en-light-desktop.png` en `<img src>` (para RSS/WordPress, que descarta `<picture>`/`<source>` y suele rechazar `.svg`).
- [x] **Videos compatibles sin bloquear RSS:** MP4 nativos livianos (`405–796 KB`), figuras estáticas PNG autosuficientes inmediatamente debajo, y enlace RSS-safe dentro de `<figcaption>` apuntando a la animación 1080p en `3cucharadas.cl` (con gancho opcional para embeber YouTube si decides subir ambos MP4 a tu canal).
- [x] **Enlace de retorno a R-bloggers:** incluido al pie del post EN (`*More R from the community at [R-bloggers](https://www.r-bloggers.com/) and [R Weekly](https://rweekly.org/).*`).
- [ ] **Post-deploy:** comprobar `curl -fsI https://3cucharadas.cl/feed-r.xml` (`HTTP 200`), validar con W3C Feed Validator y comprobar que `bayes-hiperparametros-r` aparece en `feed-r.xml` con `<content:encoded>` poblado antes de completar el formulario de R-bloggers.
