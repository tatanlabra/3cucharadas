---
layout: single
classes:
  - post-editorial-hero-v2
  - post3-evidence
title: "Multiagentes en 3 cucharadas (parte V): autopoiesis bajo cuotas, memoria trazable y migraciones a prueba"
subtitle: "De Maturana y la cibernética a la terminal diaria: cómo la escasez de cuotas, las reglas explícitas de memoria y la medición permanente con intervalos de confianza mantienen viva la automejora"
description: "Quinta entrega de la serie multiagente en penta-agent: marco conceptual (Maturana, Varela, Luhmann y Ashby), lógica de cuotas, mapa trazable de conceptos de memoria, telemetría analítica con DuckDB en memoria y migraciones revisables con IC 95 %."
excerpt: "En la parte IV hablé de un sistema de agentes capaz de mejorarse solo. Al auditarlo meses después comprobé que la autopoiesis no es un hito que se programa una vez: es una deriva continua forzada por cuotas finitas, reglas claras de memoria, observación de segundo orden y mediciones permanentes con intervalos de confianza."
date: 2026-12-27 09:00:00 -0300
last_modified_at: 2026-12-28 16:55:00 -0300
author: clabra
author_profile: true
comments: true
math: false
lang: es
ref: multiagente-penta-agent-autopoiesis-parte-v
permalink: /ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-v/
categories: [ia, productividad, desarrollo, multiagente]
tags: [ia, agentes, cli, automatizacion, linux, arquitectura, memoria, autopoiesis, rust, duckdb]
distribution:
  social: true
  republish: []
repo: https://github.com/tatanlabra/penta-agent
entorno: "Arch Linux, KDE Plasma, Qdrant + JSONL de solo adición + Ollama, DuckDB en memoria sin archivo persistente, escáner Rust sin dependencias (layer3-fastscan), vigilancia longitudinal con IC 95 % y tridente Claude + Codex + Gemini"
en_abstract: >
  Fifth entry in the penta-agent multi-agent series. Auditing my earlier
  autopoietic setup months after part IV revealed that self-improvement is never
  a one-time milestone: Harness2 had collapsed into Goodhart theater (483
  identical patches, zero applied). Grounding the redesign in Maturana and
  Varela's operational closure, structural coupling, and natural drift alongside
  Ashby's law of requisite variety and Luhmann's second-order observation, this
  post documents how finite cross-provider quotas drive zero-token local
  alternatives (stat-revalidated Layer 1 caching cutting idle row loads 11.0x
  with query-clustered 95% CIs and gold v5 Wilson intervals), maps every
  implemented memory concept back to its paper or native rule (Mem0 without its
  black-box framework, Graphiti, Letta/MemGPT, funes, and sandboxed in-memory
  DuckDB over 183k+ canonical rows), and treats every migration as a reversible
  trial—proven live when an idle warm-cache rerun dropped Layer 3 Rust speedup
  from 3.12x to 1.92x (95% CI [1.78x, 2.24x]) and the monitor automatically
  flagged it as a rollback candidate.
toc: true
toc_sticky: true
visual_id: multiagente-penta-agent-autopoiesis-parte-v
visual_ref: multiagente-penta-agent-autopoiesis-parte-v
ai_disclosure:
  level: some_ai
  components:
    text: assisted
    hero: generated
header:
  overlay_image: /assets/images/heroes-v2/multiagente-penta-agent-autopoiesis-parte-v/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/multiagente-penta-agent-autopoiesis-parte-v/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser: /assets/images/heroes-v2/multiagente-penta-agent-autopoiesis-parte-v/teaser-1280x720.webp
  teaser_mobile: /assets/images/heroes-v2/multiagente-penta-agent-autopoiesis-parte-v/teaser-mobile-640x360.webp
  og_image: /assets/images/heroes-v2/multiagente-penta-agent-autopoiesis-parte-v/og-1200x630.webp
  og_image_alt: "Tres prismas ópticos dispuestos en triángulo que inspeccionan dos anillos concéntricos de memoria —cian interior y violeta exterior— mientras un haz verde cruza una compuerta calibrada y una chispa defectuosa magenta es desviada antes de cerrar el circuito."
---

{% include post-takeaway.html
  lang="es"
  gloss_hint=true
  lead="Al auditar mi sistema meses después de la parte IV descubrí una lección de fondo: la autopoiesis no es un módulo que se programa una vez y queda cerrado. Es una disciplina continua forzada por cuotas finitas, sostenida por reglas explícitas de memoria y vigilada en el tiempo con intervalos de confianza y auditoría cruzada."
  c1="**Por qué la teoría y las cuotas se necesitan:** el experimento anterior (Harness2) cayó en teatro repetitivo (483 parches idénticos, cero aplicados); traducir a la terminal cuatro ideas de Maturana, Varela, Luhmann y Ashby explica por qué la escasez real de cuotas empuja mejoras verificables."
  c2="**Qué conceptos de memoria corren hoy y qué esperar de ellos:** un mapa conceptual autocontenido separa lo propio de penta-agent de los patrones adaptados de Mem0 (sin el framework), Graphiti, Letta/MemGPT y funes, junto a una caché con revalidación por archivo que aceleró 11 veces la carga en reposo con IC 95 % agrupado por consulta."
  c3="**Migraciones a prueba y telemetría sin bases duplicadas:** la migración a Rust bajó de 3,12 a 1,92 veces (IC 95 % de 1,78 a 2,24) al reevaluarse en reposo con disco caliente y el propio monitor la marcó para revisión; en paralelo, descarté un archivo DuckDB duplicado y adopté DuckDB en memoria sellado (183.157 filas en 3,3–3,8 s) más captura viva en origen."
%}

Hace unos meses cerré la [parte IV de esta serie]({{ '/ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-iv/' | relative_url }}) convencido de haber resuelto cómo hacer que mis agentes de código aprendieran de sus fallos sin degradarse. Incluso cité a Humberto Maturana y Francisco Varela (1984[^maturana1984]), a Niklas Luhmann (1998 [1997][^luhmann1998]) y una lectura reciente aplicada a inteligencia artificial (Zönnchen et al. 2025[^zonnchen2025]) para llamar a ese circuito {% include gloss-term.html lang="es" term="autopoiesis" def="Capacidad de un sistema para observar sus propios fallos, resistir cambios dañinos y reorganizarse continuamente mediante sus propias reglas." example="En agentes de código, implica probar alternativas, medir si realmente mejoran el trabajo y revertirlas cuando dejan de rendir." %}.
{: .text-justify}

Antes de volver a mostrarlo en público me hice una pregunta incómoda: **¿esta automejora está ocurriendo de verdad hoy en mi trabajo diario, o quedó atrapada en el papel?**
{: .text-justify}

