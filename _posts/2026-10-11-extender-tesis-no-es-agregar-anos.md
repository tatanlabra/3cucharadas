---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Extender mi tesis en 3 cucharadas (parte II): lo que el recambio escolar todavía no permite concluir"
subtitle: "Cómo separar cierres reales de ruido administrativo (2015–2026), por qué los datos no respaldan una mejora automática del mercado escolar y qué exige planificar la continuidad."
date: 2026-10-11 10:00:00 -0300
last_modified_at: 2026-12-13 20:15:00 -0300
categories: [datos, educacion, politica-publica]
tags: [educacion, mercado-escolar, cierre-escolar, mineduc, datos-administrativos, replicabilidad, simce, admision, slep, territorio]
description: "Extensión 2015–2026 de la tesis sobre cierre escolar en Chile: regla operativa para distinguir cierres reales de fusiones, contraste empírico del relato de destrucción creativa y límites territoriales para planificar la continuidad."
excerpt: "Antes de debatir si el recambio escolar mejora la educación, hay que medir qué cerró de verdad. Los registros 2015–2026 muestran vaciamiento previo y escasa sustitución cercana, sin respaldo empírico para asumir que el mercado corrige solo la oferta."
author: clabra
lang: es
ref: extender-tesis-no-es-agregar-anos
permalink: /datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/
audio:
  duracion_s: 1188
  fecha: "2026-10-17"
  generador: NotebookLM (Google)
  voces: 2
  idioma: es
  plataformas:
    - nombre: Spotify
      url: https://open.spotify.com/episode/7ho9naqSgAotsTfcsBmOwc
    - nombre: Apple Podcasts
      url: https://podcasts.apple.com/cl/podcast/id6811713988
header:
  teaser: /assets/images/heroes-v2/extender-tesis-no-es-agregar-anos/teaser-1280x720.webp
  og_image: /assets/images/heroes-v2/extender-tesis-no-es-agregar-anos/og-1200x630.webp
  og_image_alt: "Escuelas en distintos estados y contornos superpuestos como metáfora de cierres y cambios en la oferta educativa."
  overlay_image: /assets/images/heroes-v2/extender-tesis-no-es-agregar-anos/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/extender-tesis-no-es-agregar-anos/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser_mobile: /assets/images/heroes-v2/extender-tesis-no-es-agregar-anos/teaser-mobile-640x360.webp
visual_id: extender-tesis-no-es-agregar-anos
editorial_contract: societal-contribution-v1
table_contract: explicit-v1
math: true
toc: true
toc_sticky: true
comments: true
author_profile: true
distribution:
  social: true
  republish: []
ai_disclosure:
  level: some_ai
  components:
    text: assisted
    hero: generated
    audio: generated
---

{% include thesis-series-nav.html current=2 %}

{% include thesis-takeaway.html
  lang="es"
  lead="Sobre **346 comunas (2015–2026)**, depuramos qué cierra realmente y ponemos a prueba si el recambio mejora la oferta. Las escuelas se vacían años antes y rara vez hay reemplazo cercano: **no hay respaldo empírico para asumir que el mercado corrige solo la calidad**."
  c1="**Qué cierra de verdad:** de 900 cierres oficiales quedan **296 cierres netos** sin fusiones (más 29 en 2025→2026), ante 55,7 % menos población escolar al 2050."
  c2="**Sin filtro claro por puntaje:** domina el vaciamiento previo (−37,5 % en tres años), no el SIMCE ni mejoras automáticas."
  c3="**Alternativas estrechas:** solo **38 cierres** tienen apertura compatible a ≤ 10 km; los traslados observados priorizan cercanía (1,83 km), no mayor puntaje."
  annex_url="/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/anexo-metodologico/"
  annex_label="Anexo metodológico II"
  viewer_url="#territorial-evidence-map"
  viewer_label="Visor territorial interactivo"
  gloss_hint=true
%}

La [parte I]({{ '/datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/' | relative_url }}) auditó los registros de 1992–2012 y dejó abierta una pregunta concreta: cuando una escuela sale del sistema y otra entra, ¿mejoran las oportunidades de aprender o solo cambia el registro administrativo?
{: .text-justify}

Esta segunda entrega aborda esa pregunta con **dos objetivos medibles** sobre los registros oficiales hasta 2026. Primero, **depurar la regla para identificar cierres escolares efectivos**, separando escuelas que realmente desaparecen de fusiones, anexos o cambios de código. Segundo, **poner a prueba el argumento schumpeteriano de la “destrucción creativa” en el sistema escolar chileno**: revisar si los datos respaldan la idea de que el recambio escolar desplaza establecimientos de peor desempeño y los sustituye por mejores alternativas, o si —a falta de esa evidencia— confiar en una autorregulación del mercado deja expuestos a territorios y estudiantes que requieren planificación explícita de continuidad.
{: .text-justify}

