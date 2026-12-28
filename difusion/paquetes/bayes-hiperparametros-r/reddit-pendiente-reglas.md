# Reddit — Bloqueado hasta leer reglas vigentes del subreddit

Estado: `bloqueado_pendiente_reglas` (regla dura de la skill `publicacion-externa`: sin reglas leídas y pegadas por el usuario desde `old.reddit.com/r/<sub>/about/rules` no se redacta el envío ni se abre el formulario).

## Subreddits candidatos (no publicar en más de uno el mismo día)

1. `r/rstats` — encaje principal (R 4.5.3, `tidymodels` `tune` 2.1.0 + `GauPro`, `mlr3mbo`, LightGBM TreeSHAP nativo, trampa de fold caído).
2. `r/datascience` o `r/MachineLearning` — encaje metodológico (experimento replicado de 12.500 ajustes y frontera práctica de optimización bayesiana).
3. `r/dataisbeautiful` — solo como envío de tipo enlace con `[OC]` si decides destacar la Figura 2 (mapa sustituto 2-D) o la Figura 7 (radiografía TreeSHAP/LIME), con fuentes y herramientas en el primer comentario de nivel superior.

## Siguiente paso cuando quieras activar Reddit (tras publicar el post canónico)

1. Abre en tu navegador `https://old.reddit.com/r/rstats/about/rules` (o el subreddit elegido).
2. Copia y pega las reglas en el chat.
3. Contrastaré el borrador contra autopromoción, enlaces a blog propio, flair e hilos semanales, y solo entonces armaremos el formulario prellenado (`scripts/reddit_prefill_urls.py`).