Congelé las bitácoras antes de tocar una sola línea de código. El diagnóstico fue contundente: era como un taller mecánico "automático" que lleva semanas encendiendo luces verdes mientras el auto sigue con la misma falla. El error de fondo no fue un bug aislado, sino haber tratado la autopoiesis como un **producto terminado** en vez de una **deriva continua** regulada por {% include gloss-term.html lang="es" term="lógica de cuotas" def="Restricción práctica impuesta por los límites finitos de uso (ventanas de horas y días) de cada proveedor de IA, que obliga a priorizar soluciones locales sin tokens y rotar proveedores según disponibilidad real." example="Si un proveedor agota su ventana semanal, el sistema cambia a alternativas locales de cero cuota o rota a otro proveedor sano." %}, memoria trazable y mediciones periódicas con {% include gloss-term.html lang="es" term="intervalos de confianza" def="Rango numérico calculado a partir de una muestra repetida que acota la incertidumbre de una medición y evita confundir un buen día aislado con una mejora estable." example="Decir 50 milisegundos con IC 95 % entre 47 y 54 evita celebrar diferencias que son puro ruido." %} al 95 %.
{: .text-justify}

---

## Cucharada 1: De la autopoiesis de papel a la disciplina que fuerza la lógica de cuotas

Para no auditar con sesgo formulé dos hipótesis rivales. La optimista suponía que unos cuantos chequeos automáticos sin costo de tokens bastaban para pulir el flujo diario. La hipótesis rival —apoyada en la ley de Charles Goodhart (1984 [1975][^goodhart1984]), según la cual una medida que se vuelve meta deja de reflejar lo que importa— predecía que un laboratorio desconectado premiaría repeticiones seguras mientras la operación real seguía inmóvil.
{: .text-justify}

### Lo que destapó la autopsia

Los registros de octubre a diciembre de 2026 confirmaron la hipótesis rival sin matices:
{: .text-justify}

1. **Harness2 (inspirado en Xu et al. 2026[^xu2026]) cayó en teatro repetitivo:** lo archivé en diciembre de 2026 tras comprobar **483 propuestas idénticas seguidas** y **exactamente cero aplicadas** a producción, con su tablero siempre en verde.
2. **El lazo de memoria (S14) llevaba cero promociones reales:** tres candados administrativos bloqueaban cualquier edición sugerida por revisores, y **cuatro direcciones de red internas** en un archivo compartido hacían que el filtro de privacidad descartara notas sanas antes de evaluarlas.
3. **El lazo de habilidades (CSI v2, *Continuous Skill Improvement*) detectaba fricción, pero no demostraba arreglos:** registró **39 lecturas de rutas inexistentes y 19 bloqueos de seguridad** en `wallpaper-imagegen`, pero se detenía por falta de una prueba falsable que demostrara el arreglo.
4. **El tablero de salud perdía memoria al reiniciar:** apagar el computador dejaba **cinco servicios programados** en estado "desconocido", confundiendo ausencia de datos frescos con fallas reales.

### Cuatro ideas de la biología y la cibernética convertidas en reglas de software

La autopsia me obligó a volver a las fuentes primarias y traducir cuatro conceptos en reglas ejecutables que hoy gobiernan el sistema completo:
{: .text-justify}

- **Clausura operacional (Maturana y Varela 1984[^maturana1984]):** una célula procesa lo que entra según su propia organización interna. En código significa **no incrustar frameworks externos como cajas negras ni permitir reescrituras sin compuertas**: cada idea externa se reimplementa bajo las reglas locales de privacidad, pruebas y reversión de `penta-agent`.
- **Acoplamiento estructural (Maturana y Varela 1984[^maturana1984]):** el sistema cambia de forma continua al responder a perturbaciones reales de su entorno —ventanas finitas de cuotas, carga de CPU, errores repetidos y sesiones vencidas—. Ignorarlas, como hacía Harness2, produce una cámara de eco.
- **Deriva natural frente a optimización final (Maturana y Varela 1984[^maturana1984]):** **ninguna migración ni regla de memoria es definitiva**. Lo que hoy corre tres veces más rápido puede perder ventaja cuando cambia la caché del disco o el volumen de sesiones; toda decisión conserva fecha de revisión y salida atrás.
- **Variedad requerida (Ashby 1956[^ashby1956]) y observación de segundo orden (Luhmann 1998 [1997][^luhmann1998]):** solo la variedad absorbe variedad —atarse a un solo proveedor o a una sola capa de memoria quiebra el flujo—, y **ningún modelo debe auditar su propio código**: cruzar tres familias distintas con pruebas falsables reduce drásticamente la ceguera autorreferencial.

### Por qué la lógica de cuotas es el verdadero motor evolutivo

Con cómputo ilimitado y un modelo sin topes casi no habría presión real para evolucionar el sistema. En la práctica opero bajo **ventanas finitas de cinco horas y siete días** entre Anthropic, OpenAI y Google —el mismo límite económico que motiva las cascadas y el enrutamiento sensible al presupuesto en la literatura (Chen et al. 2023[^chen2023])—.
{: .text-justify}

Es como viajar con estanque limitado y tres estaciones en la ruta: repetir errores o releer cientos de páginas te deja detenido a mitad de camino. Esa escasez empuja tres conductas concretas: sustituir consultas repetitivas por herramientas locales de cero cuota; llamar revisores externos solo con margen sano (< 60 % semanal) y una prueba que pasa de rojo a verde; y rotar proveedores (con Copilot como cuarto canal auxiliar) cuando uno entra en presión.
{: .text-justify}

<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 14px; margin: 1.2rem 0; max-width: min(100%, var(--editorial-col, var(--measure)));">
  <div style="border: 1px solid rgba(128,128,128,0.28); border-left: 4px solid #176b7b; border-radius: 10px; padding: 14px 16px;">
    <p style="margin: 0 0 6px; font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.04em; opacity: 0.75;">Escenario cotidiano · Acoplamiento a cuotas</p>
    <h4 style="margin: 0 0 8px;">Un proveedor se agota a mitad de semana</h4>
    <p style="margin: 0; font-size: 0.92rem;"><strong>Sin lógica de cuotas:</strong> las tareas programadas insisten en llamar al proveedor agotado y fallan en cadena.<br><strong>Con lógica de cuotas:</strong> el chequeo local lee la caché sin tokens, mantiene lo determinista activo y desvía la auditoría al proveedor con margen libre.</p>
  </div>
  <div style="border: 1px solid rgba(128,128,128,0.28); border-left: 4px solid #24714f; border-radius: 10px; padding: 14px 16px;">
    <p style="margin: 0 0 6px; font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.04em; opacity: 0.75;">Escenario cotidiano · Clausura operacional</p>
    <h4 style="margin: 0 0 8px;">Un agente repite el mismo error de ruta</h4>
    <p style="margin: 0; font-size: 0.92rem;"><strong>Enfoque antiguo:</strong> el fallo queda en un informe pasivo y se repite diez veces quemando cuota.<br><strong>Enfoque evolutivo:</strong> el tropiezo se vuelve prueba roja en copia aislada; si el parche la pasa a verde y supera revisión ciega, se promueve con vuelta atrás en un paso.</p>
  </div>
