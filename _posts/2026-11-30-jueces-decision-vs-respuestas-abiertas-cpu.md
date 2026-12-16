---
layout: single
classes:
  - post-editorial-hero-v2
title: "Alternativas locales a un LLM clásico en 3 cucharadas: cuándo sirven, cuándo fallan y cómo elegir"
subtitle: "Probé opciones livianas en un portátil común sin GPU —reglas de código, clasificadores de milisegundos y mini-LLM locales— para saber cuándo conviene reemplazar un LLM clásico y cuándo sale más caro."
date: 2026-11-30 23:30:00 -0300
last_modified_at: 2026-11-30 23:30:00 -0300
categories:
  - ia-herramientas
  - datos-codigo
tags:
  - evaluacion-ia
  - inferencia-local
  - cpu
  - toma-de-decisiones
  - benchmarks
  - ollama
description: "Guía práctica y pruebas en CPU sin GPU: cuándo basta código exacto, cuándo conviene un clasificador de frases de 52 ms, cuándo un mini-LLM local en modo razón+veredicto y cuándo quedarse con un LLM clásico o una persona."
excerpt: "¿Sirve reemplazar un LLM clásico por una alternativa liviana en tu portátil sin GPU? La conclusión con spoiler al inicio, tres hallazgos con casos reales, un diagrama de decisión rápido y cuatro trampas que evitar."
author: clabra
author_profile: true
published: true
lang: es
locale: "es_CL"
ref: jueces-decision-vs-respuestas-abiertas-cpu
permalink: /ia-herramientas/datos-codigo/jueces-decision-vs-respuestas-abiertas-cpu/
toc: true
toc_sticky: true
math: false
comments: true
entorno: "EndeavourOS x86_64 · Intel Core i7-8550U (4C/8T) · 23,19 GiB RAM · sin GPU dedicada · Ollama 0.40.18 · ONNX Runtime 1.31.1"
repo: https://github.com/tatanlabra/penta-agent
en_abstract: >
  Can lightweight local alternatives running on an ordinary CPU-only laptop replace a classic
  cloud LLM for document review and decision screening—and under what exact conditions?
  Self-contained evaluation spanning a D2 decision flowchart and three empirical tests:
  uncompressed ONNX NLI classifiers (FP32 vs INT8, declarative QA2D vs questions) across
  200 compound Spanish rules and 150 external XNLI-es pairs; compact local SLMs (phi4-mini
  and gemma4:e2b) comparing mute JSON, reason-before-verdict hybrid JSON, reversed key order,
  and open prose on 80 unseen cases and 16 diagnostic tasks; and 60 one-to-two-page documents
  (40 verbatim real excerpts + 20 realistic synthetic policies), 30 minimal counterfactual
  pairs, native Ollama logprob calibration, and Decision Curve Analysis against cloud (20 s)
  and human (5 min) fallbacks. Fixing quantization and declarative format lifts mDeBERTa-v3
  +37 pp on rules (67.0%, 52 ms) and wins external XNLI-es (88.7%). On gemma4:e2b, reason-first
  hybrid JSON beats mute JSON (88.8% holdout, 0 FP, 87.5% diagnostic recall; reversing order
  drops -16.3 pp). On long docs, local gates save 40-76% of human review time, but beat a
  cloud LLM in speed only on short or trimmed passages (<150 words).
distribution:
  social: true
  republish: []
visual_id: jueces-decision-vs-respuestas-abiertas-cpu
visual_ref: jueces-decision-vs-respuestas-abiertas-cpu
ai_disclosure:
  level: some_ai
  components:
    text: assisted
    hero: generated
header:
  overlay_image: /assets/images/heroes-v2/jueces-decision-vs-respuestas-abiertas-cpu/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/jueces-decision-vs-respuestas-abiertas-cpu/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser: /assets/images/heroes-v2/jueces-decision-vs-respuestas-abiertas-cpu/teaser-1280x720.webp
  teaser_mobile: /assets/images/heroes-v2/jueces-decision-vs-respuestas-abiertas-cpu/teaser-mobile-640x360.webp
  og_image: /assets/images/heroes-v2/jueces-decision-vs-respuestas-abiertas-cpu/og-1200x630.webp
  og_image_alt: "Ilustración editorial nocturna de un escritorio de madera con un portátil delgado, una lámpara cálida y tres bandejas luminosas que clasifican tarjetas y expedientes localmente, mientras solo tres documentos violeta ascienden hacia las nubes tras la ventana."
---