<span id="claim-causal-boundary"></span>La frontera epistémica debe quedar fijada desde el comienzo: **este análisis no identifica si el recambio mejora o empeora los resultados educativos.** Eso no significa afirmar que el efecto sea cero ni que los cierres nunca respondan a problemas pedagógicos. En las comparaciones de puntajes SIMCE con soporte suficiente, el {% include gloss-term.html term="efecto mínimo detectable (MDE)" def="Tamaño mínimo que debería tener una diferencia real para que un diseño concreto logre distinguirla del azar con alta probabilidad, dado su número de casos." example="Con 21 cierres comparables en el pareo comunal exacto, un MDE cercano a 0,18 desviaciones estándar impide confirmar o descartar diferencias pequeñas en puntajes." %} ronda entre **0,18 y 0,23 desviaciones estándar (DE)**: bajo esos diseños no podemos detectar diferencias menores a ~0,2 DE, ni a favor ni en contra. Además, los registros administrativos miden establecimientos por Rol Base de Datos (RBD) y dependencia, no el desempeño ni la salida de cada sostenedor jurídico. Lo que los datos sí permiten evaluar —con rigor— es si la promesa de una mejora automática tiene sustento empírico en la evidencia disponible (todo el desarrollo econométrico y el mapa de ventanas viven en el [anexo metodológico II]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/anexo-metodologico/' | relative_url }})).
{: .text-justify}

## Cucharada 1: qué cierra realmente y por qué el registro bruto engaña

### Depurar el ruido administrativo: de 900 cierres oficiales a 296 cierres netos

Antes de preguntarse si el recambio mejora la educación, hay que resolver un problema previo: en el directorio del Ministerio de Educación, una salida no siempre equivale a una escuela que desaparece. Un establecimiento puede entrar en receso, fusionarse con otro, cambiar de RBD, perder una sede o dejar de impartir un nivel mientras sigue operando. Por eso se define como cierre oficial únicamente el paso desde un estado no cerrado al código 3 (el receso no es cierre; la desaparición sin código queda como salida desconocida) y se aplica una {% include gloss-term.html term="regla de cierre inferido (D1 y D2)" def="Filtro que separa los cierres efectivos de escuela de los cambios administrativos (D1) y descarta fusiones o absorciones en bloque donde casi todos los estudiantes pasan al mismo receptor (D2)." example="Si un colegio cambia de código o traslada al 80 % de sus alumnos a una misma escuela vecina, la regla lo clasifica como continuidad o absorción y no como cierre neto." %}.
{: .text-justify}

<span id="claim-event-count"></span>**Resultado.** Entre 2016 y 2025 el directorio suma **900 cierres oficiales**: 684 desde actividad, 215 desde receso y uno desde autorización sin matrícula. De las 684 escuelas antes activas, la mitad (346) tenía estudiantes y **338 ya registraban matrícula cero**. Al depurar identidad y oferta quedan **330 cierres estrictos** del establecimiento en el nivel que atendía (nivel D1); los otros 16 corresponden a sedes o anexos, consolidaciones administrativas, reemplazos de RBD o casos no resueltos (otros cuatro candidatos a reemplazo en la misma sede se apartan del ejercicio espacial).
{: .text-justify}

Al incorporar el seguimiento de alumnos mediante la Regla de Cierre Escolar Inferido desde los Datos (RCID v1, nivel D2) —que descarta absorciones en bloque donde al menos el 70 % de los estudiantes desplazados pasa a un único receptor estable con índice de Herfindahl-Hirschman (IHH) de destinos ≥ 0,50— se retiran 34 absorciones y quedan **296 cierres bajo D2 conservador** y **266 cierres limpios** con horizonte *t*+1 observado completo. *Límite abierto:* en esta entrega no se ha ejecutado todavía una grilla completa de sensibilidad sobre esos umbrales de D2 (por ejemplo, 60/70/80 % × 0,40/0,50/0,60), por lo que los conteos D2 quedan condicionados a esa definición operativa (ver [anexo metodológico II]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/anexo-metodologico/' | relative_url }})).
{: .text-justify}

Al extender la observación hasta **2026**, tres magnitudes operan en planos distintos y no deben mezclarse:
{: .text-justify}

- **Contracción demográfica nacional:** la matrícula completa cae en **74.816 estudiantes** entre 2025 y 2026 (de 3.541.840 a 3.467.024; 74.762 en escuelas con directorio activo), un orden de magnitud muy superior al peso directo de los cierres.
- **Cohorte 2025→2026 confirmada:** se verifican **29 cierres** que cumplen simultáneamente D1 y D2 (cero absorciones filtradas en esa cohorte).
- **Corte preliminar 2026 (pendiente de 2027):** en el directorio 2026 figuran **63 salidas provisionales** de escuelas activas en 2025 (46 código 3 de cierre, 12 código 2 de receso y 5 otros estados o ausencias; 58 con matrícula activa en 2025 y registro en 2026), un conjunto que solo podrá clasificarse bajo D1/D2 cuando exista seguimiento en 2027.

### El mercado escolar no es intercambiable y la demografía estrecha el margen

Una sala cuna no sustituye a una escuela básica ni a un liceo. Por eso cada mercado local se delimita por **comuna y segmento educativo exacto** (educación inicial separada por subnivel, básica y media), una frontera operativa que no supone que las familias elijan solo dentro de su comuna (Quintero-Fragozo, Cortés y Sarrias 2023[^quinterofragozo2023]).
{: .text-justify}

<span id="claim-demography"></span>El telón de fondo demográfico vuelve urgente mirar el sistema con esta precisión. Según la proyección nacional del [INE con base en el Censo 2024](https://www.ine.gob.cl/estadisticas-por-tema/demografia-y-poblacion/estimaciones-y-proyecciones-de-poblacion) (estimada hasta 2024 y proyectada desde 2025 al 30 de junio de cada año), la población de 6 a 17 años cae de **3.081.791 en 2025** a **1.366.155 en 2050**: 55,7 % menos. La cifra describe población y no dicta cierres automáticos, pero estrecha el margen para improvisar capacidad, transporte y continuidad por territorio. En paralelo, los Servicios Locales de Educación Pública (SLEP, regulados por la [Ley 21.040](https://www.bcn.cl/leychile/navegar?idNorma=1111237) y su [calendario de traspaso](https://dep.gob.cl/calendario-de-traspaso/)) administran únicamente los establecimientos públicos traspasados a su red: un traspaso no es un cierre ni permite atribuirles eventos anteriores.
{: .text-justify}

Con cierres netos depurados por segmento, el siguiente paso es someter a prueba la hipótesis central de la destrucción creativa: **¿se van las escuelas de peor desempeño y dejan paso a mejores alternativas?**
{: .text-justify}

## Cucharada 2: el relato schumpeteriano no encuentra respaldo en los puntajes; lo que domina es el vaciamiento

### Las escuelas se vacían años antes de cerrar; el filtro por calidad no aparece

<span id="claim-enrolment-path"></span>La única señal empírica contundente antes del cierre es la pérdida acelerada de matrícula, no un desplome limpio de puntajes. Entre los 684 cierres desde actividad, 665 cuentan con tres años completos previos y **sus medianas caen 28 → 23 → 1 estudiante**. En el panel 2015–2026 de escuelas D2, el logaritmo de la matrícula en el año previo al cierre ya está casi una desviación estándar por debajo de las escuelas activas (SMD = −0,976). Dentro de cada escuela cerrada, respecto de cuatro años antes (*t*−4), la matrícula en *t*−1 acumula una caída de **−0,47 log (−37,5 % en tres años)**, con **−0,33 log (−28,0 %)** concentrados solo en el último año activo (*t*−2 a *t*−1). Esta trayectoria documenta vaciamiento previo —compatible con baja natalidad, migración, dificultades pedagógicas o anticipación del cierre—, sin identificar cuál de esos mecanismos lo gatilla.
{: .text-justify}

<span id="claim-outcomes"></span>Cuando se intenta verificar si los establecimientos que cierran rendían peor que sus pares comparables, el soporte estadístico se desploma. De los 330 cierres estrictos D1, solo 97 tienen SIMCE y 46 tienen datos de admisión; exigir pareo comunal exacto en seis variables deja apenas **21 y 8**, respectivamente: 21 cierres en SIMCE (+0,029 DE; IC 95 % [−0,095; +0,158], MDE ≈ 0,18 DE) y 8 en admisión (bajo el mínimo retrospectivo de diez casos, por lo que queda no estimable), descartando 76 de 97 en SIMCE y 38 de 46 en admisión. Si se relaja el pareo al nivel regional —retirando el tramo de tamaño, la variable más desequilibrada— y se aplica contracción de {% include gloss-term.html term="Bayes empírico" def="Técnica estadística que acerca las estimaciones ruidosas de grupos pequeños hacia el promedio del conjunto, dando mayor peso a los casos medidos con más precisión." example="Una escuela diminuta con fluctuaciones bruscas de puntaje se modera hacia la media regional, mientras una escuela grande conserva casi intacta su brecha." %} (Morris 1983[^morris1983]), se recuperan **95 de 97 cierres en SIMCE** y **44 de 46 en admisión**. Aun así, el soporte se gana relajando la comparabilidad por tamaño, la contracción invierte el signo crudo en SIMCE (−0,0751 DE cruda frente a +0,0061 DE contraída) y ambos intervalos siguen cruzando cero (MDE ≈ 0,23 DE en SIMCE).
{: .text-justify}

{: .table-caption}
**Tabla 1.** Señales previas al cierre y comparaciones de puntaje: soporte, resultado y límite (2016–2025)

| Señal | Soporte | Resultado | Límite |
|---|---:|---:|---|
| Matrícula antes del cierre | 665 cierres | Medianas 28 → 23 → 1 | Describe vaciamiento previo; no identifica su causa. |
| SIMCE antes del cierre | 76 cierres | Medianas −0,232 → −0,235 → −0,083 DE | Cobertura de 11,1 % sobre los 684 cierres desde actividad; el salto final con cohortes diminutas refleja ruido de composición. |
| IVE-SINAE antes del cierre | 188 cierres | Medianas 0,882 → 0,910 → 0,946 | Composición escolar agregada, no vulnerabilidad individual. |
| SIMCE entre escuelas comparables (pareo comunal exacto) | 21 cierres | +0,029 DE; IC 95 % [−0,095; +0,158] | El intervalo incluye ambos signos (MDE ≈ 0,18 DE); descarta 76 de 97 cierres con SIMCE. |
| Admisión entre quienes rinden (pareo comunal exacto) | 8 cierres | −0,001 DE; intervalo no estimable | No alcanza el mínimo retrospectivo de diez cierres. |
| SIMCE en soporte extendido (pareo regional + Bayes empírico) | 95 de 97 cierres | Cruda −0,0751 DE; contraída +0,0061 DE; IC 95 % [−0,1467; +0,1715] | Recupera 97,9 % al eliminar el tramo de tamaño; el signo cambia por ponderación y el intervalo cruza cero (MDE ≈ 0,23 DE). |
| Admisión en soporte extendido (pareo regional + Bayes empírico) | 44 de 46 cierres | Cruda −0,0987 DE; contraída −0,0420 DE; IC 95 % [−0,1352; +0,0616] | Recupera 95,7 % del soporte; el intervalo cruza cero. |
{: .table--compact .table--scroll}

En la Tabla 1 conviene no mezclar dos denominadores distintos: los **76 cierres** de la trayectoria SIMCE son aquellos con tres mediciones previas (11,1 % de los 684 cierres desde actividad), mientras que los **76 descartados** del pareo comunal salen de los 97 cierres estrictos D1 con al menos un SIMCE. El repunte aparente de la mediana SIMCE de −0,235 a −0,083 DE en el último año es compatible con ruido de composición en cohortes diminutas, no con una mejora pedagógica súbita. Además, "no estimable" no significa cero ni empate: significa que publicar un intervalo exigiría fingir información inexistente. El mínimo de diez es una regla retrospectiva fijada para no adaptar umbrales a los signos observados. Al depurar flujos bajo D2, el soporte comunal pasa a 17 cierres en SIMCE (+0,017 DE, cruzando cero) y 5 en admisión (−0,057 DE, bajo el mínimo). Comparar extremos sin contrafactual creíble confunde mejora con regresión a la media (Chay, McEwan y Urquiola 2005[^chay2005]), y la estratificación altera promedios sin elevar aprendizajes (Hsieh y Urquiola 2006[^hsieh2006]). El −4,3 % de la parte I y el +0,029 reciente tampoco son comparables: cambian período, unidad y estimando.
{: .text-justify}

<span id="claim-new-schools"></span>La otra mitad de la hipótesis schumpeteriana —que entren colegios mejores— tampoco encuentra evidencia concluyente: para escuelas nuevas quedan apenas 4/6/8 casos comparables en SIMCE y 1/1/2 en admisión, todos bajo el mínimo de diez, por lo que el desempeño de las entrantes es **no estimable bajo el criterio adoptado**. <span id="claim-decomposition"></span>Y en la contabilidad de cada mercado, el aporte agregado del recambio es −0,000105 DE en SIMCE (IC 95 % [−0,000346; +0,000103], cruza cero) y +0,000113 DE en admisión ([+0,000027; +0,000213]): este último excluye cero estadísticamente, pero es económicamente despreciable y está acotado por construcción por el tamaño diminuto de las escuelas que salen. Son identidades contables que **no informan causalmente sobre la hipótesis de destrucción creativa**.
{: .text-justify}

### Por qué el panel comunal 2015–2026 refleja declive territorial y no un efecto aislado del cierre

Al subir el foco al panel balanceado de **346 comunas entre 2015 y 2026** (homologando las 21 comunas de Ñuble; 122 comunas con al menos un cierre D2), las regresiones de referencia verificadas en Python, R y Julia y el {% include gloss-term.html term="estudio de eventos escalonado (Sun–Abraham)" def="Método que compara unidades que experimentan un evento en distintos años contra unidades nunca afectadas, ponderando por cohorte para evitar sesgos cuando el efecto cambia con el tiempo." example="Permite seguir la matrícula comunal antes y después del primer cierre en cada comuna sin mezclar cohortes de 2017 con cohortes de 2024." %} (Sun y Abraham 2021[^sunabraham2021]; junto a la imputación de Borusyak, Jaravel y Spiess 2024[^borusyak2024] y las cotas de sensibilidad de Rambachan y Roth 2023[^rambachan2023] en el [anexo metodológico II]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/anexo-metodologico/' | relative_url }})) convergen en un diagnóstico nítido: **las comunas donde cierran colegios ya vienen perdiendo matrícula, y el diseño agregado no aísla un efecto causal del cierre**.
{: .text-justify}

Bajo referencia en *t*−1, el promedio agregado cruza cero (−0,0184 log, *p* = 0,072), pero arrastra una pre-tendencia significativa en *e* = −2 (+0,59 %, *p* = 0,042) que contradice la ausencia de anticipación desmentida por el panel A de la Figura 1. Al mover la referencia a *t*−2 (83 comunas tratadas 2017–2025, alineadas con la parte III), las pre-tendencias anteriores se aplanan (Wald *p* = 0,74), pero emerge una caída creciente desde −0,59 % en *e* = −1 hasta −6,40 % en *e* = +8 (sostenida al final por apenas 2 a 4 cohortes tempranas) que vuelve a cruzar cero ante desviaciones moderadas de tendencias paralelas.
{: .text-justify}

Un **orden de magnitud mecánico condicional** ilustra por qué esa caída comunal no puede leerse como impacto aislado del cierre: combinando una mediana de 23 alumnos dos años antes del cierre (y 1 en el último año), 26,6 % de traslados fuera de comuna y un promedio de ~2,4 cierres D2 por comuna tratada (296/122), la pérdida directa esperada ronda **~15 estudiantes por comuna** (~0,15 % en una comuna de 10.000 alumnos o ~0,75 % en una de 2.000). Que las trayectorias comunales muestren caídas de −1,8 % a −6,4 % es difícil de conciliar con el efecto mecánico de un cierre y apunta, en cambio, a declive demográfico diferencial y cierres sucesivos acumulados.
{: .text-justify}

<figure class="post3-figure data-visualization" id="fig-p2-preclosure-and-staggered-2026">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-es-light-desktop.svg' | relative_url }}" data-light-href="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-es-light-desktop.svg' | relative_url }}" data-dark-href="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-es-dark-desktop.svg' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" srcset="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-es-light-mobile.svg' | relative_url }}" data-light-srcset="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-es-light-mobile.svg' | relative_url }}" data-dark-srcset="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-es-dark-mobile.svg' | relative_url }}">
      <img class="post3-theme-image" src="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-es-light-desktop.svg' | relative_url }}" data-light-src="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-es-light-desktop.svg' | relative_url }}" data-dark-src="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-es-dark-desktop.svg' | relative_url }}" alt="Figura en dos paneles 2015–2026 en escala log por 100: panel izquierdo con el vaciamiento previo al cierre en escuelas D2 (−47,0 acumulado de t = −4 a t = −1, equivalente a −37,5 %; −32,8 o −28,0 % solo en el último año); panel derecho con el estudio de eventos escalonado de matrícula comunal de e = −4 a e = +8 bajo Sun-Abraham con referencia en t−2 (cohortes 2017–2025) y en t−1 (cohortes 2016–2025)." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figura 1.</strong> Vaciamiento previo en escuelas D2 (log × 100: −47,0 acumulado en tres años, −37,5 %; −32,8 en el último año, −28,0 %) y dinámica escalonada comunal 2015–2026 (346 comunas, horizontes <em>e</em> = −4..+8; en <em>e</em> = +8 sobreviven 2 cohortes en ref. <em>t</em>−2 y 3 en ref. <em>t</em>−1). Con referencia en <em>t</em>−1, el agregado cruza cero (−0,0184), pero <em>e</em> = 0 (−0,97 %, EE 0,28) sigue a una pre-tendencia en <em>e</em> = −2 (+0,59 %, <em>p</em> = 0,042). Con referencia limpia en <em>t</em>−2 (83 comunas 2017–2025), las pre-tendencias se aplanan (Wald <em>p</em> = 0,74), pero la caída posterior (−1,79 % a −6,40 %) supera ampliamente el orden de magnitud mecánico de un cierre.
    <span class="figure-source">Fuente: elaboración propia sobre Directorio y Matrícula Oficial MINEDUC 2015–2026 (verificación computacional cruzada en Python, R y Julia).</span>
    <span class="figure-data"><a href="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026.csv' | relative_url }}">Tabla de datos (CSV)</a> · <a href="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-es-light-desktop.png' | relative_url }}">PNG claro</a> · <a href="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-es-dark-desktop.png' | relative_url }}">PNG oscuro</a></span>
  </figcaption>