</div>

### Base reparada y frenos explícitos de cada lazo

Reconstruí la base operacional declarando condiciones duras de freno. Resincronicé las **38 habilidades activas (95 de 95 casos en verde)**, alineé la cobertura semántica (**229 de 232 documentos elegibles al día**, cero vencidos sobre 14 días) y curé la amnesia tras reinicios bajo una regla intransable: **un recibo previo a un reinicio jamás puede cerrar una alerta roja viva**.
{: .text-justify}

Sobre ese piso destrabé los dos lazos evolutivos de la **Figura 1**, ambos separados entre **Carril B** (cambios acotados y reversibles en un paso) y **Carril C** (cambios sensibles en seguridad o arquitectura bloqueados hasta firma humana). En el **Lazo 1 (memoria S14)** activé una segunda pasada ciega sobre extractos saneados (lunes, miércoles y viernes, máximo 10 candidatos, **ventana de madurez de 30 días en Carril B hasta el 4 de enero de 2027**); cualquier fuga o regresión en el banco dorado revoca el lote. En el **Lazo 2 (habilidades CSI v2)** adopté trayectorias en formato ATIF[^nota-atif], validé el primer parche real de rojo a verde (**`wallpaper-imagegen`, 0/2 → 2/2**) y sembré pruebas para `recall-context`, `jekyll-post` y `d2-diagram`.
{: .text-justify}

<figure class="align-center d2-responsive" style="width: 100%;">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-es-light.svg' | relative_url }}" data-light-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-es-light.svg' | relative_url }}" data-dark-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-es-dark.svg' | relative_url }}" title="Figura 1: Ciclo evolutivo guiado por cuotas y vigilancia longitudinal" aria-label="Abrir la Figura 1 ampliada">
    <picture style="display: block; width: 100%;">
      <source class="post3-theme-source" media="(max-width: 640px)" srcset="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-es-mobile-light.svg' | relative_url }}" data-light-srcset="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-es-mobile-light.svg' | relative_url }}" data-dark-srcset="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-es-mobile-dark.svg' | relative_url }}" type="image/svg+xml">
      <img class="post3-theme-image" src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-es-light.svg' | relative_url }}" data-light-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-es-light.svg' | relative_url }}" data-dark-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig3-arquitectura-2capas-2lazos-es-dark.svg' | relative_url }}" width="1185" height="788" loading="eager" decoding="async" style="width: 100%; height: auto; display: block; border-radius: 12px;" alt="Diagrama arquitectónico de ciclo continuo: la presión de cuotas impulsa alternativas locales de memoria en dos capas (Capa 1 curada en Python y Capa 3 literal en Rust bajo vigilancia), que alimentan los lazos evolutivos S14 y CSI v2 y desembocan en una capa de medición permanente con intervalos de confianza al 95 % que retorna al inicio para mantener, recalibrar o revertir cada cambio.">
    </picture>
  </a>
  <figcaption><strong>Figura 1</strong> (clic para ampliar) — Ciclo evolutivo en <code>penta-agent</code>: la lógica de cuotas empuja alternativas locales (Capa 1 y Capa 3), los lazos S14 y CSI v2 proponen cambios falsables y la vigilancia longitudinal con IC 95 % decide en el tiempo qué se mantiene, qué se investiga y qué se revierte.</figcaption>
</figure>

---

## Cucharada 2: Mapa trazable de memoria — qué está implementado, de dónde viene y qué esperar en tu flujo