<style>
  :root {
    --j2-surface: #fffaf0;
    --j2-surface-sub: #f4efe4;
    --j2-ink: #26354c;
    --j2-muted: #526176;
    --j2-border: rgba(38, 53, 76, 0.16);
    --j2-teal: #176b7b;
    --j2-green: #24714f;
    --j2-rose: #a83b55;
    --j2-violet: #6755c4;
    --j2-amber: #8a5a00;
  }
  html[data-theme="dark"],
  html[data-theme="academic-night"],
  body.dark-theme {
    --j2-surface: #20242c;
    --j2-surface-sub: #161920;
    --j2-ink: #f2f5f8;
    --j2-muted: #b5beca;
    --j2-border: rgba(242, 245, 248, 0.14);
    --j2-teal: #64d8e9;
    --j2-green: #72d6a4;
    --j2-rose: #f08ca3;
    --j2-violet: #a79cff;
    --j2-amber: #f1c75b;
  }
  .page__content > p,
  .page__content > ul > li,
  .page__content > ol > li,
  .page__content blockquote p {
    text-align: justify;
    hyphens: auto;
  }
  .page__content .jev2-spoiler {
    margin: 1.25rem 0 1.45rem;
    padding: 1rem 1.15rem;
    border-radius: 10px;
    background: var(--j2-surface);
    border: 1px solid var(--j2-border);
    border-left: 4px solid var(--j2-teal);
    text-align: left;
  }
  .page__content .jev2-spoiler p {
    margin: 0 0 0.65rem;
    text-align: left;
  }
  .page__content .jev2-spoiler ol {
    margin: 0.45rem 0 0;
    padding-left: 1.25rem;
  }
  .page__content .jev2-spoiler li {
    margin-bottom: 0.35rem;
    text-align: left;
  }
  .page__content .jev2-spoiler li:last-child {
    margin-bottom: 0;
  }
  .page__content .jev2-spoiler-title {
    margin: 0 0 0.5rem;
    font-size: 0.92rem;
    font-weight: 700;
    letter-spacing: 0.02em;
    text-transform: uppercase;
    color: var(--j2-teal);
  }
  .page__content .jev2-table-wrap {
    margin: 1.15rem 0 1.35rem;
  }
  .page__content .jev2-table-wrap .tabla-desliza > table,
  .page__content .jev2-table-wrap table {
    width: 100%;
    min-width: 0;
    max-width: 100%;
    table-layout: auto;
    border-collapse: collapse;
    font-size: 0.87rem;
    line-height: 1.45;
    margin: 0;
    background: var(--j2-surface);
    border: 1px solid var(--j2-border);
    border-radius: 8px;
  }
  @media (max-width: 47.99em) {
    .page__content .jev2-table-wrap .tabla-desliza > table {
      min-width: 32rem;
    }
  }
  .page__content .jev2-table-wrap th,
  .page__content .jev2-table-wrap td {
    padding: 0.55rem 0.68rem;
    border-bottom: 1px solid var(--j2-border);
    text-align: left;
    vertical-align: top;
    overflow-wrap: break-word;
  }
  .page__content .jev2-table-wrap th {
    background: var(--j2-surface-sub);
    color: var(--j2-ink);
    font-weight: 700;
  }
  .page__content .jev2-table-wrap tr:last-child td {
    border-bottom: none;
  }
  .page__content figure.jev2-figure {
    width: 100%;
    box-sizing: border-box;
    margin: 1.4rem 0;
    padding: 0.75rem;
    border-radius: 10px;
    background: var(--j2-surface);
    border: 1px solid var(--j2-border);
    transition: border-color 140ms ease;
  }
  .page__content .jev2-figure:hover {
    border-color: var(--j2-teal);
  }
  .page__content figure.jev2-figure a.image-popup,
  .page__content figure.jev2-figure picture {
    display: block;
    width: 100%;
  }
  .page__content .jev2-figure a.image-popup {
    cursor: zoom-in;
    text-decoration: none;
  }
  .page__content figure.jev2-figure img {
    width: 100%;
    height: auto;
    display: block;
    border-radius: 6px;
  }
  .page__content .jev2-figure figcaption {
    margin-top: 0.65rem;
    font-size: 0.88rem;
    line-height: 1.45;
    color: var(--j2-muted);
    text-align: left;
  }
  .page__content .jev2-case-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1rem;
    margin: 1.25rem 0;
  }
  @media (max-width: 720px) {
    .page__content .jev2-case-grid { grid-template-columns: 1fr; }
  }
  .page__content .jev2-case-card {
    padding: 0.95rem 1.05rem;
    border-radius: 10px;
    background: var(--j2-surface);
    border: 1px solid var(--j2-border);
    border-top: 4px solid var(--j2-violet);
    font-size: 0.91rem;
    line-height: 1.48;
    text-align: left;
  }
  .page__content .jev2-case-card--closed { border-top-color: var(--j2-green); }
  .page__content .jev2-case-card h4 {
    margin: 0 0 0.4rem !important;
    font-size: 0.98rem !important;
    color: var(--j2-ink);
  }
  .page__content .jev2-badge {
    display: inline-block;
    padding: 0.1rem 0.48rem;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 700;
    background: var(--j2-surface-sub);
    border: 1px solid var(--j2-border);
    color: var(--j2-teal);
    margin-bottom: 0.4rem;
  }
  .page__content details.tech-note {
    margin: 1rem 0 1.3rem;
    padding: 0.72rem 0.95rem;
    border-radius: 8px;
    background: var(--j2-surface-sub);
    border: 1px solid var(--j2-border);
    font-size: 0.89rem;
    text-align: left;
  }
  .page__content details.tech-note > summary {
    cursor: pointer;
    font-weight: 700;
    color: var(--j2-teal);
  }
</style>

{% include post-takeaway.html
  gloss_hint=true
  lead="Un portátil común sin GPU sí puede reemplazar a un LLM en la nube en tareas de revisión, siempre que elijas la capa más liviana para cada caso: código exacto, clasificador de milisegundos o mini-LLM local, reservando la nube o una persona para el juicio abierto."
  c1="**Frases directas:** mDeBERTa-v3 sin comprimir (FP32) y con afirmaciones (QA2D) alcanza 88,7 % en 150 frases externas XNLI-es en 52,6 ms —unas 40 veces más rápido que un mini-LLM local—, pero cae a 67,0 % en 200 reglas compuestas."
  c2="**Reglas compuestas:** pedir primero una frase con la razón y luego el veredicto en JSON sube a gemma4 hasta 88,8 % en 80 casos inéditos (0 falsas aprobaciones) y rescata 87,5 % del detalle diagnóstico; invertir ese orden le resta 16,3 puntos."
  c3="**Documentos de 1 a 2 páginas:** un filtro local ahorra entre 40,3 % y 76,1 % de tiempo frente a una persona, pero solo gana en velocidad a la nube en pasajes menores a 150 palabras y solo phi4-mini calibra bien su seguridad interna (≥ 90 %)."
%}

Cuando quieres revisar contratos, postulaciones, reclamos o borradores con inteligencia artificial, lo más cómodo es enviar todo a un LLM clásico (un modelo grande de lenguaje en la nube, como ChatGPT o Claude). Pero mandar cada documento hacia afuera trae costos por consulta, tiempos de espera y límites de privacidad. La pregunta práctica es si conviene reemplazarlo por una alternativa más liviana que corra en un portátil corriente, usando solo su CPU (el procesador común de cualquier computador) y sin GPU (sin tarjeta gráfica dedicada para cálculos pesados de IA).
{: .text-justify}

La Figura 1 ordena esa elección en tres filtros sucesivos (si te interesa el antecedente de por qué falló un comité local anterior, lo conté en [este artículo](/ia-herramientas/datos-codigo/jueces-locales-cpu-laya-vega-arc/)). Léela de arriba hacia abajo y sal por la derecha en la primera fila que cumpla tu caso: si una regla exacta basta —verificar una fecha, un monto o un identificador—, ninguna inteligencia artificial supera a una condición simple en código. Las tres cucharadas ponen a prueba las otras tres salidas.
{: .text-justify}

<figure class="jev2-figure">
  <a class="image-popup post3-theme-link"
     href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-es-light-desktop.svg"
     data-light-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-es-light-desktop.svg"
     data-dark-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-es-dark-desktop.svg"
     aria-label="Ampliar Figura 1: árbol de decisión">
    <picture>
      <source class="post3-theme-source"
              media="(max-width: 47.99em)"
              srcset="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-es-light-mobile.svg"
              data-light-srcset="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-es-light-mobile.svg"
              data-dark-srcset="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-es-dark-mobile.svg">
      <img class="post3-theme-image"
           src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-es-light-desktop.svg"
           data-light-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-es-light-desktop.svg"
           data-dark-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig1-arbol-alternativas-es-dark-desktop.svg"
           width="1158" height="1023"
           alt="Diagrama de flujo de decisión con tres filtros sucesivos para elegir entre código determinista (0 ms), clasificador de frases sin comprimir (52 ms), mini-LLM local en CPU (2 a 13 s) o un LLM clásico y revisión humana."
           loading="eager" decoding="async">
    </picture>
  </a>
  <figcaption><strong>Figura 1</strong> (clic para ampliar) — Árbol de decisión rápido. Si basta una regla exacta (fecha, monto, identificador o archivo), ninguna IA supera un <code>if</code> en cero milisegundos; las tres cucharadas prueban las otras tres salidas.</figcaption>
