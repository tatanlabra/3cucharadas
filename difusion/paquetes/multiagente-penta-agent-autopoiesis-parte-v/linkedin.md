# LinkedIn — Pack nativo (Prioridad 1 · español de Chile + respuesta EN)

> Estado canónico: **publicado y verificado** en `3cucharadas.cl`. Ninguna pieza de LinkedIn fue publicada automáticamente.

## Respuesta a comentario propio en LinkedIn (EN · escueta · Prioridad 1a — hoy)

Hilo objetivo: `https://lnkd.in/p/dk3j7n-z` (listo para copiar y pegar):

> Quick follow-up: I ended up inspecting `funes` and adapting its core retrieval ideas into my own local harness rather than adopting it directly—keeping my privacy gates and adding 95% CI longitudinal tracking.
>
> Leaving the current audit and benchmarks here (plus the `v3.2` runnable companion), though only time and repeated runs will tell what real effects hold up:
>
> Write-up: https://3cucharadas.cl/en/ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-v/?utm_source=linkedin&utm_medium=comment&utm_campaign=autopoiesis_parte_v
> Repo (`v3.2`): https://github.com/tatanlabra/penta-agent

---

## Adjunto principal recomendado para el post nativo (carrusel PDF nativo 4:5 · espaciar 24 h tras `bayes-hiperparametros-r`)

- **Carrusel editorial 5 láminas (vectorial, Fira Sans embebida, enlace UTM clickeable):**
  `linkedin/out/carrusel-linkedin.pdf` (verificado `passed: true`, inspección visual 5/5 en `linkedin/out/visual-review.json`).
  - Lámina 01: Autopsia de Harness2 (`483` propuestas idénticas, `0` aplicadas) y 4 reglas de biología/cibernética en terminal.
  - Lámina 02: Alternativa 0-cuota en Capa 1 — una caché en Python puro con revalidación `stat` (`11×` más rápida, sin TTL fijo entre consultas, `gold v5` `15/15` Wilson `[0,80–1,00]`).
  - Lámina 03 (placa oscura): Migración a Rust en 4 regímenes reales (`3,12× → 1,92× [1,78–2,24]`) y alerta automática `rollback_candidate`.
  - Lámina 04: Por qué descarté un archivo `.duckdb` por DuckDB en memoria sellado (`183.157` filas en `3,3–3,8 s`) + auditoría triple de `68` P0/P1 cerrados en código.
  - Lámina 05: Comandos reproducibles en `tatanlabra/penta-agent` (`v3.2`, `< 10 s`), fronteras abiertas y botón clickeable a `3cucharadas.cl`.
- **Alternativa de imagen única:** `media/slide-04-rust-y-tridente.png` o `media/slide-02b-mapa-conceptual-memoria.png`.

---

## Variante A — Español de Chile (recomendada · enlaces directos en el cuerpo)

Hace unos meses publiqué que mi sistema local de agentes de código tenía un circuito de autopoiesis (automejora controlada).

Antes de volver a mostrarlo en público, me hice una pregunta incómoda: **¿esto está mejorando mi trabajo real hoy, o quedó atrapado en el papel?**

Al congelar las bitácoras descubrí que mi primer laboratorio (Harness2) había emitido **483 propuestas idénticas seguidas** y aplicado **exactamente cero** a producción. Ahí entendí el error de fondo: creer que la autopoiesis es un módulo que se programa una vez y queda cerrado.

En la práctica, la autopoiesis operativa es una **deriva continua forzada por cuotas finitas** —ventanas de 5 horas y 7 días entre Anthropic, OpenAI y Google— y sostenida por mediciones permanentes con **intervalos de confianza al 95 %**:

1. **Alternativas locales sin tokens (y una grieta cerrada a tiempo):** tomando patrones de `funes`, Graphiti, Letta y Mem0 (sin incrustar frameworks como cajas negras), probé una caché en Python puro con **revalidación `stat` en cada consulta** sobre las 573 fuentes monitoreadas —tras una revisión de Claude que detectó una ventana ciega TTL de 1 segundo—. En reposo real (156 llamadas sobre 52 consultas, IC 95 % agrupado por consulta), la carga de filas bajó de **26,4 a 2,4 ms (11× más rápida)** y el tiempo estable de **90,3 [88,7–91,9] a 67,4 [64,2–70,5] ms**, manteniendo 0 fallos en el banco dorado (`15/15` abstenciones con intervalo Wilson `[0,80–1,00]`).
2. **Migraciones como pruebas reversibles, no trofeos:** migré la búsqueda literal sobre 7,64 GB de sesiones a un escáner Rust sin dependencias (`layer3-fastscan`, paridad `10/10`, victorias `10/10`, prueba exacta de signos bilateral `p = 0,00195` bajo H0). En disco frío marcó **3,12× [2,64–3,78]**. Pero al reevaluarlo en reposo real con caché de disco caliente, Python bajó a 5,97 s y Rust a 2,79 s: **1,92× [1,78–2,24]** —y mi propio monitor longitudinal lo marcó automáticamente como **`rollback_candidate`** por caer bajo 2,0×.
3. **DuckDB en memoria sin bases duplicadas y auditoría de tres familias:** descarté crear un archivo `.duckdb` persistente al medir que re-escanear sesiones superaba 60 s; en su lugar, **DuckDB en memoria sellado** (`0` archivos `.duckdb`, `enable_external_access = false`) consulta **183.157 filas** en **3,3 a 3,8 s**, sumando un hook `PostToolUse` *fail-closed* (`p95 en reposo < 100 ms`, permisos `0600`). Cruzar OpenAI, Anthropic y Google sobre el código cerró **68 fallos reales P0/P1** (además de 9 P0 interceptados en diseño previo).

La lección central de esta parte V: un sistema solo evoluciona de verdad cuando diseñas tus propias mediciones para que puedan llevarte la contraria.

También publiqué el repositorio saneado **`tatanlabra/penta-agent` (`v3.2`)** con los módulos ejecutables clave y dos comandos reproducibles en menos de diez segundos (`python3 examples/demo_parte_v.py` ejecuta 4 pasos con biblioteca estándar de Python 3.11+ y añade el 5.º paso SQL en memoria si instalas `duckdb` opcional de `requirements-optional.txt`, omitiéndolo de forma explícita si falta; `python3 examples/reproduce_part_v_stats.py` verifica las cifras al decimal, sin Qdrant ni claves).

Artículo completo (4 figuras con IC 95 %, mapa trazable de memoria y referencias verificadas):
https://3cucharadas.cl/ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-v/?utm_source=linkedin&utm_medium=social&utm_campaign=autopoiesis_parte_v

Repositorio público saneado (`v3.2`):
https://github.com/tatanlabra/penta-agent

¿Cómo están evitando en sus equipos que los flujos con agentes se queden en una foto optimista del primer día?

#IA #AgentesIA #IngenieriaDeSoftware #Rust #DuckDB #Multiagentes

---

## Variante B — English (optional international post · links directly in body)

Months ago I wrote about building a self-improving ("autopoietic") local coding-agent loop. Auditing my real logs taught me a sharper lesson: operational autopoiesis is never finished—it is an ongoing drift forced by **finite cross-provider quotas** and kept honest by **permanent 95% CI monitoring**:

- **Zero-token local alternatives with error bars:** adapting patterns from `funes`, Graphiti, Letta, and Mem0 (without black-box frameworks), a `stat`-revalidated Python cache closed a 1-second TTL secret-leak window caught by Claude and cut idle row loading **11x** (`26.4 → 2.4 ms`, case-clustered 95% CI across 156 calls / 52 queries) with zero `gold v5` failures and honest 95% Wilson CIs (`[0.80, 1.00]` on 15/15 abstentions).
- **Migrations as reversible trials over time:** a zero-dependency Rust scanner over 7.64 GB of transcripts (`10/10` exact parity, `10/10` wins, two-sided exact sign test `p = 0.00195` under H0) hit **3.12x [2.64–3.78]** on a cold disk cache—yet dropped to **1.92x [1.78–2.24]** at idle on a warm OS page cache, causing my own longitudinal monitor to automatically flag it as a `rollback_candidate`.
- **Sandboxed in-memory DuckDB & three-family hostile audit:** rejecting a materialized `.duckdb` file in favor of zero-file in-memory DuckDB (`183,157` rows in `3.3–3.8 s`, `enable_external_access = false`) plus sequential reviews across Google, OpenAI, and Anthropic closed **68 real P0/P1 code bugs** (plus 9 pre-code P0 design flaws).

Full write-up (charts, explicit limits, and references):
https://3cucharadas.cl/en/ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-v/?utm_source=linkedin&utm_medium=social&utm_campaign=autopoiesis_parte_v

Sanitized public companion (`v3.2`, `< 10 s` demo via `python3 examples/demo_parte_v.py` — 4 stdlib-only steps plus optional in-memory DuckDB step when `requirements-optional.txt` is installed, explicitly skipped otherwise — and stats verifier `python3 examples/reproduce_part_v_stats.py`, no Qdrant or API keys required):
https://github.com/tatanlabra/penta-agent