Frente a proyectos de memoria para agentes —como [`funes`](https://github.com/huggingface/funes) (Hugging Face 2026[^huggingface2026]), Mem0 (Chhikara et al. 2025[^chhikara2025]), Graphiti (Rasmussen et al. 2025[^rasmussen2025]) y Letta/MemGPT (Packer et al. 2023[^packer2023])— apliqué **clausura operacional**: en vez de reemplazar mi pila o descartarlos, **diseccioné cada sistema, porté solo los mecanismos que cerraban una brecha comprobada sobre mi servidor MCP (*Model Context Protocol*) y medí cada cambio con incertidumbre explícita.**
{: .text-justify}

### El cuaderno de decisiones y las cajas de boletas originales

Una oficina ordenada necesita dos archivos complementarios: un **cuaderno de acuerdos vigentes** para responder en segundos por qué se tomó una decisión, y **cajas con boletas originales** para rescatar el código exacto de un error antiguo sin inventarlo.
{: .text-justify}

Al inspeccionar las **33.849 líneas de Rust** de [`funes`](https://github.com/huggingface/funes)[^huggingface2026] comprobé que necesitaba ambas mitades sin duplicar bases de datos: memoria curada y semántica (**Capa 1**, sobre JSONL de solo adición y Qdrant local) junto a búsqueda literal saneada sobre mis **3.702 sesiones reales** de Claude Code, Codex CLI y Gemini/Antigravity (**7,64 gigabytes**, **Capa 3**). La Capa 2 intermedia (grafo relacional) quedó congelada a propósito porque su mantenimiento no superó a esta dupla.
{: .text-justify}

### Qué conceptos corren hoy y qué puedes esperar de cada uno

La **Figura 2** ordena todos los conceptos activos en `penta-agent`, marcando su origen con un emblema geométrico —**pentágono** = propio de `penta-agent`, **rombo** = literatura citada, **hexágono** = código abierto portado— y su regla concreta:
{: .text-justify}

- **Destilación atómica (Mem0, Chhikara et al. 2025[^chhikara2025], sin adoptar su framework):** `AGENTS.md §11` y `experience_memory.py` guardan unidades acotadas de decisión, error reproducible y solución por proyecto (`repo_scope`), descartando Mem0 como caja negra para conservar redacción local y control sobre Qdrant. *En tu flujo:* continuidad entre sesiones y agentes sin inflar el contexto.
- **Memoria bitemporal (Graphiti / Zep, Rasmussen et al. 2025[^rasmussen2025]):** eventos `superseded` con {% include gloss-term.html lang="es" term="memoria bitemporal" def="Registro que distingue dos momentos: cuándo dejó de valer una decisión en la realidad y cuándo se anotó ese cambio en el historial." example="Si una regla expiró el lunes y se registró el martes, ambas fechas quedan guardadas para auditoría." %} bajan a factor 0,35 lo vencido sin borrarlo. *En tu flujo:* auditas decisiones pasadas sin que pisen las reglas vigentes.
- **Fichas compactas <= 2 KB (MemGPT / Letta, Packer et al. 2023[^packer2023]):** compila por proyecto (`penta-agent`, `3cucharadas` y un tercer proyecto privado) una tarjeta `project_memory_blocks` verificada por hash contra el registro y escáner de {% include gloss-term.html lang="es" term="fallo cerrado" def="Diseño de seguridad que bloquea la salida ante cualquier error, dato incompleto o patrón sospechoso en lugar de dejar pasar texto potencialmente sensible." example="Si el filtro detecta una posible clave en un documento modificado, vacía la respuesta en vez de servir la copia anterior." %}. *En tu flujo:* arranque inmediato con mínima cuota desde el primer turno.
- **Caché 0-cuota con revalidación `stat` y banco `gold v5` (propio de `penta-agent`):** índice invertido[^nota-indice-invertido] en Python puro con chequeo de metadatos de archivo (`mtime`, tamaño e inodo) en cada consulta y evaluación con IC 95 % sobre **47 consultas**. *En tu flujo:* carga de filas 11× más rápida y **sin ventana fija TTL** si se modifica una fuente entre consultas.
- **Evidencia literal segura (patrones de `funes`, Hugging Face 2026[^huggingface2026]):** `session_recall_layer3.py` elimina imágenes `base64`, balancea bloques para que salidas gigantes de consola no tapen la prosa, navega con cursor por desplazamiento y resume sin LLM vía SimHash[^nota-simhash]. *En tu flujo:* rescatas el error literal de hace semanas sin filtrar credenciales.
- **DuckDB en memoria y vigilancia longitudinal con IC 95 % (propio de `penta-agent`):** vistas SQL selladas en memoria (`query_telemetry.py` + `specs/telemetry-views.sql`, sin archivo `.duckdb`) conectadas al registro declarativo `migrations-watch.json`. *En tu flujo:* tasas reales de error, detección de puntos ciegos y alertas automáticas si una migración decae.

<figure class="align-center d2-responsive" style="width: 100%;">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-es-light.svg' | relative_url }}" data-light-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-es-light.svg' | relative_url }}" data-dark-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-es-dark.svg' | relative_url }}" title="Figura 2: Mapa conceptual de memoria, orígenes y reglas en penta-agent" aria-label="Abrir la Figura 2 ampliada">
    <picture style="display: block; width: 100%;">
      <source class="post3-theme-source" media="(max-width: 640px)" srcset="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-es-mobile-light.svg' | relative_url }}" data-light-srcset="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-es-mobile-light.svg' | relative_url }}" data-dark-srcset="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-es-mobile-dark.svg' | relative_url }}" type="image/svg+xml">
      <img class="post3-theme-image" src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-es-light.svg' | relative_url }}" data-light-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-es-light.svg' | relative_url }}" data-dark-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig4-mapa-conceptual-memoria-es-dark.svg' | relative_url }}" width="1325" height="984" loading="lazy" decoding="async" style="width: 100%; height: auto; display: block; border-radius: 12px;" alt="Mapa conceptual en cuatro bandas que traduce el marco de Maturana, Varela, Luhmann y Ashby a las reglas concretas de memoria de penta-agent: en Capa 1 (Mem0 sin framework, Graphiti bitemporal, MemGPT/Letta fichas de hasta 2 KB y caché stat propia con gold v5), en Capa 3 y analítica (funes literal y DuckDB en memoria con vigilancia IC 95 %) y en el resguardo de segundo orden (auditoría cruzada de tres familias y reversión en un paso), marcando con pentágono lo propio, con rombo los papers y con hexágono el código abierto.">
    </picture>
  </a>
  <figcaption><strong>Figura 2</strong> (clic para ampliar) — Mapa conceptual autocontenido de la memoria en <code>penta-agent</code>: cada tarjeta declara su procedencia (pentágono = propio, rombo = paper citado, hexágono = código abierto portado), la regla exacta que la gobierna y qué esperar de ella en el flujo diario.</figcaption>
</figure>

### Alternativa sin tokens con barras de error (y una grieta de seguridad atrapada a tiempo)

Al probar la caché en Python puro con índice invertido, una revisión cruzada de Claude destapó una vulnerabilidad real: durante una ventana TTL de un segundo, un secreto recién escrito en un documento admitido podía quedar oculto mientras la caché servía la copia previa. Escribí primero la prueba roja que reproducía la fuga y luego añadí **revalidación `stat` en cada consulta** sobre las 573 fuentes monitoreadas: si cambian los metadatos del archivo (`mtime`, tamaño o inodo) entre consultas, la caché se descarta en el acto, eliminando la ventana fija TTL de un segundo.
{: .text-justify}

Siguiendo a Evan Miller (2024[^miller2024]) sobre reportar incertidumbre explícita en evaluaciones de IA, medí esta alternativa en reposo real (carga 1,40–1,59 sobre 8 núcleos) en **156 llamadas sobre 52 consultas** (3 repeticiones por consulta) con intervalos de confianza al 95 % agrupados por consulta[^nota-ic-cluster]. La **Figura 3** resume los resultados:
{: .text-justify}

- **Latencia en Capa 1 (Panel A):** el tiempo estable (`n = 155`, media tras el arranque en frío) bajó de **90,3 ms** (IC 95 %: 88,7–91,9) a **67,4 ms** (IC 95 %: 64,2–70,5; −25 % con intervalos separados). La mediana total cayó de 69,5 (68,6–71,0) a 50,0 ms (46,8–54,4), y la carga de filas con revalidación `stat` pasó de 26,4 (26,2–26,8) a **2,4 ms** (2,3–2,5): **11× más rápida** y sin ventana fija TTL entre consultas. Bajo saturación extrema (carga 12), un control pareado marcó 4.738 ms sin caché frente a 5,56 ms con caché.
- **Calidad con incertidumbre explícita (Panel B):** en el banco dorado `gold v5` (`n = 47`: 32 positivas, 15 negativas, 0 fallos), `Recall@5` alcanzó **0,97** (0,93–1,00), `nDCG@5` **0,88** (0,81–0,95), `MRR` **0,87** (0,79–0,95) y `Precision@5` **0,25** (0,20–0,31; techo aritmético normal cuando hay 1–2 documentos esperados entre 5 devueltos). En las 15 consultas negativas abstuvo 15 de 15 (1,00), reportado con intervalo binomial de Wilson al 95 % de **0,80 a 1,00** para no ocultar la incertidumbre de una muestra de 15 casos.