</figure>

---

## Cucharada 1: Para frases directas, un clasificador diminuto le gana al chat

Imagina que necesitas ordenar miles de titulares, reseñas o afirmaciones cortas —de menos de 512 tokens (trozos de palabra; 512 equivalen a cerca de una página corta)— para saber si una frase respalda o contradice a otra. Para ese trabajo no hace falta un modelo conversacional. Existe una familia más pequeña llamada {% include gloss-term.html term="NLI" def="Inferencia de lenguaje natural (Natural Language Inference): clasificadores compactos que comparan dos frases en una sola pasada y asignan puntajes a respaldo, contradicción o neutralidad sin generar texto." example="Compara una regla y un hecho en ~52 ms en CPU sin necesidad de abrir un chat." %}, por inferencia de lenguaje natural (un programa liviano que no chatea: solo compara dos frases y decide si la segunda confirma, contradice o no se desprende de la primera)[^nota-nli].
{: .text-justify}

Probé dos de estos clasificadores —mDeBERTa-v3 (Laurer et al. 2024) y nli-deberta-v3-small (He, Gao y Chen 2023)— frente a dos mini-LLM locales de chat (phi4-mini y gemma4) en dos bancos distintos: doscientas reglas en español escritas por mí y ciento cincuenta pares externos de XNLI-es (una colección pública de frases en español creada por otros investigadores, sin textos míos; Bowman y Dahl 2021). En las frases externas, el clasificador liviano ganó por entre veinte y treinta y tres puntos porcentuales y corrió unas cuarenta veces más rápido.
{: .text-justify}

Si funciona tan bien, **¿por qué suele descartarse por error?** Porque dos descuidos silenciosos arruinan su desempeño sin arrojar ningún mensaje de falla:
{: .text-justify}

1. **Hacerle preguntas en vez de afirmaciones.** Estos clasificadores fueron entrenados para comparar dos declaraciones, no una pregunta con un texto. Si les preguntas "¿Es el cielo azul?", suelen refugiarse en "Indefinido". Reescribir la pregunta como afirmación —una técnica conocida como {% include gloss-term.html term="QA2D" def="Transformación de preguntas en afirmaciones declarativas (Question-Answering to Declarative) para alinear la entrada con el formato en que fueron entrenados los clasificadores NLI." example="Cambiar “¿El contrato incluye cifrado?” por “El contrato incluye cifrado” redujo las falsas aprobaciones de 50 a 24." %} (transformar preguntas en frases declarativas; Demszky, Guu y Liang 2018)— redujo a menos de la mitad las falsas aprobaciones (cuando el sistema aprueba un caso que en realidad fallaba).
2. **Comprimir el archivo del modelo sin comprobarlo.** Para ahorrar memoria suele usarse una versión comprimida a 8 bits, llamada {% include gloss-term.html term="INT8" def="Formato cuantizado que redondea los pesos decimales de 32 bits (FP32) a enteros de 8 bits para usar cerca de una cuarta parte de la memoria, a riesgo de degradar modelos sensibles." example="En mDeBERTa-v3, pasar de FP32 a INT8 hizo caer el acierto de 67,0 % a 30,0 % en las 200 reglas." %} (que redondea los números internos del modelo para ocupar menos espacio), en lugar de la versión original sin comprimir de 32 bits, llamada FP32[^nota-cuantizacion]. En mDeBERTa-v3, esa compresión rompió su criterio básico: ante "El cielo es azul" y "El cielo es rojo", apenas detectó contradicción en menos de una quinta parte de su puntaje, mientras sin comprimir acertó casi al cien por ciento. Comprimido y con preguntas, solo acertó los casos cuya respuesta correcta era "Indefinido".
{: .text-justify}

La tabla resume los resultados exactos en ambos bancos y la Figura 2 permite ver el contraste de un vistazo. A la izquierda (las doscientas reglas con negaciones y frases trampa), corregir formato y compresión hace saltar al clasificador treinta y siete puntos, pero los modelos de chat siguen arriba. A la derecha (las ciento cincuenta frases externas), el tablero se invierte por completo: el clasificador de cincuenta y dos milisegundos lidera con holgura.
{: .text-justify}

<div class="jev2-table-wrap">
  <table>
    <thead>
      <tr>
        <th>Modelo y configuración</th>
        <th>200 reglas compuestas</th>
        <th>150 frases externas (XNLI-es)</th>
        <th>Velocidad típica</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>mDeBERTa-v3 comprimido (INT8) con preguntas</td>
        <td>30,0 % (60/200)</td>
        <td>—</td>
        <td>~52 ms</td>
      </tr>
      <tr>
        <td>mDeBERTa-v3 sin comprimir (FP32) con afirmaciones</td>
        <td>67,0 % (134/200; 24 falsas aprobaciones vs. 50 con preguntas)</td>
        <td>88,7 % (133/150; 6 falsas aprobaciones)</td>
        <td>52,6 ms</td>
      </tr>
      <tr>
        <td>phi4-mini local (casilla cerrada)</td>
        <td>93,0 %</td>
        <td>68,7 %</td>
        <td>2,2 s</td>
      </tr>
      <tr>
        <td>gemma4 local (cerrado a razón+veredicto)</td>
        <td>84,5 % a 89,5 %</td>
        <td>56,0 % a 60,0 %</td>
        <td>1,7 s a 4,8 s</td>
      </tr>
    </tbody>
  </table>
</div>

<figure class="jev2-figure">
  <a class="image-popup post3-theme-link"
     href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig2-clasificador-vs-minillm-es-light.svg"
     data-light-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig2-clasificador-vs-minillm-es-light.svg"
     data-dark-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig2-clasificador-vs-minillm-es-dark.svg"
     aria-label="Ampliar Figura 2: clasificador rápido frente a mini-LLM">
    <img class="post3-theme-image"
         src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig2-clasificador-vs-minillm-es-light.svg"
         data-light-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig2-clasificador-vs-minillm-es-light.svg"
         data-dark-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig2-clasificador-vs-minillm-es-dark.svg"
         width="1260" height="580"
         alt="Comparación de velocidad y acierto en CPU entre clasificadores rápidos de frases y mini-LLMs locales en 200 reglas compuestas (izquierda) y 150 frases externas de XNLI-es (derecha)."
         loading="eager" decoding="async">
  </a>
  <figcaption><strong>Figura 2</strong> (clic para ampliar) — Izquierda (200 reglas): la flecha muestra el salto de 37 puntos al quitar la compresión y usar afirmaciones, pero lideran los mini-LLM. Derecha (150 frases XNLI-es): el clasificador de 52 milisegundos gana con 88,7 %.</figcaption>