</figure>

Si los promedios de puntajes y los paneles comunales no ofrecen respaldo a una depuración automática hacia mejor calidad, queda bajar al mapa: **¿qué alternativas reales encontraron las familias y los estudiantes en su territorio?**
{: .text-justify}

## Cucharada 3: pocas sustituciones cercanas y traslados por proximidad, no por puntaje

### La sustitución territorial cercana es la excepción, no la regla

Para medir si donde cierra una escuela aparece efectivamente una alternativa compatible, se cruzan los cierres estrictos con aperturas operativas (tras al menos dos años previos sin actividad en 2013–2025) dentro de 10 km y entre *t* y *t*+2, usando la ubicación del cierre en *t*−1 y la primera coordenada oficial válida entre el año de entrada y 2025. Como las entradas llegan a 2025, los cierres de 2024 y 2025 quedan censurados por la derecha en su ventana *t*+2, de modo que el conteo constituye una cota inferior para las cohortes más recientes.
{: .text-justify}

<span id="claim-territorial"></span>**Resultado.** De 330 cierres estrictos (320 con coordenada) y 414 aperturas (389 con coordenada elegible), tras excluir posibles reemplazos administrativos, segmentos distintos y nueve trayectorias inestables quedan apenas **38 cierres vinculados por proximidad con 29 aperturas únicas**. Incluso donde existe una apertura cercana, la proximidad dimensiona el fenómeno pero no demuestra vacantes ni acceso efectivo.
{: .text-justify}