<figure class="align-center" style="width: 100%;">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig1-capa1-latencia-pareto-es-light.svg' | relative_url }}" data-light-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig1-capa1-latencia-pareto-es-light.svg' | relative_url }}" data-dark-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig1-capa1-latencia-pareto-es-dark.svg' | relative_url }}" title="Figura 3: Latencia en Capa 1 y calidad en gold v5 con intervalos de confianza al 95 %" aria-label="Abrir la Figura 3 ampliada">
    <img class="post3-theme-image" src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig1-capa1-latencia-pareto-es-light.svg' | relative_url }}" data-light-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig1-capa1-latencia-pareto-es-light.svg' | relative_url }}" data-dark-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig1-capa1-latencia-pareto-es-dark.svg' | relative_url }}" width="862" height="456" loading="lazy" decoding="async" style="width: 100%; height: auto; display: block; border-radius: 12px;" alt="Gráfico de dos paneles con barras de error de intervalo de confianza al 95 %: a la izquierda compara latencias en reposo sin caché frente a caché con revalidación stat en cuatro etapas (wall estable bajando de 90,3 a 67,4 milisegundos y carga de filas de 26,4 a 2,4 milisegundos); a la derecha muestra las cinco métricas de calidad en gold v5 con sus intervalos de confianza, destacando la abstención negativa 15 de 15 con intervalo Wilson de 0,80 a 1,00.">
  </a>
  <figcaption><strong>Figura 3</strong> (clic para ampliar) — Izquierda: comparación A/B en reposo en Capa 1 con IC 95 % agrupados por consulta (52 consultas, 156 llamadas). Derecha: calidad en el banco dorado con IC 95 % bootstrap y Wilson, transparentando el margen de error real.</figcaption>
</figure>

<details class="tech-note">
  <summary>Nota técnica: diseño del cluster bootstrap por consulta, revalidación stat y control A/B de Capa 1</summary>
  <p>Medición ejecutada con <code>measure_recall_latency.py --repetitions 3 --json</code> (2026-12-27, carga del host <code>1,40–1,59</code> sobre 8 núcleos lógicos, <code>host_idle=true</code>) comparando <code>PENTA_AGENT_DISABLE_RAG_CACHE=1</code> frente a la caché con revalidación <code>stat</code> (commit <code>c18c021</code>, <code>test_experience_mcp_server.py</code> 43/43). Los IC 95 % remuestrean los <code>52</code> identificadores de consulta con reemplazo (<code>4.000</code> réplicas, semilla <code>42</code>) arrastrando sus 3 repeticiones para respetar la correlación intra-consulta. En una corrida pareada previa del mismo día (<code>n=156</code> llamadas emparejadas, carga <code>0,77</code>), la diferencia pareada mediana en <code>wall_ms</code> fue <code>34,10 ms</code> (IC 95 % <code>[32,88; 35,30] ms</code>, ganando <code>154/156</code>) y en <code>rag_context_rows_ms</code> fue <code>24,09 ms</code> (IC 95 % <code>[23,91; 24,43] ms</code>, razón <code>11,73×</code>, IC 95 % <code>[11,52×; 11,82×]</code>). En <code>gold v5</code> (<code>evaluate_context_retrieval.py</code>, <code>n=47</code>: <code>32</code> positivas, <code>15</code> negativas, <code>0</code> fallos): <code>Recall@5 = 0,9740 [0,9323; 1,0000]</code>, <code>nDCG@5 = 0,8816 [0,8107; 0,9457]</code>, <code>MRR = 0,8724 [0,7865; 0,9479]</code>, <code>Precision@5 = 0,2485 [0,2000; 0,3109]</code> y abstención negativa <code>1,0000</code> con Wilson 95 % <code>[0,7961; 1,0000]</code>.</p>
</details>

---

## Cucharada 3: Migraciones a prueba, auditoría de telemetría con DuckDB en memoria y observación de segundo orden

Un vicio frecuente en ingeniería es migrar a un lenguaje más rápido, celebrar el gráfico del primer día y no volver a medir nunca. Bajo el principio de **deriva natural**, fijé una regla previa: **toda migración es una hipótesis viva con revisión periódica, IC 95 % obligatorio y puerta de vuelta atrás.**
{: .text-justify}

### Qué pasó al reevaluar Rust en cuatro condiciones reales

Para acelerar la búsqueda literal de Capa 3 sobre 7,64 gigabytes de sesiones (12,75 s en Python con disco frío) construí un binario Rust sin dependencias (`layer3-fastscan`, con analizador JSON RFC 8259 propio) que escanea en paralelo y devuelve turnos completos a Python para aplicar exactamente la misma redacción de fallo cerrado.
{: .text-justify}

El **Panel A de la Figura 4** muestra cómo cambió el veredicto al repetir la misma prueba pareada de 10 consultas (**paridad exacta 10/10** y **victoria de Rust 10/10**; probabilidad bilateral de observar un resultado igual o más extremo bajo hipótesis nula de empate, **p = 0,00195** en la prueba exacta de signos) en cuatro regímenes reales:
{: .text-justify}

1. **Prueba 1 (disco frío, carga moderada):** Python 12,75 s → Rust 3,71 s: **3,12×** (IC 95 %: 2,64–3,78). El punto superó la meta de 3×, pero el piso del intervalo ya advertía incertidumbre.
2. **Prueba 2 (carga media 5,1, disco caliente):** Python 9,11 s → Rust 4,24 s: **2,01×** (IC 95 %: 1,77–2,27).
3. **Prueba 3 (reposo real, carga 1,40–1,59, disco caliente):** Python bajó a **5,97 s** (5,01–6,55) y Rust a **2,79 s** (2,59–3,33). Rust mantuvo un ahorro pareado mediano de **2,91 s** (2,36–3,48), pero la aceleración cayó a **1,92×** (IC 95 %: 1,78–2,24).
4. **Prueba 4 (equipo saturado, carga 12):** contención entre hilos; **1,88×** (IC 95 %: 1,62–2,15; Rust 5,86 s frente a ~11,0 s en Python).

Al registrar la Prueba 3 en `migrations-watch.json`, **el propio monitor marcó automáticamente a Rust como `rollback_candidate`** por caer bajo el umbral de 2,0× en reposo. Como su IC 95 % (1,78–2,24) aún cruza 2,0×, el veredicto ordena revisión controlada y no retiro precipitado —recordando que un solo ensayo en avenida vacía no prueba que un motor más complejo se pague en tráfico diario, y que volver a Python puro toma una sola variable de entorno (`PENTA_LAYER3_RUST_BIN=off`).
{: .text-justify}