</figure>

<details class="tech-note">
  <summary>Nota técnica: diseño 2 × 2 de NLI en ONNX Runtime, comparación con nube (n=60) y hashes</summary>
  <p>Los cuatro variantes (<code>mdeberta-v3</code> y <code>nli-deberta-v3-small</code> en <code>FP32</code> e <code>INT8</code>) corrieron en CPU pura con <code>onnxruntime 1.31.1</code> (<code>4</code> hilos) y <code>tokenizers 0.23.3</code>, calibrando <code>tau</code> únicamente sobre los <code>100</code> casos de calibración (<code>tau=0,90</code> en los cuatro casos) antes de evaluar <code>n=200</code>, <code>holdout-80</code> (donde <code>mDeBERTa FP32</code> cayó a <code>43/80</code>, <code>53,75 %</code>) y <code>XNLI-es</code> (<code>150</code> casos <code>50/50/50</code> muestreados con semilla fija de <code>facebook/xnli</code>). En <code>QA2D n=200</code>, <code>mDeBERTa FP32</code> menos <code>INT8</code> fue <code>+31,0 pp</code> (IC 95 % <code>[+15,5, +45,0 pp]</code>) y <code>phi4-mini</code> cerrado menos <code>mDeBERTa FP32</code> fue <code>+26,0 pp</code> (IC 95 % <code>[+16,0, +36,0 pp]</code>); <code>nli-deberta-v3-small</code> pasó de <code>39,0 %</code> a <code>55,0 %</code> en <code>FP32</code> (<code>52,0 %</code> en <code>INT8</code>) y marcó <code>76,0 %–78,7 %</code> en <code>XNLI-es</code>. En un corte público separado de <code>60</code> casos frente a nube (<code>F5</code>/<code>F6</code>), <code>phi4-mini</code> empató en <code>54/60</code> (<code>90,0 %</code>, <code>1</code> FP frente a <code>0</code>) con <code>OpenAI Codex</code> (IC 95 % <code>[-11,7, +11,7 pp]</code>) y superó a <code>Claude Haiku</code> (<code>80,0 %</code>). Hashes SHA-256 sellados en <code>P1-nli-qa2d-fp32.json</code>.</p>
</details>

En resumen: para clasificar frases directas, el clasificador liviano es imbatible. Pero apenas la tarea exige verificar varias condiciones a la vez, hay que dar el salto a un mini-LLM local —y ahí el problema ya no es qué modelo eliges, sino cómo le pides que responda.
{: .text-justify}

---

## Cucharada 2: En reglas con varias condiciones, explicar primero mejora el veredicto

Cuando una decisión combina varios requisitos, conviene usar un mini-LLM local (un modelo de chat compacto, como phi4-mini o gemma4, que cabe en la memoria de un portátil corriente). El primer impulso suele irse a uno de dos extremos, y ambos fallan en la práctica.
{: .text-justify}

Si le pides solo una **casilla muda** —un sí o un no seco en formato {% include gloss-term.html term="JSON" def="Formato de texto estructurado en pares clave-valor que permite a otros programas leer una respuesta sin ambigüedad ni reglas frágiles de extracción." example="Una salida como {reason: 'Falta la segunda carta', verdict: 'no'} sirve a la vez para un script y para una persona." %} (un texto ordenado con etiquetas fijas para que otro programa lo lea sin ambigüedad)[^nota-json]—, el sistema corre rápido, pero deja ciega a la persona que luego debe revisar el rechazo. En el extremo opuesto, si lo dejas responder en **prosa libre**, la CPU demora entre cuatro y seis veces más que en casilla muda y el resultado se vuelve frágil para un script (un programa automático que actúa según la respuesta): incluso con un prompt (la instrucción escrita que recibe el modelo) diseñado para cerrar en una sola línea, rompió ese formato en casi nueve de cada diez casos.
{: .text-justify}

La salida práctica es un **molde híbrido** (`{"reason", "verdict"}`; Tam et al. 2024): pedirle primero una frase breve que explique qué encontró y recién después el veredicto estructurado. Estos dos casos cotidianos muestran la diferencia:
{: .text-justify}

<div class="jev2-case-grid">
  <div class="jev2-case-card jev2-case-card--closed">
    <span class="jev2-badge">Caso real · Postulación</span>
    <h4>La beca de Ana</h4>
    <p><strong>Regla:</strong> promedio igual o mayor a 5,5, residencia y dos cartas. Ana entrega solo una carta.</p>
    <p><strong>Casilla muda:</strong> responde solo "no" y frena el trámite sin avisar qué faltó.</p>
    <p><strong>Razón + veredicto:</strong> entrega el "no" legible para el sistema y anota "falta la segunda carta" en una frase.</p>
  </div>
  <div class="jev2-case-card">
    <span class="jev2-badge">Caso real · Infraestructura</span>
    <h4>La política de respaldos</h4>
    <p><strong>Regla:</strong> respaldo diario, cifrado estándar (AES-256) y copia externa. El sistema B no cifra.</p>
    <p><strong>Casilla muda:</strong> responde "no" y dispara una alerta ciega que obliga a abrir registros.</p>
    <p><strong>Razón + veredicto:</strong> activa la alerta automática y adjunta "falta AES-256" directo en el ticket.</p>
  </div>
</div>

Al probar este formato en ochenta casos inéditos y dieciséis diagnósticos con cuarenta detalles clave que el modelo debía rescatar, apareció una trampa poco evidente: **el orden de esas dos líneas importa mucho**. En gemma4, escribir primero la razón y después el veredicto subió el acierto casi ocho puntos y mantuvo cero falsas aprobaciones. En cambio, invertir las dos llaves para pedir primero el veredicto y luego la razón derrumbó su acierto dieciséis puntos porcentuales.
{: .text-justify}

La explicación más plausible es mecánica: al redactar primero la razón, el modelo ordena la evidencia antes de comprometerse; al votar primero, el texto posterior funciona como una excusa para justificar lo que ya eligió. En phi4-mini ambos órdenes rindieron parecido en casos inéditos, aunque en las doscientas reglas cortas pedirle razón lo volvió más cauteloso que la casilla muda. En cuanto a los detalles útiles de diagnóstico, el formato híbrido rescató casi tanto como la prosa libre, sin perder nunca el formato válido para scripts.
{: .text-justify}

