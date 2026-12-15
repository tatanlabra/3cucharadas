# Paquete de alta — Planet QGIS (`planet.qgis.org`)

- **Repositorio:** `https://github.com/qgis/QGIS-Planet-Website`
- **Canal:** Pull Request directo (exento de issue previo según `CONTRIBUTING.md`)
- **Estado:** Preparado (espera despliegue de `/feed-geo.xml` en producción + redacción humana del PR)

> **RESTRICCIÓN CRÍTICA — QEP 430 (`CONTRIBUTING.md` literal de `QGIS-Planet-Website`):**
> *"As stated in our project policy in QEP 430, AI/LLM generated text content are not allowed in all QGIS GitHub repositories. This includes issues and PR titles, descriptions, comments... Only the source code changes is allowed to be generated with the help of AI/LLM."*
> **Escribe tú mismo el título y 2–3 líneas breves en inglés al abrir el PR** apoyándote en los hechos verificados abajo. Si pasan ~14 días sin respuesta, un recordatorio amable breve suele destrabar el merge (precedente real: PR `#90` mergeado el `2026-12-08`, PR `#88` en 15 días, PR `#86` en 4 días).

## 1. Requisitos técnicos y estado de verificación

- [x] Feed local parseado con `feedparser 6.0.14` (`bozo=False`) y `scripts/verify_topic_feeds.rb`:
  - `https://3cucharadas.cl/en/fronteras-chile/` emite `<category>QGIS</category>` literal; los otros dos posts geo sin QGIS no lo emiten (QGIS solo cosecha entradas con categoría `QGIS` / `qgis.org`).
  - `pubDate` cumple `%a, %d %b %Y %H:%M:%S %z` (`Sun, 13 Dec 2026 10:00:00 -0300`).
  - `fetch_feeds.py` usa `entry.summary` cuando no existe `entry.content` (compatible con `INV-MB-05`).
- [ ] `https://3cucharadas.cl/feed-geo.xml` desplegado en producción con `HTTP 200` sin redirecciones 301/302.
- [ ] Validado en `https://validator.w3.org/feed/check.cgi?url=https://3cucharadas.cl/feed-geo.xml`.

## 2. Cambio exacto en `data/subscribers.json`

Agregar al final del arreglo JSON en `data/subscribers.json` (esquema vivo verificado el 2026-12-13, incl. PR #90; `en_gb` es el código de inglés en `data/languages.json`):

```json
  {
    "feed": "https://3cucharadas.cl/feed-geo.xml",
    "name": "3 Cucharadas (Cristián Labra)",
    "shortname": "3cucharadas",
    "is_active": true,
    "logo": "3cucharadas.png",
    "languages": {
      "available": [
        "en_gb"
      ],
      "main": "en_gb"
    }
  }
```

## 3. Logo a incluir en el mismo PR

Copiar el logo limpio del blog a `static/img/logos/3cucharadas.png` dentro del fork (fuente local: `difusion/outreach/assets/3cucharadas-qgis-logo.png`, 256×256 PNG optimizado).

## 4. Hechos base para tu redacción manual del PR

- Blog personal independiente (no comercial): `https://3cucharadas.cl/`
- Feed geoespacial EN: `https://3cucharadas.cl/feed-geo.xml` (contiene 3 posts geoespaciales, de los cuales 1 actualmente lleva `<category>QGIS</category>` — comprobar en una cosecha real que aparece).
- Post elegible para QGIS: `https://3cucharadas.cl/en/fronteras-chile/` (usa QGIS 4.4 / PyQGIS para los mapas comparativos de 6.862 unidades vecinales en Chile; análisis documentado con datos de figuras descargables, sin repositorio de scripts enlazado).
- El PR solo modifica `data/subscribers.json` y agrega `static/img/logos/3cucharadas.png`.