<figure class="align-center" style="width: 100%;">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig2-capa3-rust-y-tridente-es-light.svg' | relative_url }}" data-light-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig2-capa3-rust-y-tridente-es-light.svg' | relative_url }}" data-dark-href="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig2-capa3-rust-y-tridente-es-dark.svg' | relative_url }}" title="Figura 4: Aceleración de Rust con IC 95 % en cuatro regímenes y auditoría de tres familias" aria-label="Abrir la Figura 4 ampliada">
    <img class="post3-theme-image" src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig2-capa3-rust-y-tridente-es-light.svg' | relative_url }}" data-light-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig2-capa3-rust-y-tridente-es-light.svg' | relative_url }}" data-dark-src="{{ '/assets/images/multiagente-penta-agent-autopoiesis-parte-v/fig2-capa3-rust-y-tridente-es-dark.svg' | relative_url }}" width="886" height="456" loading="lazy" decoding="async" style="width: 100%; height: auto; display: block; border-radius: 12px;" alt="Gráfico de dos paneles: a la izquierda muestra el factor de aceleración mediana de Rust frente a Python con barras de IC 95 % en cuatro regímenes reales (3,12 veces en disco frío, 2,01 en carga media, 1,92 en reposo con disco caliente y 1,88 bajo saturación) comparados con las líneas verticales de meta de adopción (3,0 veces) y alerta de revisión (2,0 veces); a la derecha resume los 68 fallos graves P0/P1 hallados y cerrados en código durante auditoría secuencial por OpenAI Codex MCP (53), Anthropic Claude (9) y Google Agy Carbon (6).">
  </a>
  <figcaption><strong>Figura 4</strong> (clic para ampliar) — Izquierda: evolución temporal de Rust con IC 95 % en cuatro condiciones reales; en reposo con disco caliente (Prueba 3) dispara la alerta de revisión. Derecha: 68 fallos P0/P1 reproducidos y cerrados en código por tres familias de IA en auditoría secuencial (además de 9 P0 interceptados en diseño previo).</figcaption>
</figure>

### Auditoría de telemetría: por qué descarté un archivo DuckDB y adopté DuckDB en memoria

Auditar `memory/` para comprobar si el sistema preservaba bien sus comandos y errores destapó tres puntos ciegos: **asimetría del tridente** (Claude Code registraba **32.541 eventos y 605 fallos —1,86 %—** vía `PostToolUse`, frente a **cero** telemetría directa en Codex CLI y Gemini/Antigravity), **63.032 registros** de `gate-timings.jsonl` sin marca de tiempo UTC y **38.827 eventos rotados** en `.gz` invisibles para lectores simples.
{: .text-justify}

Mi primer impulso —crear un almacén materializado `.duckdb` que también re-escaneara sesiones crudas— **quedó refutado al medirlo**: re-escanear 7,64 GB en Python superó los 60 segundos, duplicaba registros canónicos y creaba un binario propenso a quedar obsoleto. En su lugar, **DuckDB en memoria sin archivo `.duckdb` persistente** (`scripts/query_telemetry.py` + `specs/telemetry-views.sql`) carga las 8 fuentes canónicas JSONL/`.gz` —**183.157 filas en 3,3 a 3,8 segundos**—, separa 2.800 eventos sintéticos de pruebas y sella el entorno (`enable_external_access = false`, `lock_configuration = true`) antes de aceptar `SELECT` de solo lectura.
{: .text-justify}

En origen añadí `timestamp` UTC a `gate-timings.jsonl` (**350 filas nuevas fechadas**), blindé la rotación en dos fases con candado por archivo (`rotate_memory_logs.sh`) e implementé un registrador `PostToolUse` de **fallo cerrado** (`record_tool_telemetry.py`, **p95 en reposo < 100 ms**, archivo `memory/tool-telemetry.jsonl` con permisos `0600`, listas permitidas estrictas e IDs opacos). Al cierre, el gancho ya capturó los **primeros 40 eventos reales de Gemini/Antigravity**; el gancho de Codex quedó sincronizado a la espera de su aprobación única en `/hooks`, y el puente MCP aislado de Codex queda declarado como cobertura pendiente.
{: .text-justify}

### Observación de segundo orden: 68 fallos graves cerrados por tres familias de IA

Todo el circuito —lazos base, monitor IC 95 % y telemetría DuckDB— pasó por revisión adversarial secuencial de **OpenAI** (`Codex MCP`), **Anthropic** (`Claude Opus`/`Sonnet`) y **Google** (`Agy Carbon`). Antes de programar telemetría, la revisión paralela de diseño entre Codex y Claude interceptó **9 P0 bloqueantes** (vistas sobre `read_json` incompatibles con `enable_external_access = false`, secretos pegados a flags `-pCLAVE` y lectura de archivos con `read_text`). Ya en código (**Tabla 1** y Panel B de la **Figura 4**), cerramos **68 fallos P0/P1** con aprobación final unánime (`VERDICT: APPROVE`) de OpenAI y Anthropic sobre la arquitectura completa:
{: .text-justify}

| Familia auditora | Rondas en código | Fallos P0/P1 cerrados | Ejemplos concretos que evitaron falsos verdes |
|---|---:|---:|---|
| **OpenAI (`Codex MCP`)** | 17 | 53 | 14 base (corte antes de redactar, colisión de proyectos, symlinks) + 21 monitor IC 95 % (cluster bootstrap, fechas futuras, verificación de backend Rust) + 18 DuckDB/telemetría (paridad operativo/sintético, dedup sin mezclar columnas, listas permitidas MCP/repo, rotación en dos fases) |
| **Anthropic (`Claude Opus` / `Sonnet`)** | 6 | 9 | 5 base (import faltante en caché MCP, comillas escapadas, evasión de Carril C, ventana ciega TTL en Capa 1) + 4 DuckDB/telemetría (nulos en filas mixtas, carrera listado/candado, colapso de 2.414 eventos en el mismo segundo, archivo sano perdido junto a uno corrupto) |
| **Google (`Agy Carbon`, perfil Gemini)** | 1 | 6 | Recibo previo a reinicio cerrando alerta roja viva; caída con hallazgos en texto plano; cruce de memoria entre proyectos; bucle infinito con symlinks en Rust |

**Tabla 1.** Resultados de la auditoría adversarial secuencial (26–28 de diciembre de 2026), excluyendo los 9 P0 de diseño previos a telemetría. El total por fila refleja tanto la familia como el orden y número de rondas; Google auditó la base y Rust, y el cierre conjunto recibió `VERDICT: APPROVE` unánime de OpenAI (`Codex MCP`) y Anthropic (`Claude Code`).
{: .text-justify}