<div class="jev2-table-wrap">
  <table>
    <thead>
      <tr>
        <th>Formato de salida</th>
        <th>80 casos inéditos</th>
        <th>16 diagnósticos (40 detalles)</th>
        <th>JSON válido</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Casilla muda (gemma4 / phi4-mini)</td>
        <td>81,3 % ambos (65/80; 0 / 3 falsas aprobaciones; 1,7 s y 2,4 s)</td>
        <td>17,5 % (7/40)</td>
        <td>100 %</td>
      </tr>
      <tr>
        <td>Razón + veredicto (gemma4)</td>
        <td>88,8 % (71/80; 0 falsas aprobaciones)</td>
        <td>87,5 % (35/40; 11/16 completos)</td>
        <td>100 %</td>
      </tr>
      <tr>
        <td>Veredicto + razón, invertido (gemma4)</td>
        <td>72,5 % (-16,3 puntos frente al orden correcto; 0 falsas aprobaciones)</td>
        <td>—</td>
        <td>100 %</td>
      </tr>
      <tr>
        <td>Razón + veredicto / invertido (phi4-mini)</td>
        <td>85,0 % / 86,3 % (en 200 reglas: 80,5 % vs. 93,0 % mudo)</td>
        <td>82,5 % (33/40)</td>
        <td>100 %</td>
      </tr>
      <tr>
        <td>Prosa libre (referencia)</td>
        <td>3,6 a 6,0 veces más lenta en las 200 reglas (5,5 s y 14,9 s)</td>
        <td>90,0 % (36/40)</td>
        <td>Rompió cierre en 71/80</td>
      </tr>
    </tbody>
  </table>
</div>

La Figura 3 muestra ambos resultados lado a lado: a la izquierda, la flecha roja marca la caída de gemma4 al invertir el orden; a la derecha, se ve cómo el formato razón más veredicto empata prácticamente con la prosa libre en utilidad diagnóstica sin sacrificar automatización.
{: .text-justify}

<figure class="jev2-figure">
  <a class="image-popup post3-theme-link"
     href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig3-formato-razon-veredicto-es-light.svg"
     data-light-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig3-formato-razon-veredicto-es-light.svg"
     data-dark-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig3-formato-razon-veredicto-es-dark.svg"
     aria-label="Ampliar Figura 3: formatos de salida y orden de llaves">
    <img class="post3-theme-image"
         src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig3-formato-razon-veredicto-es-light.svg"
         data-light-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig3-formato-razon-veredicto-es-light.svg"
         data-dark-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig3-formato-razon-veredicto-es-dark.svg"
         width="1260" height="570"
         alt="Comparación de formatos de salida (casilla muda, razón antes del veredicto, orden inverso y prosa abierta) en 80 casos inéditos y retención de detalles útiles en 16 diagnósticos."
         loading="eager" decoding="async">
  </a>
  <figcaption><strong>Figura 3</strong> (clic para ampliar) — Izquierda (80 casos inéditos): invertir razón y veredicto en gemma4 cuesta 16,3 puntos. Derecha (16 diagnósticos): razón más veredicto rescata 87,5 % del detalle útil frente a 17,5 % en casilla muda, manteniendo 100 % de formato válido.</figcaption>
</figure>

<details class="tech-note">
  <summary>Nota técnica: intervalos bootstrap de formatos híbridos, orden de llaves y segundo prompt abierto</summary>
  <p>Recibos <code>E1b</code>, <code>E2</code>, <code>E3</code> y <code>P2</code> (<code>Ollama 0.40.18</code>, <code>temperature=0</code>, <code>seed=42</code>, <code>num_predict=96</code> en formato estructurado y <code>192</code> en prosa abierta, bootstrap pareado por familia con <code>2.000</code> réplicas). En <code>n=200</code>, <code>gemma4:e2b</code> híbrido marcó <code>179/200</code> (<code>89,5 %</code>, <code>0</code> FP, <code>4,79 s</code>; <code>+5,0 pp</code> sobre cerrado, IC 95 % <code>[+0,5, +10,0 pp]</code>); en <code>holdout-80</code>, <code>{"reason", "verdict"}</code> menos <code>{"verdict", "reason"}</code> en <code>gemma4:e2b</code> fue <code>+16,25 pp</code> (IC 95 % <code>[+1,25, +31,25 pp]</code>), mientras en <code>phi4-mini</code> fue <code>-1,25 pp</code> (IC <code>[-17,5, +15,0 pp]</code>). En <code>n=200</code>, <code>phi4-mini</code> híbrido menos cerrado fue <code>-12,5 pp</code> (IC <code>[-19,5, -6,5 pp]</code>) y cerrado menos abierto <code>E2</code> fue <code>+33,0 pp</code> (IC <code>[+22,5, +44,0 pp]</code>); el segundo prompt abierto breve en <code>holdout-80</code> dio <code>85,0 %</code> en <code>3,68 s</code> pero rompió el cierre en <code>71/80</code>. En <code>E3</code>, <code>phi4-mini</code> híbrido conservó <code>33/40</code> (<code>82,5 %</code>). Todos los lotes híbridos registraron <code>100 %</code> JSON válido y <code>0</code> truncaciones.</p>
</details>

Hasta aquí todo suena prometedor, pero eran textos breves. En el trabajo real los documentos ocupan páginas enteras, a veces faltan datos y los errores tienen costos distintos. Eso es lo que pone a prueba la última cucharada.
{: .text-justify}

---

## Cucharada 3: En documentos largos, conviene según a quién quieras reemplazar

Para salir de ejemplos cortos, probé ambos mini-LLM en sesenta documentos de una a dos páginas (entre 669 y 820 palabras cada uno), repartidos en tres terrenos reales: veinte reglas de software, veinte extractos con tablas de artículos científicos —mitad para cruzar si el texto coincide con la tabla y mitad para revisar afirmaciones causales (cuando un texto asegura que una medida provocó un resultado y hay que juzgar si el estudio permite afirmarlo)— y veinte contratos o políticas. Sumé además treinta {% include gloss-term.html term="parejas de cambio mínimo" def="Prueba contrafactual con dos textos casi idénticos donde alterar un único dato clave obliga a invertir el veredicto entre “Sí” y “No”." example="Cambiar solo el promedio de 5,8 a 5,2 verifica si el modelo sigue la regla real y no palabras sueltas." %} (dos versiones casi iguales de un texto donde alterar un solo dato obliga a invertir la respuesta entre "Sí" y "No", siguiendo la metodología CheckList; Ribeiro et al. 2020)[^nota-cambio-minimo].
{: .text-justify}

Lo primero que mostró la prueba fue una división clara de fortalezas y grietas. En modo de casilla muda, phi4-mini acertó casi nueve de cada diez documentos largos —sobresalió en software, contratos y chequeo texto contra tabla—, pero pagó un precio alto en tiempo: cerca de cuarenta segundos por documento, y se desplomó en afirmaciones causales. En contraste, gemma4 en formato razón más veredicto corrió tres veces más rápido (trece segundos por documento), no dejó pasar ninguna falsa aprobación y ganó las parejas de cambio mínimo, pero tropezó cuando el documento no traía el dato necesario: en vez de responder "Indefinido", tendió a contestar "No".
{: .text-justify}

