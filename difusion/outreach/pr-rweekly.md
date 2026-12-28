# Paquete de alta y envío puntual — R Weekly (`rweekly.org`) y R-bloggers

- **Repositorio R Weekly:** `https://github.com/rweekly/rweekly.org` (rama por defecto: **`gh-pages`**)
- **Canal real vigente:** Pull Request contra `gh-pages` (en `submit.html` el `<form>` de `rweekly.org/submit` suele estar comentado).
- **Ventana recomendada para envío puntual:** lunes a viernes (freeze del draft los domingos GMT+00:00; publicación los lunes).
- **Alta R-bloggers:** `https://www.r-bloggers.com/add-your-blog/` apuntando al feed exclusivo de R en inglés `https://3cucharadas.cl/feed-r.xml` (contenido completo vía `<content:encoded>`, imágenes PNG fallback en `<img>`, glosarios y estilos saneados para WordPress RSS).

## 1. Envío puntual en `draft.md` (post principal con código R reproducible)

Agregar al final de `### Insights` (o `### Tutorials`) en `draft.md` de `rweekly/rweekly.org` (una línea en blanco arriba y abajo; sin subir imágenes al repositorio) **una vez desplegado `2026-12-28-bayes-hiperparametros-r-en.md`**:

```markdown
+ [Bayesian hyperparameters in 3 spoonfuls (II): what happens when you race five tuners in R](https://3cucharadas.cl/en/mlops/bayes-hiperparametros-r/) — A replicated 12,500-fit LightGBM benchmark in `tidymodels` (`tune` 2.1.0 + `GauPro`, `finetune`) and `mlr3mbo` on Chile's public Social Registry sample (91,578 households), with 2-D surrogate animations, a silent fold-drop safeguard, and exact native TreeSHAP vs. tabular LIME.
```

Detalle completo del paquete para este post: `difusion/paquetes/bayes-hiperparametros-r/outreach-r-aggregators.md`.

## 2. Alta de feed permanente en `rss_feeds.csv` (umbral `>= 2` posts EN en R cumplido tras promover)

Una vez promovido `2026-12-28-bayes-hiperparametros-r-en.md` a `_posts/`, `https://3cucharadas.cl/feed-r.xml` reunirá **2 posts EN en R** (`fronteras-chile-en.md` + `bayes-hiperparametros-r-en.md`). Agregar al final de `rss_feeds.csv` en rama `gh-pages`:

```csv
"https://3cucharadas.cl/feed-r.xml",1,""
```

**Checklist previo al PR de `rss_feeds.csv` y al alta en R-bloggers:**
- [ ] `https://3cucharadas.cl/en/mlops/bayes-hiperparametros-r/` y `https://3cucharadas.cl/feed-r.xml` desplegados con `HTTP 200` sin redirecciones.
- [ ] `ruby scripts/verify_topic_feeds.rb` en verde (contenido completo `<content:encoded>`, cero URLs relativas, cero `fc-bubble`/`<style>`, cero `<img src="...svg">`).
- [ ] Validado sin errores en `https://validator.w3.org/feed/`.
- [ ] Probar lectura en R (p. ej. `tidyRSS::tidyfeed("https://3cucharadas.cl/feed-r.xml")`).
- [ ] Verificar backlink a `r-bloggers.com` al pie del post EN (ya incluido en `2026-12-28-bayes-hiperparametros-r-en.md`).