<details class="tech-note">
  <summary>Nota técnica: contratos de vigilancia longitudinal, DuckDB en memoria y pruebas automatizadas</summary>
  <p>Los cinco experimentos de <code>specs/migrations-watch.json</code> se evalúan con <code>scripts/autopoiesis_longitudinal.py</code> (conectado a <code>weekly_improvement.py</code> y <code>penta_dashboard_data.py</code>) sobre <code>memory/longitudinal-benchmarks.jsonl</code>. El motor analítico <code>scripts/query_telemetry.py</code> aplica <code>specs/telemetry-views.sql</code> sobre tablas proyectadas archivo por archivo dentro de <code>LOCK_SH</code>, en <code>TimeZone = 'UTC'</code>, con <code>temp_directory = ''</code>, <code>enable_external_access = false</code>, <code>lock_configuration = true</code> y validación vía <code>extract_statements</code> (solo un <code>SELECT</code>). La captura de hooks corre en <code>scripts/record_tool_telemetry.py</code> (100 % biblioteca estándar, p95 en reposo &lt; 100 ms, permisos <code>0600</code>, candado compartido con <code>rotate_memory_logs.sh</code>). Suite en verde: 10 pruebas en <code>test_telemetry_duckdb_and_hooks.py</code>, 10 en <code>test_autopoiesis_longitudinal.py</code>, 43 en <code>test_experience_mcp_server.py</code>, 106 en <code>test_penta_dashboard_data.py</code>, 39 en <code>test_weekly_improvement.py</code>, <code>verify_gemini_sidecar.sh</code> 25/25 y <code>check_dotfiles_drift.sh</code> sin deriva, con <code>VERDICT: APPROVE</code> unánime de Claude Code y Codex MCP sobre la arquitectura.</p>
</details>

---

## Cierre: qué demuestra hoy el sistema y qué sigue abierto a prueba

Frente al cierre de la [parte IV]({{ '/ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-iv/' | relative_url }}), la lección central es metodológica y práctica a la vez: **la autopoiesis operativa no es una máquina terminada, sino un organismo en deriva vigilada que nunca apaga sus sensores.** Hoy conviven en `migrations-watch.json` cinco experimentos vivos: caché Capa 1 `stat`-revalidada sana (11× más rápida, 0 fugas), rotación por cuotas activa, Lazo 1 S14 en madurez hasta el 4 de enero de 2027, Lazo 2 CSI v2 con 4/4 pruebas ATIF verdes y el escáner Rust marcado como **`rollback_candidate`** tras bajar a 1,92× (1,78–2,24) en reposo.
{: .text-justify}

### Qué puedes clonar y probar hoy en 10 segundos (repositorio público v3.2)