El segundo hallazgo es igual de importante para llevar esto a la práctica: **¿puede el propio modelo avisarte cuándo está dudando?** Cada respuesta trae una probabilidad interna (el porcentaje de seguridad numérica que el modelo asigna a su propio veredicto; Chow 1970; Geifman y El-Yaniv 2017)[^nota-confianza]. En phi4-mini esa señal funcionó de verdad: si solo aceptas su decisión cuando supera noventa por ciento de seguridad y mandas el resto a revisión humana, deriva la mitad de los documentos largos y acierta todos los que decide, un patrón que se repitió en dos bancos independientes. En gemma4 pasó lo contrario: casi siempre marcó entre noventa y ocho y cien por ciento de seguridad, incluso cuando se equivocaba. Nunca conviene usar su seguridad interna como filtro.
{: .text-justify}

Finalmente, evalué el {% include gloss-term.html term="beneficio neto" def="Métrica del análisis de curvas de decisión que compara un filtro automático frente a revisar todo a mano o aprobar todo, ponderando cuánto cuesta dejar pasar una falsa aprobación." example="Si una falsa aprobación cuesta más de 4,2 veces una revisión manual, phi4-mini sin umbral de confianza empieza a restar valor." %} (si usar el filtro realmente ahorra tiempo y errores frente a revisar todo a mano, considerando cuánto duele dejar pasar una falsa aprobación; Elkan 2001; Vickers y Elkin 2006)[^nota-beneficio] y el ahorro real en cascada (Chen, Zaharia y Zou 2023) frente a dos rivales muy distintos: un LLM en la nube (unos veinte segundos) y una persona (unos cinco minutos por documento). La tabla ordena todas las cifras y la Figura 4 muestra a la izquierda el acierto por terreno y a la derecha dónde el filtro aporta valor o empieza a restarlo (la zona rosada).
{: .text-justify}

<div class="jev2-table-wrap">
  <table>
    <thead>
      <tr>
        <th>Prueba o escenario (documentos de 1 a 2 páginas)</th>
        <th>phi4-mini (casilla muda)</th>
        <th>gemma4 (razón + veredicto)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Acierto total en 60 documentos largos</td>
        <td>88,3 % (53/60; 1 falsa aprobación)</td>
        <td>0 falsas aprobaciones; fuerte en reglas y contratos</td>
      </tr>
      <tr>
        <td>Software / contratos / texto vs. tabla / causalidad</td>
        <td>95 % / 95 % / 90 % / 60 % (6/10)</td>
        <td>Falla en dato ausente: 28,6 % (4/14) vs. 85,7 % (12/14) de phi4</td>
      </tr>
      <tr>
        <td>30 parejas de cambio mínimo (Sí ↔ No)</td>
        <td>63,3 % (19/30)</td>
        <td>76,7 % (23/30)</td>
      </tr>
      <tr>
        <td>Tiempo mediano por documento en CPU</td>
        <td>39,6 s (más lento que la nube)</td>
        <td>13,3 s (3 veces más rápido)</td>
      </tr>
      <tr>
        <td>Seguridad interna como filtro (≥ 90 %)</td>
        <td>Útil: acierta 30/30 decididos (0 falsas aprobaciones); 94,6 % (0) y 89,5 % (1) fuera de muestra</td>
        <td>No usar: sobreconfiado (97,7 % a 99,8 % incluso al fallar)</td>
      </tr>
      <tr>
        <td>Límite de beneficio neto (con 10 % de casos conformes)</td>
        <td>Sin umbral pierde si una falsa aprobación cuesta más de 4,2 veces una revisión; con ≥ 90 % gana en 11/12 escenarios</td>
        <td>Gana en 11/12 escenarios (mDeBERTa en reglas pierde sobre 1,4 veces)</td>
      </tr>
      <tr>
        <td>Ahorro de tiempo frente a nube (20 s) y persona (5 min)</td>
        <td>Contra nube solo ahorra en pasajes &lt; 150 palabras (35 % a 72 %)</td>
        <td>Contra persona ahorra 40,3 % (179 s vs. 300 s) si cumple la mitad y 76,1 % (72 s) si cumplen 9 de 10</td>
      </tr>
    </tbody>
  </table>
</div>

<figure class="jev2-figure">
  <a class="image-popup post3-theme-link"
     href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig4-largos-y-beneficio-neto-es-light.svg"
     data-light-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig4-largos-y-beneficio-neto-es-light.svg"
     data-dark-href="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig4-largos-y-beneficio-neto-es-dark.svg"
     aria-label="Ampliar Figura 4: documentos largos y beneficio neto">
    <img class="post3-theme-image"
         src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig4-largos-y-beneficio-neto-es-light.svg"
         data-light-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig4-largos-y-beneficio-neto-es-light.svg"
         data-dark-src="/assets/images/jueces-decision-vs-respuestas-abiertas-cpu/fig4-largos-y-beneficio-neto-es-dark.svg"
         width="1280" height="620"
         alt="Desempeño en 60 documentos de 1 a 2 páginas y 30 parejas de cambio mínimo (izquierda) junto a curvas de beneficio neto según el costo de una falsa aprobación al 10 % de casos conformes (derecha)."
         loading="eager" decoding="async">
  </a>
  <figcaption><strong>Figura 4</strong> (clic para ampliar) — Izquierda: acierto por terreno (40 extractos reales y 20 políticas sintéticas) y 30 parejas de cambio mínimo. Derecha: beneficio neto cuando 10 % de los casos cumplen la regla; entrar en la zona rosada significa que el filtro local resta valor frente a revisar todo.</figcaption>
</figure>