<span id="claim-el-salvador"></span>Para mostrar en concreto estos límites espaciales incluí El Salvador por mi vínculo biográfico con la localidad (no como caso representativo, y en una ventana previa a 2016–2025). La Escuela n.º 14 (RBD 391) cerró al terminar 2013 y se fusionó con la n.º 1 (RBD 390): los directorios ubican la primera en Diego Portales 500 y el [reglamento institucional](https://fees.cl/wp-content/uploads/2019/12/Reglamento-de-convivencia-2019-2020.pdf) la segunda en Diego Portales 1510, mientras la [BCN](https://www.bcn.cl/laborparlamentaria/documento?id=636175) documenta el traspaso de 1.º a 6.º básico. La matrícula conjunta cayó de 1.399 en 2004 a 977 en 2013 (−30,2 %), y en 2014 la n.º 1 saltó de 432 a 738 estudiantes. La contracción demográfica es plausible, pero no prueba por sí sola el motivo administrativo.
{: .text-justify}

<div id="territorial-evidence-map"></div>
{% include thesis-extension-stylized-evidence.html %}

El visor contrasta la coordenada oficial MINEDUC con un candidato histórico de OpenStreetMap; la línea representa la fusión documentada, no el trayecto de cada alumno. La [auditoría de coordenadas]({{ '/datos/educacion/auditoria-coordenadas-rbd/' | relative_url }}) conserva el GeoJSON completo.
{: .text-justify}

### Adónde se reubicaron los estudiantes desplazados: cercanía y misma dependencia, sin salto de SIMCE

La literatura sobre cierres ofrece resultados heterogéneos según unidad y diseño: Grau, Hojman y Mizala (2018[^grau2018]) estiman aumentos en deserción y repitencia tras cierres chilenos; Elacqua y colaboradores (2012[^elacqua2012]) advierten escasez de alternativas de calidad; Paredes y Fresard (2018[^paredes2018]) observan traslados hacia escuelas de mejor desempeño; e Iocco (2024[^iocco2024]) y Taghizadeh (2020[^taghizadeh2020]) encuentran efectos medios cercanos a cero.
{: .text-justify}

**Resultado en la muestra observable de traslados.** Al seguir **9.093 traslados individuales** provenientes de **101 cierres limpios D2** (el subconjunto de los 266 cierres en cohortes 2016–2024 que cuenta con coordenadas válidas, SIMCE observado y al menos dos alternativas activas dentro de 15 km) mediante un {% include gloss-term.html term="logit condicional" def="Modelo de elección discreta que estima qué atributos de las alternativas disponibles se asocian con el destino efectivamente observado de cada estudiante." example="Compara la escuela receptora elegida con las demás escuelas abiertas a menos de 15 km según distancia, comuna, dependencia, tamaño y puntaje." %} (McFadden 1974[^mcfadden1974], especificado en el [anexo metodológico II]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/anexo-metodologico/' | relative_url }})), el patrón es inequívoco dentro de ese subconjunto: la distancia mediana de traslado es **1,83 km** (media 2,89 km), el **73,4 % sigue en su misma comuna** y la reubicación **se concentra en** escuelas de la misma dependencia y mayor matrícula, **sin migración sistemática hacia mayor SIMCE** (coeficiente negativo no significativo al 5 %, *z* = −1,71; cambio medio descriptivo realizado de −0,035 DE, sin intervalo formal). En otras palabras, en los traslados medibles el desplazamiento responde a geografía, dependencia y capacidad disponible, no a un salto hacia establecimientos de mejor puntaje.
{: .text-justify}

### Por qué los calendarios de SLEP y SAE tampoco entregan un atajo causal aquí

Si la dinámica espontánea del recambio no respalda una mejora automática, cabe preguntarse si los cambios institucionales recientes —el traspaso gradual a los SLEP y la entrada del Sistema de Admisión Escolar (SAE)— permiten identificar efectos sobre matrícula, oferta o concentración. <span id="claim-slep-sae"></span>Sus calendarios escalonados parecen experimentos naturales listos para usar, pero en estos datos ninguno supera las pruebas mínimas de identificación.
{: .text-justify}

{: .table-caption}
**Tabla 2.** Diagnóstico de identificación para SLEP y SAE: hipótesis, resultado y prueba que falla

| Análisis | Hipótesis puesta a prueba | Resultado observado | Prueba que falla |
|---|---|---|---|
| SLEP | El traspaso cambia matrícula u oferta frente a territorios con trayectoria previa comparable. | Ninguna de las 25 combinaciones territorio-horizonte tuvo comparación sintética admisible; con diferencias en diferencias sintéticas el cambio medio es −0,0004 (percentiles 2,5–97,5 de las 25 combinaciones: [−0,0526; +0,0966]) en log de matrícula pública y +0,0041 [−0,0289; +0,0431] en log de escuelas activas. El diagnóstico basal no mostró capacidad predictiva distinguible del azar: AUC con validación cruzada 0,5341, *p* = 0,2195 de permutación. | Falta soporte sintético puro; no detectar selección observada no vuelve aleatorio el calendario y la cercanía entre redes admite interferencia. |
| SAE | La entrada en 2018 cambia la concentración en 1.º y 7.º básico frente a grados diferidos entre cuatro regiones tratadas y diez de control. | Ponderación igual por comuna-grado: IHH +0,0035 [−0,0104; +0,0174]; log del número efectivo −0,0042 [−0,0265; +0,0181]. Ponderación igual por región histórica: prueba principal de permutación exacta de Fisher (1.001 asignaciones) *p* = 0,7133 en IHH (+0,0053) y *p* = 0,6703 en log del número efectivo (−0,0142); como diagnóstico secundario, IC WCB [−0,0160; +0,0267] y [−0,0580; +0,0292]. | Solo hay cuatro regiones tratadas (lo que vuelve poco fiable al WCB; MacKinnon y Webb 2017[^mackinnonwebb2017]) y los placebos previos fallan bajo la ponderación regional alternativa. |
{: .table--compact .table--scroll}

Estos resultados no permiten concluir que los SLEP y el SAE no tuvieron efectos (ver también el [*Informe Anual 2025* del Consejo Evaluador, pp. 35–36](https://educacionpublica.gob.cl/wp-content/uploads/2026/03/Informe-Anual-2025-Consejo-Evaluador-del-Sistema-de-Educacion-Publica.pdf#page=35), el estimador de {% include gloss-term.html term="diferencias en diferencias sintéticas (Synthetic DiD)" def="Método que combina ponderaciones de unidades y de años previos para construir un territorio de comparación más parecido antes del cambio de política." example="En los SLEP busca imitar la trayectoria previa de matrícula pública combinando territorios aún no traspasados antes de comparar la evolución posterior." %} de Arkhangelsky et al. 2021[^arkhangelsky2021] y el *wild cluster bootstrap* de Webb 2023[^webb2023] en el anexo). Con solo cuatro regiones tratadas en SAE —donde la permutación exacta de Fisher manda sobre el WCB— y sin soporte convexo en SLEP, los resultados son diagnósticos del diseño, no impactos.
{: .text-justify}

## Qué puede usar la política pública

<span id="claim-policy-use"></span>La evidencia de esta entrega no demuestra que un modelo de gestión supere a otro, pero sí derrumba una suposición cómoda: **esperar que el recambio escolar corrija solo la oferta carece de sustento empírico** cuando las escuelas se vacían años antes, las sustituciones cercanas son escasas (38 de 330), los traslados observados priorizan cercanía sin subir de puntaje y la población escolar proyectada se reducirá en 55,7 % al 2050. Ante esos riesgos observables, planificar capacidad y continuidad territorial es una exigencia prudencial, no un resultado ya probado. Por eso este análisis sirve como **apoyo a la decisión**, no como una regla para cerrar, fusionar, abrir u ordenar escuelas en un ranking. La secuencia prudente es **observación → diagnóstico → decisión**. Una baja de matrícula o la cercanía de otra escuela justifican un diagnóstico; no bastan para decidir un cierre. Primero hay que validar el evento (distinguir cierre real de anexo, fusión o cambio de RBD), luego diagnosticar la trayectoria con demografía y capacidad, comprobar vacantes reales y tiempos de viaje antes de reorganizar una red, y solo después evaluar resultados con seguimiento estudiantil y un contrafactual creíble.
{: .text-justify}

En el plano institucional, un SLEP planifica y gestiona **su propia red**, no los establecimientos de otros sostenedores ([Ley 21.040, art. 18, letras c y t](https://www.bcn.cl/leychile/navegar?idNorma=1111237); [Plan Anual Local 2026](https://dep.gob.cl/pal-2026/)). Nada de ello entrega autoridad sobre otros sostenedores ni demuestra la superioridad de una modalidad de gestión. La [Ley 20.529, artículos 10, 12 y 31](https://www.bcn.cl/leychile/navegar?idNorma=1028635) regula la evaluación de desempeño de la Agencia de Calidad y la pérdida del reconocimiento oficial tras cuatro años en Desempeño Insuficiente (con suspensiones y reglas transitorias en la ordenación tras 2020); ninguna señal descriptiva aquí acredita ese procedimiento ni constituye una orden de cierre. Dos riesgos rigen la gestión: un falso positivo declararía inviable una escuela que asegura acceso local; un falso negativo omitiría una transición riesgosa que rezague a territorios o estudiantes. IVE-SINAE describe composición escolar agregada; no identifica pobreza individual ni decide dónde intervenir. La teoría de cambio enlaza insumos —eventos válidos, demografía, vacantes reales y dotación— con continuidad, asistencia y aprendizaje: **este post propone evaluar esa cadena; no acredita que funcione**.
{: .text-justify}

## Cierre: evaluar la transición, no asumir que el mercado corrige solo

Extender la tesis hasta 2026 deja dos resultados y una pregunta abierta. Primero, depurar los registros cambia el objeto de estudio: "cierre" mezclaba escuelas vacías, anexos y absorciones en bloque (900 → 330 → 296), y "renovación" confundía cercanía con destino (38 cierres con apertura compatible). Segundo, aunque los registros no prueban efecto cero —las comparaciones de SIMCE tienen un MDE cercano a ~0,18–0,23 DE y ni SLEP ni SAE ofrecen experimentos naturales limpios—, **tampoco entregan argumentos a favor de una mejora automática por recambio**: domina el vaciamiento previo y, en los 101 cierres con destinos observables, los estudiantes se mueven cerca sin migrar hacia mayor SIMCE. <span id="claim-open-question"></span>La rotación administrativa existe; lo decisivo es averiguar quién conserva continuidad y quién paga la transición.
{: .text-justify}

{% assign part_five_post = site.posts | where: 'ref', 'vaciamiento-escolar-reconversion-cuidados' | where: 'lang', 'es' | first %}Para responder esa pregunta con trayectorias individuales —y no solo a nivel de escuela o comuna— la serie continúa con la [parte III]({{ '/datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/' | relative_url }}) (avance de curso y ausencias prolongadas de matrícula hasta 2026), la [parte IV]({{ '/datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/' | relative_url }}) (acceso y persistencia en educación superior) y {% if part_five_post %}la [parte V]({{ part_five_post.url | relative_url }}){% else %}la parte V (próximamente){% endif %} (tamizaje del vaciamiento escolar público actual y opciones de reconversión hacia cuidados).
{: .text-justify}

*Nota de revisión (2026-12-13):* edición revisada con Matrícula Oficial 2026, estudio de eventos y [anexo metodológico II]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/anexo-metodologico/' | relative_url }}); trabajo de autoría propia sin financiamiento ni patrocinio institucional (el episodio de audio en el encabezado refleja la edición del 2026-10-17).
{: .text-justify}

---

## Referencias

[^arkhangelsky2021]: Arkhangelsky, Dmitry, Susan Athey, David A. Hirshberg, Guido W. Imbens y Stefan Wager. 2021. "[Synthetic Difference-in-Differences](https://arxiv.org/pdf/1812.09970)". *American Economic Review* 111 (12): 4088–4118. [DOI](https://doi.org/10.1257/aer.20190159) · [Scholar](https://scholar.google.com/scholar_lookup?title=Synthetic+Difference-in-Differences&doi=10.1257%2Faer.20190159)

[^borusyak2024]: Borusyak, Kirill, Xavier Jaravel y Jann Spiess. 2024. "[Revisiting Event-Study Designs: Robust and Efficient Estimation](https://doi.org/10.1093/restud/rdae007)". *Review of Economic Studies* 91 (6): 3253–3285. [Scholar](https://scholar.google.com/scholar_lookup?title=Revisiting+Event-Study+Designs%3A+Robust+and+Efficient+Estimation&doi=10.1093%2Frestud%2Frdae007)

[^chay2005]: Chay, Kenneth Y., Patrick J. McEwan y Miguel Urquiola. 2005. "[The central role of noise in evaluating interventions that use test scores to rank schools](http://papers.nber.org/papers/w10118.pdf)". *American Economic Review* 95 (4): 1237–1258. [DOI](https://doi.org/10.1257/0002828054825529) · [Scholar](https://scholar.google.com/scholar_lookup?title=The+Central+Role+of+Noise+in+Evaluating+Interventions+That+Use+Test+Scores+to+Rank+Schools&doi=10.1257%2F0002828054825529)

[^elacqua2012]: Elacqua, Gregory, Matías Martínez, Humberto Santos y Daniela R. Urbina. 2012. "[School closures in Chile: Access to quality alternatives in a school choice system](http://www.scielo.cl/pdf/ede/v39n2/art05.pdf)". *Estudios de Economía* 39 (2): 179–202. [DOI](https://doi.org/10.4067/S0718-52862012000200005) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closures+in+Chile%3A+Access+to+quality+alternatives+in+a+school+choice+system&doi=10.4067%2FS0718-52862012000200005)

[^grau2018]: Grau, Nicolás, Daniel Hojman y Alejandra Mizala. 2018. "[School closure and educational attainment: Evidence from a market-based system](http://www.econ.uchile.cl/uploads/publicacion/b5a96b0864935586496a4959e10220c588993d2b.pdf)". *Economics of Education Review* 65: 1–17. [DOI](https://doi.org/10.1016/j.econedurev.2018.05.003) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closure+and+educational+attainment%3A+Evidence+from+a+market-based+system&doi=10.1016%2Fj.econedurev.2018.05.003)

[^hsieh2006]: Hsieh, Chang-Tai, y Miguel Urquiola. 2006. "[The effects of generalized school choice on achievement and stratification: Evidence from Chile's voucher program](https://doi.org/10.1016/j.jpubeco.2005.11.002)". *Journal of Public Economics* 90 (8–9): 1477–1503. [Scholar](https://scholar.google.com/scholar_lookup?title=The+effects+of+generalized+school+choice+on+achievement+and+stratification%3A+Evidence+from+Chile%27s+voucher+program&doi=10.1016%2Fj.jpubeco.2005.11.002)

[^iocco2024]: Iocco, Marco P. 2024. "[Impact of planned school closures on academic performance: Evidence from Chile](https://doi.org/10.2139/ssrn.4808834)". Manuscrito inédito, *SSRN*. [Scholar](https://scholar.google.com/scholar_lookup?title=Impact+of+Planned+School+Closures+on+Academic+Performance%3A+Evidence+from+Chile&doi=10.2139%2Fssrn.4808834)

[^mackinnonwebb2017]: MacKinnon, James G., y Matthew D. Webb. 2017. "[Wild bootstrap inference for wildly different cluster sizes](https://doi.org/10.1002/jae.2508)". *Journal of Applied Econometrics* 32 (2): 233–254. [Scholar](https://scholar.google.com/scholar_lookup?title=Wild+Bootstrap+Inference+for+Wildly+Different+Cluster+Sizes&doi=10.1002%2Fjae.2508)

[^mcfadden1974]: McFadden, Daniel. 1974. "[Conditional logit analysis of qualitative choice behavior](https://eml.berkeley.edu/reprints/mcfadden/zarembka.pdf)". En *Frontiers in Econometrics*, editado por Paul Zarembka, 105–142. Nueva York: Academic Press.

[^morris1983]: Morris, Carl N. 1983. "[Parametric empirical Bayes inference: Theory and applications](https://doi.org/10.1080/01621459.1983.10477920)". *Journal of the American Statistical Association* 78 (381): 47–55. [Scholar](https://scholar.google.com/scholar_lookup?title=Parametric+Empirical+Bayes+Inference%3A+Theory+and+Applications&doi=10.1080%2F01621459.1983.10477920)

[^paredes2018]: Paredes, Ricardo D., y María Paz Fresard. 2018. "[Voucher y cierre de escuelas en Chile](https://estudiospublicos.cl/index.php/cep/article/download/62/68)". *Estudios Públicos* 151: 7–38. [DOI](https://doi.org/10.38178/cep.vi151.62) · [Scholar](https://scholar.google.com/scholar_lookup?title=Voucher+y+cierre+de+escuelas+en+Chile&doi=10.38178%2Fcep.vi151.62)

[^quinterofragozo2023]: Quintero-Fragozo, Cindy, Yessenia Cortés y Mauricio Sarrias. 2023. "[Effects of spatial competition on public educational efficiency: An analysis for the Chilean Metropolitan Region](https://doi.org/10.1080/02680939.2021.1966102)". *Journal of Education Policy* 38 (1): 115–140. [Scholar](https://scholar.google.com/scholar_lookup?title=Effects+of+spatial+competition+on+public+educational+efficiency%3A+an+analysis+for+the+Chilean+Metropolitan+Region&doi=10.1080%2F02680939.2021.1966102)

[^rambachan2023]: Rambachan, Ashesh, y Jonathan Roth. 2023. "[A More Credible Approach to Parallel Trends](https://doi.org/10.1093/restud/rdad018)". *Review of Economic Studies* 90 (5): 2555–2591. [Scholar](https://scholar.google.com/scholar_lookup?title=A+More+Credible+Approach+to+Parallel+Trends&doi=10.1093%2Frestud%2Frdad018)

[^sunabraham2021]: Sun, Liyang, y Sarah Abraham. 2021. "[Estimating dynamic treatment effects in event studies with heterogeneous treatment effects](https://doi.org/10.1016/j.jeconom.2020.09.006)". *Journal of Econometrics* 225 (2): 175–199. [Scholar](https://scholar.google.com/scholar_lookup?title=Estimating+dynamic+treatment+effects+in+event+studies+with+heterogeneous+treatment+effects&doi=10.1016%2Fj.jeconom.2020.09.006)

[^taghizadeh2020]: Taghizadeh, Jonas L. 2020. "[Effects of school closures on displaced students and future cohorts](https://doi.org/10.1016/j.labeco.2020.101910)". *Labour Economics* 67: 101910. [Scholar](https://scholar.google.com/scholar_lookup?title=Effects+of+school+closures+on+displaced+students+and+future+cohorts&doi=10.1016%2Fj.labeco.2020.101910)

[^webb2023]: Webb, Matthew D. 2023. "[Reworking wild bootstrap-based inference for clustered errors](https://doi.org/10.1111/caje.12661)". *Canadian Journal of Economics* 56 (3): 839–858. [Scholar](https://scholar.google.com/scholar_lookup?title=Reworking+wild+bootstrap%E2%80%90based+inference+for+clustered+errors&doi=10.1111%2Fcaje.12661)
