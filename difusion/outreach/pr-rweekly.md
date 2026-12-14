# Paquete de alta y envío puntual — R Weekly (`rweekly.org`)

- **Repositorio:** `https://github.com/rweekly/rweekly.org` (rama por defecto: **`gh-pages`**)
- **Canal real vigente (verificado 2026-12-13):** Pull Request contra `gh-pages` (en `submit.html` actual el `<form>` de `rweekly.org/submit` está comentado).
- **Ventana recomendada para envío puntual:** lunes a viernes (freeze del draft los domingos GMT+00:00; publicación los lunes).

## 1. Envío puntual en `draft.md` (prioridad sobre el alta de feed)

Agregar al final de la sección `### R in the Real World` en `draft.md` (con una línea en blanco arriba y abajo; sin subir imágenes al repositorio):

```markdown
+ [Borders in 3 Spoonfuls: What Does Chile Look Like Without Communes and Regions?](https://3cucharadas.cl/en/fronteras-chile/) - Analysis of the November 2026 SIVUST release across 6,862 Neighborhood Units; Python results were independently checked in R (`sf`, `arrow`).
```

> **Riesgo abductivo (alto):** en `CONTRIBUTING.md`, *R in the Real World* abarca análisis que usan R (mientras *Tutorials* suele pedir código embebido), pero en `fronteras-chile-en.md` la participación de R aparece en metadatos y notas de contraste sin un bloque de código R visible para el lector. Evaluar si el editor acepta la entrada tal cual o reservar el envío principal para un post con código R explícito.

## 2. Alta de feed permanente en `rss_feeds.csv` (recomendado diferir hasta `>= 2` posts centrados en R)

Cuando existan `>= 2` posts EN con foco sustantivo en R, agregar al final de `rss_feeds.csv` en rama `gh-pages`:

```csv
"https://3cucharadas.cl/feed-r.xml",1,""
```

**Checklist previo al PR de `rss_feeds.csv`:**
- [ ] `https://3cucharadas.cl/feed-r.xml` desplegado con `HTTP 200` sin redirecciones.
- [ ] Validado sin errores en `https://validator.w3.org/feed/`.
- [ ] Probar lectura en R (p. ej. con `tidyRSS::tidyfeed("https://3cucharadas.cl/feed-r.xml")` si está instalado; no exige texto completo, compatible con `INV-MB-05`).
- [ ] Contar con `>= 2` posts EN centrados en R para fortalecer la señal del feed permanente.