<details class="tech-note">
  <summary>Nota técnica: fuentes reales (penta-agent y causalidad), AURC invariante a empates, ECE y DCA</summary>
  <p>Los <code>60</code> documentos largos (<code>long60</code>, <code>669–820</code> palabras) reúnen <code>40</code> extractos literales reales (<code>20</code> de reglas de gobernanza de <code>penta-agent</code> y <code>20</code> con tablas reales de mis artículos publicados sobre inferencia causal: <code>10</code> afirmaciones y <code>10</code> coherencia texto↔tabla) más <code>20</code> políticas sintéticas realistas con evidencia al inicio (<code>100 %</code> en <code>phi4-mini</code>), al medio (<code>78,9 %</code>) o al final (<code>93,8 %</code>). Todas las curvas <code>AURC</code> usan tratamiento exacto e invariante al orden en empates. En <code>long60</code>, <code>phi4-mini</code> cerrado obtuvo <code>AURC = 0,0259</code> (<code>E-AURC = 0,0178</code>, <code>AUROC = 0,8598</code>, <code>ECE = 0,052</code>; confianza media <code>92,6 %</code> al acertar frente a <code>74,4 %</code> al fallar), y fuera de muestra el umbral <code>p &ge; 0,90</code> sobre casos decididos subió <code>dir60</code> de <code>82,5 %</code> (<code>3</code> FP) a <code>94,6 %</code> (<code>0</code> FP; <code>AUROC = 0,7969</code>) y <code>xnli150</code> de <code>73,3 %</code> (<code>7</code> FP) a <code>89,5 %</code> (<code>1</code> FP; <code>AUROC = 0,7728</code>). <code>gemma4:e2b</code> híbrido marcó <code>AURC = 0,2257</code> (<code>AUROC = 0,5357</code>, <code>ECE = 0,213</code>) en <code>long60</code> y <code>AUROC = 0,5128</code> en <code>dir60</code>. En <code>DCA</code> (<code>12</code> celdas = <code>3</code> prevalencias × <code>4</code> razones <code>C_FP/C_escalar</code>, <code>w = r - 1</code> y costo local <code>0,02</code> algebraicamente unificado con costo esperado), <code>gemma4</code> híbrido logró utilidad positiva en <code>12/12</code> celdas en <code>test200</code> y <code>11/12</code> en <code>long60</code>; <code>phi4-mini</code> en <code>long60</code> subió de <code>8/12</code> (equilibrio <code>4,16x</code> a <code>10 %</code>) a <code>11/12</code> con <code>p &ge; 0,90</code>; y <code>mDeBERTa FP32</code> en reglas alcanzó <code>5/12</code> (equilibrio <code>1,42x</code>). La política <code>v4</code> queda como propuesta auditable (<code>policy-v4-proposal.json</code>, dos perfiles); el CLI <code>simil-jev --ollama</code> sigue en <code>v3</code>. Todo el análisis está cubierto por <code>72</code> pruebas unitarias deterministas y recibos <code>P1</code>–<code>P4</code>.</p>
</details>

---

## Cuatro trampas que conviene evitar desde el primer día

1. **Comprimir un clasificador de frases o pasarle preguntas.** Reescribe las reglas como afirmaciones, usa la versión sin comprimir y comprueba siempre una contradicción trivial ("El cielo es azul" frente a "El cielo es rojo") antes de confiar en él.
2. **Pedir el veredicto antes de la razón en gemma4.** En un formato estructurado, invertir esas dos líneas hizo perder dieciséis puntos porcentuales en casos inéditos.
3. **Confiar en la seguridad numérica de gemma4 o enviar páginas enteras a phi4-mini buscando rapidez.** Usa el filtro de seguridad (noventa por ciento o más) solo en phi4-mini; si compites contra la nube, recorta antes el párrafo clave a menos de ciento cincuenta palabras.
4. **Delegar juicio causal o conectar prosa libre a un programa automático.** Los mini-LLM sirven muy bien para verificar si un texto coincide con una tabla, pero no para arbitrar causalidad; y la prosa libre rompe el formato casi siempre que intentas automatizarla.
{: .text-justify}

## Hasta dónde llega esta prueba y qué me haría cambiar de opinión

- **Alcance real.** Probé un solo portátil sin tarjeta gráfica, dos modelos locales compactos y corridas fijas sin azar (ante el mismo texto, el modelo repite la misma respuesta). Las doscientas reglas iniciales las escribí yo; de los sesenta documentos largos, cuarenta son extractos reales propios y veinte son políticas sintéticas; y los subgrupos pequeños (de diez a treinta casos) tienen márgenes de incertidumbre amplios (Miller 2024). Además, los ahorros comparados asumen tiempos fijos de veinte segundos para la nube y cinco minutos para una persona.
- **Qué refutaría esta guía.** Un modelo compacto en CPU que supere ochenta y cinco por ciento de acierto en afirmaciones causales, dato ausente y parejas de cambio mínimo en menos de diez segundos, con probabilidades bien calibradas; o un clasificador de contexto largo que supere ochenta y cinco por ciento en reglas en español manteniendo menos de dos por ciento de falsas aprobaciones.
{: .text-justify}

[^nota-nli]: **Qué hace un modelo NLI (inferencia de lenguaje natural):** a diferencia de un chat que genera texto palabra por palabra, un clasificador NLI lee dos frases a la vez —una premisa y una hipótesis— y entrega tres puntajes que suman cien por ciento: respaldo, contradicción o neutralidad. Como no redacta prosa, corre en decenas de milisegundos en una CPU común.

[^nota-cuantizacion]: **Qué es comprimir un modelo (INT8 frente a FP32):** los modelos guardan millones de números decimales llamados pesos. En formato FP32 (precisión completa de 32 bits) cada número conserva muchos decimales; cuantizar a INT8 (enteros de 8 bits) los redondea para ocupar una cuarta parte de la memoria. En muchos modelos el redondeo casi no se nota, pero en clasificadores sensibles como mDeBERTa-v3 puede alterar por completo las fronteras entre contradicción y neutralidad.

[^nota-json]: **Qué es JSON en un flujo automático:** es una ficha de texto con pares de etiqueta y valor, por ejemplo `{"reason": "Falta la segunda carta", "verdict": "no"}`. Un programa puede leer la etiqueta del veredicto sin adivinar dónde termina la respuesta, mientras una persona lee la razón en lenguaje natural.

[^nota-cambio-minimo]: **Por qué importan las parejas de cambio mínimo:** un modelo puede acertar muchas pruebas guiándose por palabras sueltas o longitud del texto en lugar de entender la regla. Cambiar un solo dato clave —por ejemplo, bajar un promedio de 5,8 a 5,2 o quitar una cláusula de cifrado— comprueba si el modelo realmente capta la condición que decide el caso.

[^nota-confianza]: **Qué significa que una probabilidad esté calibrada:** cuando un modelo está bien calibrado, los casos en que dice estar noventa por ciento seguro aciertan cerca de nueve de cada diez veces, y su seguridad baja cuando se equivoca. Si un modelo marca casi siempre noventa y ocho por ciento tanto al acertar como al fallar, está sobreconfiado y su puntaje no sirve para decidir qué casos enviar a revisión humana.

[^nota-beneficio]: **Cómo se lee el beneficio neto (análisis de curvas de decisión):** en vez de mirar solo el porcentaje de acierto, esta herramienta compara el filtro contra dos alternativas extremas: aprobar todo sin mirar o revisar todo a mano. Cuando dejar pasar un error cuesta muchas veces más que hacer una revisión, un filtro que comete falsas aprobaciones termina saliendo más caro que no usar inteligencia artificial.

---

## Referencias