Actualicé el repositorio público saneado [`tatanlabra/penta-agent` (perfil v3.2)](https://github.com/tatanlabra/penta-agent) con los módulos ejecutables clave de esta entrega —separados de mi plano de control privado: vigilancia longitudinal (`scripts/autopoiesis_longitudinal.py`, `specs/migrations-watch.json`), DuckDB en memoria y hooks *fail-closed* (`scripts/query_telemetry.py`, `specs/telemetry-views.sql`, `scripts/record_tool_telemetry.py`, `scripts/rotate_memory_logs.sh`, `examples/hooks-telemetry-template.json`), Capa 3 literal desacoplada (`scripts/session_recall_layer3.py`, `scripts/redaction_primitives.py`, `tools/layer3-fastscan/`) y compilador de fichas compactas (`examples/memory_blocks_compiler.py`). Con Python 3.11+ y sin Qdrant ni claves puedes correr dos comandos en menos de diez segundos: `python3 examples/demo_parte_v.py` (redacción *fail-closed*, Capa 3 literal, fichas <= 2 KB y alerta `rollback_candidate` con biblioteca estándar, más SQL en memoria sin `.duckdb` si instalas la dependencia opcional `pip install -r requirements-optional.txt`; sin `duckdb` ese paso se omite de forma explícita) y `python3 examples/reproduce_part_v_stats.py` (recalcula al decimal, desde `examples/part_v_published_metrics.json`, los cuatro IC 95 % de la **Prueba 3** en reposo, el intervalo de **Wilson 15/15**, `p = 0,00195` y el veredicto `rollback_candidate`). Quedan excluidos mis sesiones privadas, el indexador local Qdrant/Ollama (`experience_memory.py`), rutas de máquina y nombres de proyectos privados.
{: .text-justify}

Tres fronteras explícitas mantienen honesto este cierre:
{: .text-justify}

1. **Qué está comprobado hoy:** un circuito reproducible que traduce principios sistémicos en compuertas de código, mide incertidumbre con IC 95 % (clúster y Wilson), consulta 183.157 registros en memoria sin bases duplicadas, cierra captura viva en origen y permite que las mediciones contradigan una migración costosa.
2. **Qué todavía NO está demostrado:** faltan meses de serie longitudinal acumulada, la ventana de 30 días de S14 cierra el 4 de enero de 2027, el gancho de Codex aún espera su aprobación inicial en `/hooks` (y el puente MCP aislado sigue pendiente), y el Lazo 2 requiere probarse sobre más habilidades reales.
3. **Qué evidencia obligaría a cambiar de rumbo:** si las próximas revisiones quincenales confirman que Rust no paga su mantenimiento frente a Python puro, se desactiva con `PENTA_LAYER3_RUST_BIN=off`; y si vigilar las reglas llegara a costar más tiempo y cuota de lo que ahorra, toca podar el andamiaje sin apego.

Al final, la frontera entre autopoiesis real y retórica es simple: **un sistema solo evoluciona de verdad cuando diseñas tus propias mediciones para que puedan llevarte la contraria.**
{: .text-justify}

[^nota-atif]: **Qué es ATIF (*Agent Trajectory Interchange Format*):** un formato estructurado que resume una secuencia real de pasos y errores de un agente sin guardar contenido privado. En `penta-agent` convierte un tropiezo recurrente en una prueba reproducible que primero debe fallar (rojo) y solo aprueba un parche si la vuelve verde sin trucos.
[^nota-simhash]: **Qué es SimHash:** una huella numérica corta de 64 bits que resume un texto de modo que pasajes muy parecidos producen huellas casi iguales. Permite agrupar repeticiones en milisegundos sin gastar cuota en un modelo de lenguaje.
[^nota-indice-invertido]: **Qué es un índice invertido:** funciona igual que el índice temático al final de un libro: en vez de leer los casi dos mil fragmentos indexados (provenientes de las 573 fuentes monitoreadas) uno por uno en cada consulta, apunta desde cada palabra directamente hacia los fragmentos donde aparece.
[^nota-ic-cluster]: **Por qué usar intervalos de confianza agrupados por consulta (cluster bootstrap):** cuando mides 52 consultas repetidas 3 veces (156 llamadas), las repeticiones de una misma pregunta no son independientes entre sí. Remuestrear por consulta completa —llevándose sus 3 repeticiones juntas— evita subestimar la variabilidad real y produce barras de error más honestas.

---

## Referencias

[^ashby1956]: Ashby, W. Ross. 1956. [*An Introduction to Cybernetics*](https://pespmc1.vub.ac.be/books/IntroCyb.pdf). Chapman & Hall (edición digital de Principia Cybernetica Web, Vrije Universiteit Brussel).
[^chen2023]: Chen, Lingjiao, Matei Zaharia y James Zou. 2023. ["FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance"](https://arxiv.org/pdf/2305.05176). Preimpresión en arXiv, mayo de 2023 (documento de trabajo, no artículo revisado por pares). [DOI](https://doi.org/10.48550/arXiv.2305.05176) · [Scholar](https://scholar.google.com/scholar_lookup?title=FrugalGPT%3A+How+to+Use+Large+Language+Models+While+Reducing+Cost+and+Improving+Performance&doi=10.48550%2FarXiv.2305.05176)
[^chhikara2025]: Chhikara, Prateek, Dev Khant, Saket Aryan, Taranjeet Singh y Deshraj Yadav. 2025. ["Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory"](https://arxiv.org/pdf/2504.19413). Preimpresión en arXiv, abril de 2025 (documento de trabajo, no artículo revisado por pares). [DOI](https://doi.org/10.48550/arXiv.2504.19413) · [Scholar](https://scholar.google.com/scholar_lookup?title=Mem0%3A+Building+Production-Ready+AI+Agents+with+Scalable+Long-Term+Memory&doi=10.48550%2FarXiv.2504.19413)
[^goodhart1984]: Goodhart, Charles A. E. 1984 [1975]. ["Problems of Monetary Management: The U.K. Experience"](https://doi.org/10.1007/978-1-349-17295-5_4). En *Monetary Theory and Practice: The U.K. Experience*, 91–121. Macmillan Press (orig. Reserve Bank of Australia, 1975). [DOI](https://doi.org/10.1007/978-1-349-17295-5_4) · [Scholar](https://scholar.google.com/scholar_lookup?title=Problems+of+Monetary+Management%3A+The+UK+Experience&doi=10.1007%2F978-1-349-17295-5_4)
[^huggingface2026]: Hugging Face. 2026. [*funes: Durable Memory for Your AI Coding Agents* (versión 1.15.0+dev)](https://github.com/huggingface/funes). Repositorio de código abierto en GitHub.
[^luhmann1998]: Luhmann, Niklas. 1998 [1997]. [*Die Gesellschaft der Gesellschaft*](https://search.worldcat.org/title/37906965). Suhrkamp Verlag (ed. orig. 1997; ed. bolsillo stw, 1998).
[^maturana1984]: Maturana, Humberto R. y Francisco J. Varela. 1984. [*El árbol del conocimiento: las bases biológicas del entendimiento humano*](https://search.worldcat.org/title/12314331). Santiago de Chile: Editorial Universitaria.
[^miller2024]: Miller, Evan. 2024. ["Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations"](https://arxiv.org/pdf/2411.00640). Preimpresión en arXiv, noviembre de 2024 (documento de trabajo, no artículo revisado por pares). [DOI](https://doi.org/10.48550/arXiv.2411.00640) · [Scholar](https://scholar.google.com/scholar_lookup?title=Adding+Error+Bars+to+Evals%3A+A+Statistical+Approach+to+Language+Model+Evaluations&doi=10.48550%2FarXiv.2411.00640)
[^packer2023]: Packer, Charles, Sarah Wooders, Kevin Lin, et al. 2023. ["MemGPT: Towards LLMs as Operating Systems"](https://arxiv.org/pdf/2310.08560). Preimpresión en arXiv, octubre de 2023 (documento de trabajo, no artículo revisado por pares; base conceptual de Letta). [DOI](https://doi.org/10.48550/arXiv.2310.08560) · [Scholar](https://scholar.google.com/scholar_lookup?title=MemGPT%3A+Towards+LLMs+as+Operating+Systems&doi=10.48550%2FarXiv.2310.08560)
[^rasmussen2025]: Rasmussen, Preston, Pavlo Paliychuk, Travis Beauvais, Jack Ryan y Daniel Chalef. 2025. ["Zep: A Temporal Knowledge Graph Architecture for Agent Memory"](https://arxiv.org/pdf/2501.13956). Preimpresión en arXiv, enero de 2025 (documento de trabajo, no artículo revisado por pares; motor Graphiti). [DOI](https://doi.org/10.48550/arXiv.2501.13956) · [Scholar](https://scholar.google.com/scholar_lookup?title=Zep%3A+A+Temporal+Knowledge+Graph+Architecture+for+Agent+Memory&doi=10.48550%2FarXiv.2501.13956)
[^xu2026]: Xu, Ruiyao, Yanfei Chen, Zhongying CuiZhu, et al. 2026. ["Harness²: Recursive Agent Harnessing for an Open World"](https://arxiv.org/pdf/2610.14224). Preimpresión en arXiv, octubre de 2026 (documento de trabajo, no artículo revisado por pares). [DOI](https://doi.org/10.48550/arXiv.2610.14224) · [Scholar](https://scholar.google.com/scholar_lookup?title=Harness%5E2%3A+Recursive+Agent+Harnessing+for+an+Open+World&doi=10.48550%2FarXiv.2610.14224)
[^zonnchen2025]: Zönnchen, Benedikt, Mariya Dzhimova y Gudrun Socher. 2025. ["From Intelligence to Autopoiesis: Rethinking Artificial Intelligence through Systems Theory"](https://www.frontiersin.org/journals/communication/articles/10.3389/fcomm.2025.1585321/pdf). *Frontiers in Communication* 10:1585321. [DOI](https://doi.org/10.3389/fcomm.2025.1585321) · [Scholar](https://scholar.google.com/scholar_lookup?title=From+intelligence+to+autopoiesis%3A+rethinking+artificial+intelligence+through+systems+theory&doi=10.3389%2Ffcomm.2025.1585321)

<style>
.post3-evidence .page__content > p,
.post3-evidence .page__content > ul > li,
.post3-evidence .page__content > ol > li,
.post3-evidence .page__content blockquote p {
  text-align: justify;
  hyphens: auto;
}
</style>
