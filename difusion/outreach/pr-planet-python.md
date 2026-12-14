# Paquete de alta — Planet Python (`planetpython.org`)

- **Repositorio:** `https://github.com/python/planet`
- **Canal:** Pull Request editando `config/config.ini` (o Issue con la misma plantilla de 5 checkboxes)
- **Estado:** Preparado (espera despliegue de `/feed-python.xml`, decisión sobre inclusión del HUD de KDE y validación real en W3C Feed Validator)

## 1. Cambio exacto en `config/config.ini`

Agregar la entrada de 2 líneas y ordenar **obligatoriamente** con `cd config && python sort-ini.py` (orden lexicográfico case-sensitive por `name`):

```ini
[https://3cucharadas.cl/feed-python.xml]
name = 3 Cucharadas (Cristián Labra)
```

*(Nota: al empezar por `3`, `sort-ini.py` lo ubica en la sección numérica al principio; si prefieres ordenarlo bajo `C`, usa `name = Cristián Labra (3 Cucharadas)`.)*

## 2. Control de calidad previo (criterio editorial)

`/feed-python.xml` emite **3 posts EN centrados en Python** (se excluyó deliberadamente `ai-quota-hud-kde` por tener foco KDE/QML):
1. `fronteras-chile` (SciPy, Shapely, GeoPandas, NetworkX, scikit-learn, Pyogrio, DuckDB)
2. `avaluo-vulnerabilidad-unidad-vecinal` (DuckDB + Python geoespacial sobre 9,4 M de predios)
3. `bayes_hiperparametros` (optimización bayesiana, H2O, XGBoost, EBM en Python)

## 3. Plantilla de PR / Issue (`PULL_REQUEST_TEMPLATE.md`)

**Título sugerido:** `Add 3 Cucharadas (Python) feed`

> **No marcar la casilla W3C como `[x]` hasta desplegar `/feed-python.xml` y obtener validación verde en vivo.**

```markdown
- [ ] I have validated my feed using the W3C Feed Validation Service (https://validator.w3.org/feed/check.cgi?url=https://3cucharadas.cl/feed-python.xml)
- [x] My feed is Python-specific (filtered tag/category feed, not the general site feed)
- [x] My feed contains only content related to Python, Python libraries/tools, or topics of interest to the Python community
- [x] I understand it may take several hours for Planet Python to fetch new entries
- [x] My feed contains only content in English language

Independent personal technical blog (`https://3cucharadas.cl/`) covering spatial data analysis (`geopandas`, `shapely`, `scipy`, `duckdb`, `scikit-learn`) and applied ML/MLOps in Python.

Feed URL: https://3cucharadas.cl/feed-python.xml
```