- Bowman, Samuel R. y George Dahl. 2021. ["What Will it Take to Fix Benchmarking in Natural Language Understanding?"](https://aclanthology.org/2021.naacl-main.385.pdf) En *Proceedings of the 2021 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies*, 4843–4855. Association for Computational Linguistics. [DOI](https://doi.org/10.18653/v1/2021.naacl-main.385) · [Scholar](https://scholar.google.com/scholar_lookup?title=What+Will+it+Take+to+Fix+Benchmarking+in+Natural+Language+Understanding%3F&doi=10.18653%2Fv1%2F2021.naacl-main.385)
- Chen, Lingjiao, Matei Zaharia y James Zou. 2023. ["FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance."](https://arxiv.org/pdf/2305.05176) Preimpresión en arXiv, 9 de mayo de 2023 (documento de trabajo, no artículo revisado por pares). [DOI](https://doi.org/10.48550/arXiv.2305.05176) · [Scholar](https://scholar.google.com/scholar_lookup?title=FrugalGPT%3A+How+to+Use+Large+Language+Models+While+Reducing+Cost+and+Improving+Performance&doi=10.48550%2FarXiv.2305.05176)
- Chow, C. K. 1970. ["On Optimum Recognition Error and Reject Tradeoff."](https://doi.org/10.1109/TIT.1970.1054406) *IEEE Transactions on Information Theory* 16 (1): 41–46. [Scholar](https://scholar.google.com/scholar_lookup?title=On+optimum+recognition+error+and+reject+tradeoff&doi=10.1109%2FTIT.1970.1054406)
- Demszky, Dorottya, Kelvin Guu y Percy Liang. 2018. ["Transforming Question Answering Datasets Into Natural Language Inference Datasets."](https://arxiv.org/pdf/1809.02922) Preimpresión en arXiv, 9 de septiembre de 2018 (documento de trabajo, no artículo revisado por pares). [DOI](https://doi.org/10.48550/arXiv.1809.02922) · [Scholar](https://scholar.google.com/scholar_lookup?title=Transforming+Question+Answering+Datasets+Into+Natural+Language+Inference+Datasets&doi=10.48550%2FarXiv.1809.02922)
- Elkan, Charles. 2001. ["The Foundations of Cost-Sensitive Learning."](https://cseweb.ucsd.edu/~elkan/rescale.pdf) En *Proceedings of the Seventeenth International Joint Conference on Artificial Intelligence (IJCAI-01)*, 973–978. Morgan Kaufmann.
- Geifman, Yonatan y Ran El-Yaniv. 2017. ["Selective Classification for Deep Neural Networks."](https://proceedings.neurips.cc/paper/2017/hash/4a8423d5e91fda00bb7e46540e2b0cf1-Abstract.html) En *Advances in Neural Information Processing Systems* 30 (NIPS 2017), 4885–4894. Curran Associates.
- He, Pengcheng, Jianfeng Gao y Weizhu Chen. 2023. ["DeBERTaV3: Improving DeBERTa using ELECTRA-Style Pre-Training with Gradient-Disentangled Embedding Sharing."](https://openreview.net/forum?id=sE-9p724lH) En *Eleventh International Conference on Learning Representations (ICLR 2023)*. Modelo ONNX evaluado: [cross-encoder/nli-deberta-v3-small](https://huggingface.co/cross-encoder/nli-deberta-v3-small).
- Laurer, Moritz, Wouter van Atteveldt, Andreu Casas y Kasper Welbers. 2024. ["Less Annotating, More Classifying: Addressing the Data Scarcity Issue of Supervised Machine Learning with Deep Transfer Learning and BERT-NLI."](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/05BB05555241762889825B080E097C27/S1047198723000207a.pdf/div-class-title-less-annotating-more-classifying-addressing-the-data-scarcity-issue-of-supervised-machine-learning-with-deep-transfer-learning-and-bert-nli-div.pdf) *Political Analysis* 32 (1): 84–100. Modelo ONNX multilingüe evaluado: [MoritzLaurer/mDeBERTa-v3-base-mnli-xnli](https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli). Corpus externo: [facebook/xnli](https://huggingface.co/datasets/facebook/xnli). [DOI](https://doi.org/10.1017/pan.2023.20) · [Scholar](https://scholar.google.com/scholar_lookup?title=Less+Annotating%2C+More+Classifying%3A+Addressing+the+Data+Scarcity+Issue+of+Supervised+Machine+Learning+with+Deep+Transfer+Learning+and+BERT-NLI&doi=10.1017%2Fpan.2023.20)
- Miller, Evan. 2024. ["Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations."](https://arxiv.org/pdf/2411.00640) Preimpresión en arXiv, 1 de noviembre de 2024 (documento de trabajo, no artículo revisado por pares). [DOI](https://doi.org/10.48550/arXiv.2411.00640) · [Scholar](https://scholar.google.com/scholar_lookup?title=Adding+Error+Bars+to+Evals%3A+A+Statistical+Approach+to+Language+Model+Evaluations&doi=10.48550%2FarXiv.2411.00640)
- Ribeiro, Marco Tulio, Tongshuang Wu, Carlos Guestrin y Sameer Singh. 2020. ["Beyond Accuracy: Behavioral Testing of NLP Models with CheckList."](https://www.aclweb.org/anthology/2020.acl-main.442.pdf) En *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics*, 4902–4912. Association for Computational Linguistics. [DOI](https://doi.org/10.18653/v1/2020.acl-main.442) · [Scholar](https://scholar.google.com/scholar_lookup?title=Beyond+Accuracy%3A+Behavioral+Testing+of+NLP+Models+with+CheckList&doi=10.18653%2Fv1%2F2020.acl-main.442)
- Tam, Zhi Rui, Cheng-Kuang Wu, Yi-Lin Tsai, Chieh-Yen Lin, Hung-yi Lee y Yun-Nung Chen. 2024. ["Let Me Speak Freely? A Study on the Impact of Format Restrictions on Large Language Model Performance."](https://aclanthology.org/2024.emnlp-industry.91.pdf) En *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing: Industry Track*, 1218–1236. Association for Computational Linguistics. [DOI](https://doi.org/10.18653/v1/2024.emnlp-industry.91) · [Scholar](https://scholar.google.com/scholar_lookup?title=Let+Me+Speak+Freely%3F+A+Study+On+The+Impact+Of+Format+Restrictions+On+Large+Language+Model+Performance.&doi=10.18653%2Fv1%2F2024.emnlp-industry.91)
- Vickers, Andrew J. y Elena B. Elkin. 2006. ["Decision Curve Analysis: A Novel Method for Evaluating Prediction Models."](https://doi.org/10.1177/0272989X06295361) *Medical Decision Making* 26 (6): 565–574. [Scholar](https://scholar.google.com/scholar_lookup?title=Decision+Curve+Analysis%3A+A+Novel+Method+for+Evaluating+Prediction+Models&doi=10.1177%2F0272989X06295361)
