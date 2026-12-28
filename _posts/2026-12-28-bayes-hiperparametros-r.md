---
layout: single
classes: [post3-evidence]
title: "Hiperparámetros con Bayes en 3 cucharadas (II): qué pasa al correr cinco afinadores en R"
subtitle: "Cinco estrategias de búsqueda, 10 semillas cada una, 12.500 ajustes de LightGBM sobre 91.578 hogares del RSH, un holdout reservado y una segunda ola seis meses después"
date: 2026-12-28 10:00:00 -0300
last_modified_at: 2026-12-28 10:00:00 -0300
categories: [mlops, hpo, r]
tags: [rstats, tidymodels, mlr3mbo, optimizacion-bayesiana, hiperparametros, lightgbm, proxy-means-test, rsh, chile, reproducibilidad]
description: "Carrera replicada en R: optimización bayesiana frente a búsqueda aleatoria, hipercubo latino, recocido y mlr3mbo sobre la muestra pública del RSH en Chile."
excerpt: "Puse a prueba mi propia premisa en R: 5 estrategias, 10 semillas y 12.500 ajustes de LightGBM sobre el Registro Social de Hogares, validados fuera de muestra y seis meses después."
author: clabra
lang: es
ref: bayes-hiperparametros-r
permalink: /mlops/bayes-hiperparametros-r/
toc: true
toc_sticky: true
math: false
comments: true
author_profile: true
published: true
entorno: "EndeavourOS (Arch) · Intel Core i7-8550U (4C/8T) · 23 GiB RAM · R 4.5.3 en entorno conda (tune 2.1.0, GauPro 0.2.18, finetune, bonsai + LightGBM 4.7.0, mlr3mbo 0.3.3)"
repo: https://github.com/tatanlabra/3cucharadas/tree/main/research/bayes-hpo-r
en_abstract: >
  A replicated hyperparameter-tuning benchmark in R (tidymodels and mlr3mbo) on 91,578 households from
  Chile's public Social Registry of Households (RSH), comparing Bayesian optimisation (GP+EI and RF+EI),
  random search, Latin hypercube sampling, and simulated annealing against linear proxy-means-test baselines
  on a held-out December 2025 split and an out-of-time wave six months later.
visual_id: bayes-hiperparametros-r
table_contract: explicit-v1
header:
  overlay_image: /assets/images/heroes-v2/bayes-hiperparametros-r/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/bayes-hiperparametros-r/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser: /assets/images/heroes-v2/bayes-hiperparametros-r/teaser-1280x720.webp
  teaser_mobile: /assets/images/heroes-v2/bayes-hiperparametros-r/teaser-mobile-640x360.webp
  og_image: /assets/images/heroes-v2/bayes-hiperparametros-r/og-1200x630.webp
  og_image_alt: "Superficie topográfica del proceso gaussiano (GauPro Matérn 3/2) sobre la tasa de aprendizaje y la profundidad de árboles en LightGBM, con la trayectoria de 30 evaluaciones de optimización bayesiana en tonos cian, violeta y rosa sobre azul marino oscuro."
ai_disclosure:
  level: some_ai
  components:
    text: assisted
    hero: human
distribution:
  social: false
  republish: []
  skip_reason: "Candidata local: la difusión se habilita tras la revisión editorial humana y el commit canónico."
---

{% include post-takeaway.html
  lang="es"
  gloss_hint=true
  lead="Puse a prueba mi propia convicción —que la optimización bayesiana afina modelos de forma más robusta que buscar al azar— usando la muestra pública del Registro Social de Hogares (RSH) de Chile. En R corrí cinco estrategias durante 12.500 ajustes de LightGBM, evalué sus ganadores fuera de muestra y seis meses después, y abrí el mejor modelo con TreeSHAP exacto y LIME. Cambiar de econometría lineal a árboles impulsados mejora mucho el ordenamiento (+0,031 a +0,033 puntos de tau-b en diciembre, unos 13 a 17 hogares del tramo 40 menos omitidos por cada 1.000), mientras que entre afinadores (*hyperparameter tuners*) Bayes logra una ventaja diminuta en validación cruzada (0,005 a 0,007 puntos de error) que no produce un ganador consistente entre las 10 semillas fuera de muestra."
  c1="**La base y la ecuación:** presento la muestra pública del RSH en BIDAT (módulos de ocupación, educación, cuidados y vivienda), fijo la ecuación de *proxy means test* y muestro por qué una sola bandera administrativa pesa +0,041 puntos de tau-b."
  c2="**La carrera en R:** 5 estrategias × 10 semillas × 50 pruebas × 5 folds (2.500 evaluaciones válidas, 12.500 ajustes). Bayes metió 67,0 % de sus intentos en la zona buena frente a 18,3 % sin adaptación, pero esa meseta es tan ancha que todos llegan rápido."
  c3="**Tribunal y caja de cristal:** fuera de muestra ningún par con Bayes se separa entre las 10 semillas (Wilcoxon p ≥ 0,10). Al abrir el mejor modelo con TreeSHAP y LIME, trabajo y capital humano (48,9 %) más demografía y cuidados (33,9 %) dominan la señal, y dos hogares reales revelan por qué el PMT acierta o excluye."
%}

Imagina que preparas un caldo caro y solo tienes presupuesto para probar 50 combinaciones de sal, fuego, tiempo y especias. Si armas una tabla completa con todas las combinaciones posibles (una **grilla factorial completa**), el presupuesto se agota antes de empezar. Si lanzas combinaciones al azar (una **búsqueda aleatoria**), cubres rápido el terreno pero olvidas lo que acaba de salir mal. La {% include gloss-term.html lang="es" term="optimización bayesiana" def="Estrategia secuencial que usa las pruebas ya hechas para construir un mapa probabilístico del error y decidir qué combinación conviene probar a continuación." example="Tras probar 10 combinaciones, estima en qué zona el error sería menor y en qué zona todavía tiene mucha duda antes de entrenar el siguiente modelo." %} propone una salida más ordenada: después de cada prueba dibuja un mapa mental de dónde cree que está el mejor resultado y dónde todavía está a ciegas, y usa ese mapa para elegir el intento siguiente.
{: .text-justify}

En junio publiqué la [primera entrega sobre hiperparámetros con Bayes]({{ "/mlops/bayes-hiperparametros/" | relative_url }}) en Python y prometí una segunda parte sobre datos reales. Aquí está esa segunda parte, reescrita por completo en R con {% include gloss-term.html lang="es" term="tidymodels" def="Conjunto de paquetes de R que comparten una misma sintaxis para preprocesar datos, especificar modelos, remuestrear, afinar hiperparámetros y calcular métricas." example="Con tune_bayes() puedo correr optimización bayesiana sobre cualquier modelo casi igual que una grilla común." %} (tune 2.1.0, finetune, bonsai y LightGBM) y con mlr3mbo como contraste independiente. Partí convencido de que afinar modelos con Bayes era, por diseño, más robusto que buscar al azar o repartir puntos en un rango. Al someter esa premisa a cinco hipótesis explícitas —con resguardos estrictos de validación cruzada y sin folds caídos[^nota-resguardo]—, los datos me obligaron a matizarla a fondo. Y al abrir después el modelo ganador con herramientas de interpretabilidad, apareció algo todavía más útil que la carrera de {% include gloss-term.html lang="es" term="afinadores (hyperparameter tuners)" def="Algoritmos de búsqueda automática que prueban combinaciones de hiperparámetros —las perillas externas que gobiernan cómo aprende un modelo, como la velocidad de aprendizaje o la profundidad de cada árbol— para encontrar la configuración con menor error en validación." example="En este experimento comparo cinco afinadores: búsqueda aleatoria, hipercubo latino, optimización bayesiana con proceso gaussiano, recocido simulado y optimización bayesiana con bosque." %}: una radiografía concreta de cuánto permite explorar hoy la muestra pública del Registro Social de Hogares de Chile. Como el resultado depende de la geometría de cada problema, te dejo desde ya la invitación abierta a **replicar esta prueba en tus propios casos de uso** para sumar evidencia sobre cuándo paga realmente optimizar con Bayes.
{: .text-justify}

Todo el código, el entorno reproducible en conda y los checksums SHA-256 de las bases públicas viven en el [repositorio del proyecto](https://github.com/tatanlabra/3cucharadas/tree/main/research/bayes-hpo-r).
{: .text-justify}

---

## Cucharada 1: la muestra pública del RSH y la ecuación que estimo

Antes de elegir un algoritmo de búsqueda hay que conocer a fondo la base y responder una pregunta sustantiva: **¿qué relación económica y de política pública trato de estimar?** Si la ecuación está mal planteada o esconde una circularidad, el afinador más ingenioso solo aprende más rápido a explotar un atajo.
{: .text-justify}

### Qué trae la muestra estadística del Registro Social de Hogares en BIDAT

Para quienes leen desde fuera de Chile —o para quienes trabajan con datos sociales y todavía no la han abierto—, el **Registro Social de Hogares (RSH)** es la columna vertebral administrativa con la que el Estado chileno caracteriza socioeconómicamente a millones de hogares para focalizar transferencias, subsidios y apoyos sociales. A través del portal abierto [BIDAT](https://bidat.gob.cl/), el Ministerio de Desarrollo Social y Familia publica periódicamente una **muestra estadística estratificada del 1 %** de los hogares del registro bajo licencia libre CC BY: aquí uso la [muestra de diciembre de 2025](https://bidat.gob.cl/details/ficha/dataset/registro-social-de-hogares-muestra-diciembre-2025) (171.032 personas agrupadas en 91.578 hogares, junto a su [diccionario oficial actualizado](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/df71a718-d849-4c2b-8cb5-c69585b44a58/resource/bd0c4817-8fd3-43be-9d9e-388c7be99bda/download/diccionario_rsh_muestra_actualizada.csv)) y la [muestra de junio de 2026](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/f78246ba-c9ae-42a7-b4c0-94c36b41738e) (170.842 personas en 91.782 hogares[^mdsf2026]). Cada fila corresponde a una persona con un identificador ficticio individual y otro de grupo familiar, de modo que cualquier investigador puede reconstruir en segundos la composición exacta de cada hogar y estudiar dinámicas intrafamiliares sin exponer identidades.
{: .text-justify}

Lo más valioso de esta muestra pública es que conserva **variables seleccionadas de varios módulos clave del formulario real del RSH**, convirtiéndola en un laboratorio abierto de primera línea para política pública y econometría aplicada. Incluye variables de **ocupación y educación** (situación laboral de cada persona, años de escolaridad de 0 a 21, nivel educativo alcanzado y asistencia escolar), un indicador agregado de **cuidados, discapacidad y dependencia** (presencia de discapacidad, dependencia o necesidades educativas especiales, que al cruzarse con niños pequeños, adultos mayores y empleo permite estudiar cargas de cuidado dentro del hogar), variables clave de **vivienda y servicios básicos** (tipo de vivienda —casa, departamento, pieza dentro de una vivienda o vivienda precaria—, tenencia del sitio y de la vivienda, condición de principal ocupante, dormitorios ocupados, fuente y distribución de agua y sistema de baño), además de demografía básica (edad en ocho tramos, sexo, parentesco, nacionalidad y pertenencia a pueblos originarios) y territorio (las 16 regiones y zona urbana o no urbana). Por resguardo de privacidad, la muestra omite direcciones y montos de ingreso, pero entrega el tramo oficial de {% include gloss-term.html lang="es" term="Calificación Socioeconómica (CSE)" def="Tramo oficial que usa el Estado de Chile para focalizar beneficios sociales: va desde el tramo 40 (mayor vulnerabilidad relativa) hasta el tramo 100 (menores carencias), calculado a partir de ingresos administrativos y autorreportados, necesidades del hogar y evaluación de medios." example="Un hogar en el tramo 40 pertenece al grupo de mayor vulnerabilidad según la calibración nacional y califica para la mayoría de las transferencias." %}, numerados del 40 al 100 (40, 50, 60, 70, 80, 90 y 100).
{: .text-justify}

### La forma funcional: de la regla oficial del Estado a un *proxy means test*

La metodología oficial del Ministerio (MDSF 2024[^mdsf2024]) construye el tramo mediante una regla explícita: suma los ingresos laborales, de pensiones y de capital de los adultos del hogar (con reglas específicas y excepciones administrativas), divide ese total por un índice de necesidades (que crece con el tamaño del hogar y con factores como edad, discapacidad o dependencia) y asigna un tramo inicial, sobre el cual aplica una **evaluación de medios** (vehículos, bienes raíces, cotizaciones de salud o colegiaturas de alto valor) que puede fijar pisos superiores o ubicar directamente en el tramo 100 cuando concurren dos o más medios de muy alto valor. Intentar reconstruir ese ordenamiento mirando únicamente características observables del hogar —sin ver el ingreso— tiene un nombre clásico en economía del desarrollo y políticas sociales: es un {% include gloss-term.html lang="es" term="proxy means test (PMT)" def="Método estadístico de focalización que estima el bienestar o ingreso de un hogar a partir de características fáciles de observar (vivienda, escolaridad, bienes, demografía) cuando el ingreso real no se observa o es difícil de verificar." example="En programas de transferencias en América Latina y África se usa una regresión sobre activos y vivienda para ordenar hogares cuando falta el ingreso formal." %}.
{: .text-justify}

<div class="editorial-equation">
  <p><strong>Forma funcional conceptual y especificación a estimar (nivel hogar <em>h</em>):</strong></p>
  <p class="editorial-equation__formula">Regla oficial observada por el Estado: &nbsp; CSE<sub>h</sub> = T( Ingreso<sub>h</sub> / Necesidades<sub>h</sub> ; Medios<sub>h</sub> )</p>
  <p class="editorial-equation__formula">Ecuación PMT estimada sin ingreso: &nbsp; y<sub>h</sub> = f( D<sub>h</sub> , E<sub>h</sub> , V<sub>h</sub> , T<sub>h</sub> ) + ε<sub>h</sub></p>
  <ul>
    <li><strong>Objetivo (y<sub>h</sub>):</strong> punto medio porcentual del tramo CSE (20, 45, 55, 65, 75, 85 y 95), evaluado fuera de muestra por ordenamiento (tau-b) y omisión en el tramo 40.</li>
    <li><strong>Cuatro bloques observables de política pública (34 atributos, sin Medios<sub>h</sub>):</strong> demografía, género y cuidados/dependencia (<strong>D<sub>h</sub></strong>, 15 atributos), trabajo y capital humano (<strong>E<sub>h</sub></strong>, 8 atributos), vivienda y servicios básicos (<strong>V<sub>h</sub></strong>, 9 atributos) y territorio (<strong>T<sub>h</sub></strong>, 2 atributos).</li>
    <li><strong>Tres especificaciones en competencia para f(·):</strong> una recta aditiva econométrica —<strong>ŷ<sub>h</sub> = β<sub>0</sub> + β<sub>D</sub>′D<sub>h</sub> + β<sub>E</sub>′E<sub>h</sub> + β<sub>V</sub>′V<sub>h</sub> + β<sub>T</sub>′T<sub>h</sub></strong> (OLS y <em>elastic net</em>, con efectos marginales constantes)—, un <strong>logit ordenado</strong> que modela los <em>log-odds</em> acumulados de los siete tramos con efectos no lineales sobre las probabilidades (convertidas luego a percentil esperado), y un ensamble de árboles impulsados —<strong>ŷ<sub>h</sub> = φ<sub>0</sub> + Σ<sub>m=1..500</sub> η · g<sub>m</sub>(D<sub>h</sub>, E<sub>h</sub>, V<sub>h</sub>, T<sub>h</sub>)</strong>—, que aprende umbrales no lineales e interacciones automáticas reguladas por sus hiperparámetros (como la velocidad de aprendizaje <strong>η</strong> y la profundidad de cada árbol <strong>g<sub>m</sub></strong>).</li>
    <li><strong>Sentido de política pública del residuo (ε<sub>h</sub>):</strong> mezcla todo lo que la ecuación observable no logra capturar —ingresos no observados, informalidad, choques recientes, factores omitidos, especificación imperfecta y posibles errores de medición—. Ningún PMT elimina ε<sub>h</sub>, y de ahí brota la omisión de hogares clasificados en el tramo 40 bajo cobertura fija que mediré en la Cucharada 3 (nota: la elegibilidad efectiva varía según cada programa social).</li>
  </ul>
</div>

Plantear la ecuación así hace que el ejercicio tenga sentido económico y no solo estadístico. Primero, conecta directamente con décadas de literatura sobre focalización mediante variables proxy (Grosh y Baker 1995[^grosh1995]), sus errores conocidos de exclusión (Brown, Ravallion y van de Walle 2018[^brown2018]) y el debate sobre cuánto aporta pasar de modelos lineales a aprendizaje automático validado fuera de muestra (McBride y Nichols 2018[^mcbride2018]). Segundo, dialoga con la historia institucional de Chile, que dejó un instrumento basado en capacidad estimada de generar ingresos —la Ficha de Protección Social— precisamente al transitar al RSH en enero de 2016 (Gobierno de Chile 2015[^gobcl2015]). Tercero, traza desde el primer minuto el límite epistémico: **esta ecuación no identifica efectos causales ni mide "vulnerabilidad verdadera"**; estima cuánto del ordenamiento oficial por ingresos queda reflejado en la estructura laboral, educativa, de cuidados y habitacional del hogar.
{: .text-justify}

Dos detalles prácticos ayudan a leer todas las cifras que siguen. El tramo 40 concentra al **50,9 %** de los hogares de diciembre de 2025 (y al 53,4 % en junio de 2026), porque "40 %" refleja una calibración nacional y no un corte interno del registro, donde los hogares de menores ingresos están sobrerrepresentados. Además, entrené los modelos minimizando un error continuo y suave —la {% include gloss-term.html lang="es" term="raíz del error cuadrático medio (RMSE)" def="Promedio de qué tan lejos quedan las predicciones del valor real, penalizando más los errores grandes; aquí se mide en puntos de percentil del tramo." example="Un RMSE de 21 puntos significa que el error típico al estimar el percentil del hogar ronda esa magnitud." %} sobre el punto medio del tramo—, pero juzgué el resultado con tres indicadores cercanos a una decisión de focalización: la {% include gloss-term.html lang="es" term="tau-b de Kendall" def="Medida de concordancia de rangos entre -1 y 1: indica qué tan bien un modelo ordena pares de hogares respecto de su tramo real (1 es orden perfecto y 0 indica ausencia de concordancia neta)." example="Una tau-b de 0,49 significa que los pares ordenados correctamente superan ampliamente a los invertidos." %}, el área bajo la curva ROC (AUC) para identificar al tramo 40 y un indicador diagnóstico en hogares reales: **cuántos hogares oficialmente clasificados en el tramo 40, de cada 1.000, quedan fuera** al seleccionar exactamente el mismo cupo total que existe en ese tramo (cobertura fija; la elegibilidad efectiva depende de cada beneficio).
{: .text-justify}

```r
# Una fila por hogar (FOLIOF): tramo y vivienda son constantes dentro de cada hogar
h <- p[, .(
  tramo = first(TRAMO_CSE), n_pers = .N,
  n_working = sum(TRABAJO == 1), n_disab = sum(DISC_DEP_NEE == 1),
  school_max = max(ESCOLARIDAD, na.rm = TRUE),
  school_head = ESCOLARIDAD[PARENTESCOID == 1][1],
  dwelling_type = first(TIPOVIVIENDA), sanitation = first(SISTEMABANO),
  bedrooms = first(DORMITORIOSOCUPADOS), region = first(C_REGION)
  # ... 34 atributos observables (64 predictores tras dummies y agrupación < 0,1 %)
), by = FOLIOF]
h[, percentile_mid := c(`40` = 20, `50` = 45, `60` = 55, `70` = 65,
                        `80` = 75, `90` = 85, `100` = 95)[as.character(tramo)]]
```

### La regla administrativa que saqué de la ecuación antes de tocar una sola perilla

La muestra pública incluye una columna binaria que marca si el hogar posee al menos un activo de alto o muy alto valor (`MEDIOS_ACTIVOS`, el componente `Medios_h` de la fórmula oficial). Al cruzarla por tramo apareció una pista imposible de ignorar: su promedio es **exactamente 0,000 en los tramos 40 y 60**, y positivo en los tramos 50, 70, 80, 90 y 100 (incluidos 136 hogares del tramo 100 en diciembre), tal como produce la evaluación oficial de medios al fijar pisos superiores o ubicar directamente en el tramo 100 cuando concurren dos o más medios de muy alto valor (MDSF 2024[^mdsf2024]). Aunque esa marca existe en el trámite real, meterla dentro de la ecuación PMT introduce directamente una pieza mecánica de la regla objetivo en los predictores. La retiré de todos los modelos principales y la dejé aparte como diagnóstico.
{: .text-justify}

{: .table-caption}
**Tabla 1** — Incluir la bandera de activos de alto valor sube el ordenamiento mucho más que cualquier afinador (examen de diciembre de 2025, 18.319 hogares)

| Modelo | Sin bandera de activos (tau-b) | Con bandera de activos (tau-b) | Salto por la regla | Elegibles fuera por cada 1.000 |
| --- | ---: | ---: | ---: | ---: |
| Regresión lineal (OLS PMT) | 0,459 | 0,500 | +0,041 | baja de 256 a 234 |
| LightGBM por defecto (100 árboles) | 0,490 | 0,533 | +0,043 | baja de 240 a 220 |
{: .table--compact .table--scroll}

En diciembre de 2025, afinar los hiperparámetros de LightGBM agrega apenas entre 0,002 y 0,005 puntos de tau-b (y en junio de 2026 hasta cerca de 0,012 frente a un modelo sin afinar de 500 árboles). **Una sola columna ligada a la regla oficial pesa entre cuatro y diez veces más que toda la búsqueda de hiperparámetros.**
{: .text-justify}

{% include meme.html image_path="/assets/images/bayes-hiperparametros-r/xkcd-1838-machine-learning-742x877.png" ancho="742" alto="877" ancho_visible="371" alt="Viñeta de xkcd. Una persona pregunta: \"¿Este es tu sistema de aprendizaje automático?\". Otra, de pie con un remo sobre una pila de símbolos matemáticos, responde: \"Sí. Viertes los datos en esta gran pila de álgebra lineal y recoges las respuestas al otro lado\". \"¿Y si las respuestas están mal?\". \"Revuelve la pila hasta que empiecen a verse bien\"." caption="Afinar es revolver la pila; ningún remo avisa que la ecuación tiene un atajo." obra="Machine Learning" credito="xkcd n.º 1838, de Randall Munroe" fuente="https://xkcd.com/1838/" licencia="cc-by-nc-2.5" texto="Ningún optimizador advierte ese atajo: optimiza con el mismo entusiasmo una ecuación limpia y una circularidad." %}

### El punto de partida econométrico sin perillas

Dividí los 91.578 hogares de diciembre de 2025 en 80 % de entrenamiento (**73.259 hogares**) y 20 % de examen final (**18.319 hogares**), conservando la proporción exacta de los siete tramos del CSE. Dentro del 80 % fijé una única {% include gloss-term.html lang="es" term="validación cruzada de 5 folds" def="Procedimiento que parte los datos de entrenamiento en cinco bloques iguales: entrena cinco veces dejando un bloque fuera cada vez y promedia el error para evaluar cada configuración sin mirar el examen final." example="Cada una de las 50 configuraciones probadas en la carrera corresponde en realidad a cinco entrenamientos completos." %} compartida por todos los modelos y afinadores. Guardé además un segundo examen seis meses posterior: la muestra pública de **junio de 2026** (91.782 hogares; al ser anónima sin identificador longitudinal, la trato como una prueba fuera de tiempo con posible solapamiento parcial de hogares).
{: .text-justify}

Sobre esos datos estimé tres referencias econométricas: dos lineales aditivas —regresión lineal ordinaria (OLS PMT) y *elastic net* afinado en los mismos cinco folds sobre los 64 predictores normalizados— y un logit ordenado (62 predictores sin colinealidad exacta, al igual que OLS, convertido a percentil esperado). En estos datos, el *elastic net* eligió una penalización casi nula (0,0038) y empató a la regresión lineal hasta el tercer decimal (tau-b 0,4590 frente a 0,4589): con 73.259 hogares y 64 predictores, la regularización lineal prácticamente no alteró el ajuste. El paso lógico siguiente es liberar la forma funcional hacia árboles impulsados con interacciones —y poner a prueba cuánto importa cómo afino sus perillas.
{: .text-justify}

---

## Cucharada 2: cinco afinadores en la misma pista

### Cinco estrategias, un mismo presupuesto y diez repeticiones

Fijé LightGBM (Ke et al. 2017[^ke2017]) en 500 árboles y abrí seis hiperparámetros que gobiernan la forma funcional del ensamble: la **velocidad de aprendizaje** (el factor *η* que controla cuánto corrige cada árbol nuevo al anterior), la **profundidad máxima** de cada árbol (*g*<sub>m</sub>), el mínimo de hogares por hoja, la exigencia mínima para dividir una rama, la fracción de hogares muestreados por árbol y la cantidad de variables candidatas por corte (hasta el máximo uniforme de 64 verificable en los cinco folds). Cada estrategia recibió exactamente **50 intentos** —cada intento equivale a cinco ajustes en validación cruzada— y repetí toda la carrera **10 veces con distintas semillas** para separar patrones estables de golpes de suerte. En total sumaron **2.500 evaluaciones válidas** (2.395 combinaciones únicas, porque Bayes y {% include gloss-term.html lang="es" term="recocido simulado (simulated annealing)" def="Método iterativo de optimización inspirado en la metalurgia, donde un metal se calienta y se enfría lentamente para eliminar defectos y alcanzar un estado de mínima energía. Al inicio acepta saltos ocasionales hacia configuraciones peores para escapar de mínimos locales; al enfriarse, se concentra solo en mejoras." example="En finetune::tune_sim_anneal(), las primeras iteraciones aceptan vecinos arriesgados y las últimas refinan alrededor del mejor punto encontrado." %} parten desde los mismos 10 puntos iniciales de {% include gloss-term.html lang="es" term="hipercubo latino (Latin hypercube sampling, LHS)" def="Diseño de muestreo que reparte los puntos de una sola vez dividiendo cada hiperparámetro en intervalos iguales y asegurando que no queden zonas vacías ni puntos amontonados en una misma franja." example="Con 50 puntos en seis dimensiones, LHS cubre el rango completo de velocidad de aprendizaje de forma mucho más pareja que 50 sorteos independientes." %} en cada semilla) y 12.500 ajustes completos sin ningún fold caído.
{: .text-justify}

{: .table-caption}
**Tabla 2** — Los cinco competidores de la carrera (presupuesto fijo: 50 intentos × 5 folds por corrida)

| Estrategia | Cómo decide qué combinación probar | Implementación en R |
| --- | --- | --- |
| Búsqueda aleatoria | Sortea 50 combinaciones independientes dentro de los rangos definidos | `grid_random()` + `tune_grid()` |
| Hipercubo latino (LHS) | Reparte 50 puntos de una sola vez cubriendo de forma pareja cada dimensión | `grid_space_filling(type = "latin_hypercube")` |
| Optimización bayesiana (GP+EI) | Parte con 10 puntos LHS y propone 40 más guiada por un proceso gaussiano y mejora esperada | `tune::tune_bayes()` |
| Recocido simulado | Parte exactamente desde los mismos 10 puntos LHS y avanza con pasos locales controlados | `finetune::tune_sim_anneal()` |
| Optimización bayesiana con bosque (RF+EI) | Misma búsqueda secuencial bayesiana, usando un bosque aleatorio como mapa sustituto en vez de un proceso gaussiano | `mlr3mbo::bayesopt_ego` |
{: .table--compact .table--scroll}

Dejé fuera la grilla factorial completa de forma deliberada: con seis perillas, incluso probar apenas dos valores por cada una exige 64 combinaciones, más que todo mi presupuesto. Bergstra y Bengio (2012[^bergstra2012]) ya mostraron que el rival honesto de Bayes no es una grilla gigante, sino la búsqueda aleatoria al mismo costo. Sumé además mlr3mbo con un bosque aleatorio como sustituto para contrastar dos familias distintas de optimización bayesiana, no una sola implementación.
{: .text-justify}

Este fragmento muestra el núcleo de la carrera en tidymodels (la receta completa, los folds fijos y las compuertas de verificación están en el repositorio):
{: .text-justify}

```r
# Extracto de R/02_race.R (carga tidymodels, bonsai, rec, folds y MTRY_MAX desde R/00_setup.R)
spec <- boost_tree(trees = 500, learn_rate = tune(), tree_depth = tune(),
                   min_n = tune(), loss_reduction = tune(),
                   sample_size = tune(), mtry = tune()) |>
  set_engine("lightgbm", num_threads = 1, verbose = -1, seed = 1) |>
  set_mode("regression")
wf <- workflow(rec, spec)

params <- extract_parameter_set_dials(wf) |>
  update(learn_rate = learn_rate(c(-3, -0.5)), tree_depth = tree_depth(c(2L, 12L)),
         min_n = min_n(c(5L, 300L)), loss_reduction = loss_reduction(c(-6, 1)),
         sample_size = sample_prop(c(0.4, 1)), mtry = mtry(c(5L, MTRY_MAX)))

set.seed(seed)
lhs_10 <- grid_space_filling(params, size = 10, type = "latin_hypercube") |>
  mutate(across(c(tree_depth, min_n, mtry), ~ as.integer(round(.x)))) |>
  slice_sample(prop = 1)

init <- tune_grid(wf, folds, grid = lhs_10, metrics = metric_set(rmse))
bo <- tune_bayes(wf, folds, initial = init, iter = 40, param_info = params,
                 metrics = metric_set(rmse), objective = exp_improve(),
                 control = control_bayes(no_improve = Inf, seed = seed))
stopifnot(all(collect_metrics(bo)$n == 5L))  # compuerta dura: cero promedios parciales
```

Por debajo, la optimización bayesiana de tidymodels (tune 2.1.0, que reemplazó GPfit por GauPro[^nota-gaupro]) repite dos pasos en cada turno. Primero ajusta un {% include gloss-term.html lang="es" term="proceso gaussiano" def="Modelo sustituto probabilístico que estima no solo el error esperado en combinaciones todavía no probadas, sino cuánta incertidumbre existe en cada zona del mapa." example="Si ya probé velocidades 0,01 y 0,1, predice el error en 0,04 junto con una banda de duda." %} sobre los resultados ya medidos. Luego evalúa 5.000 combinaciones candidatas y elige la que maximiza la {% include gloss-term.html lang="es" term="mejora esperada (EI)" def="Regla de decisión que puntúa cada candidato combinando cuánto promete bajar el error actual y cuánta incertidumbre queda en esa zona." example="Una zona poco explorada con mucha duda puede ganarle a un punto conocido que solo promete bajar una milésima." %} (Jones, Schonlau y Welch 1998[^jones1998]; Kuhn y Silge 2022[^kuhn2022]). Si el mapa todavía es inestable con pocos puntos, el paquete salta temporalmente a una combinación alejada de todo lo ya probado para ganar información.
{: .text-justify}

### Qué ocurrió en la carrera: todos alcanzan el mismo piso antes del intento 15

<div class="editorial-guide">
  <p><strong>Qué observar en la Figura 1 (y su animación en modo cine):</strong></p>
  <ul>
    <li><strong>Las líneas solo bajan o se quedan planas:</strong> cada curva registra el <em>mejor</em> error encontrado hasta ese intento (mediana de 10 corridas). Más abajo es mejor.</li>
    <li><strong>La franja verde es una referencia descriptiva de cercanía:</strong> mide un error estándar individual de validación cruzada (0,061 puntos). Entrar ahí muestra qué tan cerca quedan todas las curvas del mejor piso observado.</li>
    <li><strong>Fíjate en el marcador de arriba a la derecha al reproducir la animación:</strong> en los primeros 10 intentos todas caen juntas dentro de la franja verde, y durante los 40 intentos siguientes la brecha entre la 1.ª y la 5.ª estrategia se achica hasta apenas <strong>0,007 puntos</strong>.</li>
  </ul>
</div>

{% include cinema-video.html
  id="fig1-race"
  lang="es"
  asset_dir="/assets/images/bayes-hiperparametros-r/"
  fig_base="fig1-race"
  video_base="anim-race"
  img_format="png"
  width="1200"
  height="720"
  alt="Gráfico de líneas del mejor error RMSE de validación cruzada de 5 folds encontrado tras cada una de las 50 evaluaciones para cinco estrategias de búsqueda con 10 semillas cada una; el mejor error acumulado disminuye o se mantiene constante a medida que avanzan las pruebas. Las cinco curvas medianas terminan en un margen de 0,007 puntos, dentro de la banda descriptiva de un error estándar individual de CV."
  video_title="Animación 1080p de la carrera de cinco afinadores del intento 1 al 50 con marcador en vivo: las cinco medianas entran rápido en la franja de empate y cierran separadas por solo 0,007 puntos."
  caption="<strong>Figura 1.</strong> Mejor error RMSE de validación cruzada hallado hasta cada evaluación (menor es mejor; eje vertical acotado en 21,28). Las líneas gruesas muestran la mediana en 10 semillas y las finas cada semilla individual. La banda sombreada marca un error estándar individual de CV (0,061) sobre la mejor mediana como referencia descriptiva."
  source="MDSF, muestra pública RSH en BIDAT (dic. 2025). 50 corridas × 50 evaluaciones × 5 folds."
  csv_path="/assets/images/bayes-hiperparametros-r/race_evals.csv"
  rss_url="https://3cucharadas.cl/mlops/bayes-hiperparametros-r/#fig1-race"
%}

La Figura 1 y su animación en modo cine cuentan la misma historia desde dos velocidades. Ya en el intento 10, las cinco estrategias habían bajado hasta un pasillo estrecho (medianas entre 21,194 y 21,205 puntos de error), todas dentro de la franja verde de un error estándar (0,061 puntos). Al terminar el intento 50, las cinco cerraron casi pegadas: mlr3mbo en 21,1830, Bayes GP+EI en 21,1831, recocido simulado en 21,1868, hipercubo latino en 21,1882 y búsqueda aleatoria en 21,1899.
{: .text-justify}

Ese resultado pone a prueba dos de las hipótesis fijadas antes de la corrida. La primera (**H2**) apostaba a que Bayes se despegaría rápido en el intento 15; **no quedó respaldada**, porque a esa altura sus diferencias frente a las otras cuatro estrategias cruzan cómodamente el cero. La segunda (**parte interna de H3**, en el intento 50) exige hilar más fino: al comparar las 10 semillas una a una mediante una prueba no paramétrica de Wilcoxon, Bayes sí logra una ventaja real pero minúscula en validación cruzada frente a búsqueda aleatoria (0,0068 puntos menos, p = 0,014) y frente a hipercubo latino (0,0051 puntos menos, p = 0,017), empatando con mlr3mbo. Ganar cinco milésimas dentro de validación cruzada es real en los números, pero tan pequeño —menos de un décimo del error estándar de CV— que la pregunta natural es **por qué le cuesta tan poco a cualquiera llegar hasta ahí**.
{: .text-justify}

### Cómo decide Bayes paso a paso (y por qué el terreno le hace el trabajo fácil a todos)

Seis perillas a la vez no caben en una pantalla. Para mirar por dentro cómo piensa la optimización bayesiana, repetí el ejercicio moviendo solo las dos perillas principales —velocidad de aprendizaje y profundidad del árbol— con las otras cuatro fijas. Como ahí solo hay 13 × 12 = 156 combinaciones posibles, calculé por fuerza bruta el **mapa real completo** (780 entrenamientos), algo que nunca se conoce en un proyecto real. Comprobé además que en esas 156 combinaciones el error RMSE y la tau-b de Kendall ordenan casi igual (correlación de Spearman de −0,986).
{: .text-justify}

Luego dejé correr a Bayes (5 semillas, presupuesto de 30 intentos) frente a búsqueda aleatoria e hipercubo latino, y reconstruí paso a paso el mapa interno de la semilla 1 (declarada antes de mirar resultados)[^nota-reconstruccion]. Para leer la Figura 2 y su animación sin perderse, imagina que buscas el punto más bajo de un valle cubierto de niebla y solo puedes hacer 30 perforaciones para medir la altura:
{: .text-justify}

<div class="editorial-guide">
  <p><strong>Qué representa cada panel de la Figura 2 (y su animación en modo cine):</strong></p>
  <ul>
    <li><strong>Panel 1 (izquierda) — Tu boceto del valle:</strong> con los pocos puntos ya medidos, Bayes dibuja qué error espera en cada casilla. <strong>Amarillo</strong> significa que espera un error bajo; <strong>azul oscuro</strong>, un error alto.</li>
    <li><strong>Panel 2 (centro) — Dónde sigue espesa la niebla:</strong> las manchas <strong>brillantes</strong> son zonas todavía inexploradas. Cada vez que cae un punto nuevo, la mancha brillante alrededor se apaga porque ahí la duda desaparece.</li>
    <li><strong>Panel 3 (derecha) — El terreno real debajo de la niebla:</strong> las 156 pruebas reales que Bayes <em>no puede ver</em>. La zona con borde punteado marca la <strong>meseta buena</strong> (37 casillas que empatan con la estrella óptima). Sigue la flecha desde el último punto (anillo) hasta la siguiente prueba real (<strong>×</strong>).</li>
  </ul>
</div>

{% include cinema-video.html
  id="fig2-surrogate"
  lang="es"
  asset_dir="/assets/images/bayes-hiperparametros-r/"
  fig_base="fig2-surrogate-k30"
  video_base="anim-surrogate"
  img_format="png"
  width="1450"
  height="620"
  alt="Tablero de tres mapas de calor sobre la velocidad de aprendizaje en escala logarítmica y la profundidad del árbol: izquierda, lo que cree el proceso gaussiano tras 30 evaluaciones; centro, la incertidumbre del sustituto que se encoge alrededor de los puntos probados; derecha, el mapa real de 156 configuraciones por fuerza bruta con la meseta buena de 37 puntos delimitada y el mejor punto marcado por una estrella."
  video_title="Animación 1080p de tres paneles del paso 5 al 30 sobre velocidad de aprendizaje y profundidad: lo que Bayes cree (izquierda), dónde aún tiene duda (centro) y la verdad oculta de 156 pruebas (derecha)."
  caption="<strong>Figura 2.</strong> Qué cree el sustituto bayesiano (izquierda), dónde aún tiene duda (centro) y qué midió la fuerza bruta en 156 pruebas (derecha) al mover solo velocidad de aprendizaje y profundidad del árbol. Los puntos marcan pruebas hechas, el anillo destaca la última y la estrella señala el mejor punto del mapa real."
  source="MDSF, muestra pública RSH en BIDAT (dic. 2025). Semilla 1 declarada antes de ver resultados; semillas 2 a 5 en el repositorio."
  rss_url="https://3cucharadas.cl/mlops/bayes-hiperparametros-r/#fig2-surrogate"
%}

Mirar los tres paneles juntos quita todo misterio al empate de la carrera. En el panel derecho, el mejor punto del mapa real (21,233 puntos de error) no es un alfiler escondido: está rodeado por una **meseta amarilla de 37 de las 156 casillas (23,7 % del tablero)**. En las cinco semillas reales, la primera prueba que cayó dentro de esa meseta llegó en el intento mediano **2** para Bayes (en las cinco semillas ocurrió durante los 5 puntos iniciales de arranque, antes de que el mapa bayesiano propusiera nada), en el intento **2** para el hipercubo latino y en el intento **3** para la búsqueda aleatoria. Fíjate también en las franjas verticales del panel izquierdo: el color cambia fuerte al mover la velocidad de aprendizaje de izquierda a derecha, y casi nada al subir o bajar la profundidad del árbol por encima de 5. Bayes aprende ese paisaje con nitidez, pero el valle bueno es tan ancho que tirar dardos también aterriza ahí casi de inmediato.
{: .text-justify}

### El protagonista no es una perilla mágica, sino la meseta

Al volver al espacio completo de seis perillas y mirar las 2.500 evaluaciones juntas, ocurre exactamente lo mismo (**H4 respaldada**), pero con un matiz que le hace justicia a Bayes. La mejor configuración global de la carrera (21,1745 puntos de error) está rodeada de **977 evaluaciones (39,1 % del total acumulado)** a menos de un error estándar de validación cruzada (0,0593 puntos). Como ese total mezcla métodos adaptativos y no adaptativos, conviene separarlos: **Bayes concentró 67,0 % de sus intentos dentro de la zona buena** (335 de 500), frente a 46,8 % en recocido, 45,0 % en mlr3mbo, 18,8 % en hipercubo latino y 17,8 % en búsqueda aleatoria. La frecuencia observada en las estrategias sin memoria —**18,3 %** (183 de 1.000)— estima qué tan fácil es caer en esa zona bajo este diseño de muestreo en seis dimensiones. Bayes sí aprovecha su mapa y mete casi cuatro veces más disparos en el blanco; el detalle es que con una tasa base cercana a una de cada cinco pruebas, 50 disparos al azar también aciertan una decena de veces.
{: .text-justify}

<figure class="post3-figure data-visualization" id="fig3-plateau">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-es-light-desktop.png' | relative_url }}" data-light-href="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-es-light-desktop.png' | relative_url }}" data-dark-href="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-es-dark-desktop.png' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" type="image/png" srcset="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-es-light-mobile.png' | relative_url }}" data-light-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-es-light-mobile.png' | relative_url }}" data-dark-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-es-dark-mobile.png' | relative_url }}">
      <img class="post3-theme-image" width="1200" height="720" src="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-es-light-desktop.png' | relative_url }}" data-light-src="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-es-light-desktop.png' | relative_url }}" data-dark-src="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-es-dark-desktop.png' | relative_url }}" alt="Seis paneles de dispersión del error RMSE de validación cruzada frente a cada hiperparámetro para las 2.500 evaluaciones válidas (5 de 5 folds), destacando las 977 evaluaciones a menos de un error estándar individual de la mejor (18,3 % en las 1.000 pruebas no adaptativas)." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figura 3.</strong> Todas las 2.500 evaluaciones válidas de la carrera (2.395 configuraciones únicas), destacando las ubicadas a menos de un error estándar individual de CV de la mejor. El óptimo vive en una meseta ancha dominada por la velocidad de aprendizaje y la profundidad.
    <span class="figure-source">Fuente: MDSF, muestra pública RSH en BIDAT (dic. 2025). 2.500 evaluaciones válidas (5/5 folds).</span>
  </figcaption>
</figure>

La Figura 3 muestra esa asimetría a simple vista: para entrar en la meseta buena basta mantener la velocidad de aprendizaje entre 0,014 y 0,136 y una profundidad desde 4 hasta 12, mientras las otras cuatro perillas cubren prácticamente todo su rango permitido sin arruinar el resultado. Un bosque aleatorio sustituto ajustado sobre las evaluaciones (en la línea de Hutter, Hoos y Leyton-Brown 2014[^hutter2014]) lo confirma en la Figura 4: **la velocidad de aprendizaje concentra 92,5 % de la importancia relativa** (94,3 % al mirar solo las 1.000 evaluaciones no adaptativas), la profundidad marca 6,1 % (5,3 % sin adaptación) y las otras cuatro perillas no superan 0,5 % cada una. Medida frente a los valores por defecto de LightGBM (100 árboles), la {% include gloss-term.html lang="es" term="afinabilidad (tunability)" def="Ganancia empírica al optimizar hiperparámetros frente a dejar valores por defecto razonables (Probst, Boulesteix y Bischl 2019)." example="Pasar de 21,258 en LightGBM por defecto a 21,183 afinado es una mejora de 0,075 puntos de RMSE." %} es baja (Probst, Boulesteix y Bischl 2019[^probst2019]): afinar recorta 0,075 puntos de RMSE en validación cruzada (de 21,258 a 21,183).
{: .text-justify}

<figure class="post3-figure data-visualization" id="fig4-importance">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-es-light-desktop.png' | relative_url }}" data-light-href="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-es-light-desktop.png' | relative_url }}" data-dark-href="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-es-dark-desktop.png' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" type="image/png" srcset="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-es-light-mobile.png' | relative_url }}" data-light-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-es-light-mobile.png' | relative_url }}" data-dark-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-es-dark-mobile.png' | relative_url }}">
      <img class="post3-theme-image" width="1200" height="620" src="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-es-light-desktop.png' | relative_url }}" data-light-src="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-es-light-desktop.png' | relative_url }}" data-dark-src="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-es-dark-desktop.png' | relative_url }}" alt="Gráfico horizontal de puntos comparando la proporción de importancia por permutación de los seis hiperparámetros en un random forest sustituto ajustado a las 2.500 evaluaciones frente a las 1.000 evaluaciones no adaptativas (búsqueda aleatoria e hipercubo latino). Ambos subconjuntos ubican en primer lugar a la velocidad de aprendizaje por amplio margen." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figura 4.</strong> Importancia por permutación normalizada de los seis hiperparámetros, comparando el total de 2.500 evaluaciones contra las 1.000 no adaptativas (búsqueda aleatoria más hipercubo latino) para descartar un artefacto del muestreo adaptativo.
    <span class="figure-source">Fuente: MDSF, muestra pública RSH en BIDAT (dic. 2025). Importancia por permutación en ranger (1.000 árboles).</span>
  </figcaption>
</figure>

<details class="editorial-details" markdown="1">
<summary>Detalle técnico de la carrera en CV: intervalos bootstrap, Wilcoxon entre semillas y límites de la meseta</summary>

- **H2 (evaluación 15):** diferencia de medianas de `tune_bayes` frente a búsqueda aleatoria = −0,0059 (IC 95 % bootstrap: −0,0274 a +0,0005), frente a LHS = −0,0009, frente a recocido pareado por semilla inicial = −0,0004 y frente a `mlr3mbo` = −0,0028; los cuatro intervalos cruzan cero.
- **H3 en CV (evaluación 50):** los cuatro intervalos bootstrap de medianas contra `tune_bayes` rozan o cruzan cero (el límite superior frente a aleatoria es +0,00002, sensible a la semilla del bootstrap). Con Wilcoxon sobre las 10 semillas (sin ajuste por multiplicidad), `tune_bayes` supera a aleatoria (p = 0,014) y a LHS (p = 0,017), queda al borde frente a recocido pareado (p = 0,053) y empata con `mlr3mbo` (p = 0,910). Al restar fold a fold los mismos cinco bloques —referencia descriptiva porque los folds comparten entrenamiento—, la diferencia media de `tune_bayes` contra rivales fue de −0,0057 a +0,0014 frente a errores estándar pareados de 0,0048 a 0,0082.
- **Geometría de la meseta 6D:** el mejor punto global en CV (21,1745) salió de `mlr3mbo` semilla 4 (`learn_rate` = 0,040, `tree_depth` = 12, `min_n` = 118, `mtry` = 12). Dentro de la caja marginal 6D de la meseta cayeron 325 evaluaciones no adaptativas y **183 (56,3 %)** entraron realmente en el umbral de 1 EE individual (el peor punto dentro de esa caja subió a 21,4682 en `learn_rate` = 0,0158 y `tree_depth` = 4, combinando velocidad baja con árboles poco profundos). Bajo un criterio descriptivo más estricto de 1 EE pareado por fold califican **8 configuraciones** distintas, provenientes de tres estrategias (`bayes`, `mlr3mbo` y `random`).

</details>

Que Bayes gane por cinco milésimas dentro de validación cruzada todavía no responde las dos preguntas decisivas: **¿cuántos hogares mejor clasificados produce fuera de muestra y qué revela realmente el modelo ganador sobre la estructura socioeconómica del RSH?**
{: .text-justify}

---

## Cucharada 3: tribunal fuera de muestra y caja de cristal sobre el RSH

Reentrené al ganador de cada una de las 50 corridas con los 73.259 hogares de entrenamiento y los evalué en los dos exámenes reservados fuera del entrenamiento y la búsqueda: el holdout de **diciembre de 2025** (18.319 hogares) y la ola de **junio de 2026** (91.782 hogares). Además medí qué tanto cambia el error de cada ganador al volver a repartir el entrenamiento en cinco folds nuevos, como control de sensibilidad frente a la partición original.
{: .text-justify}

<figure class="post3-figure data-visualization" id="fig5-models">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-es-light-desktop.png' | relative_url }}" data-light-href="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-es-light-desktop.png' | relative_url }}" data-dark-href="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-es-dark-desktop.png' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" type="image/png" srcset="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-es-light-mobile.png' | relative_url }}" data-light-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-es-light-mobile.png' | relative_url }}" data-dark-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-es-dark-mobile.png' | relative_url }}">
      <img class="post3-theme-image" width="1200" height="760" src="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-es-light-desktop.png' | relative_url }}" data-light-src="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-es-light-desktop.png' | relative_url }}" data-dark-src="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-es-dark-desktop.png' | relative_url }}" alt="Gráfico de puntos agrupado con la tau-b de Kendall en el holdout de diciembre de 2025 (18.319 hogares) y la ola de junio de 2026 (91.782 hogares) para tres grupos de modelos: econometría lineal, LightGBM sin afinar y afinado por cinco estrategias, y dos modelos diagnósticos con la regla mecánica de activos de alto valor. El gran salto ocurre entre modelos lineales y árboles impulsados, mientras los cinco afinadores quedan prácticamente superpuestos." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figura 5.</strong> Calidad del ordenamiento fuera de muestra (tau-b de Kendall, mayor es mejor) en ambos exámenes, agrupada en econometría lineal, árboles impulsados (sin afinar y con cinco afinadores) y diagnóstico de fuga mecánica.
    <span class="figure-source">Fuente: MDSF, muestras públicas RSH en BIDAT (dic. 2025 y jun. 2026).</span>
    <span class="figure-data"><a href="{{ '/assets/images/bayes-hiperparametros-r/model_metrics.csv' | relative_url }}">CSV</a> · <a href="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-es-light-desktop.png' | relative_url }}">PNG claro</a> · <a href="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-es-dark-desktop.png' | relative_url }}">PNG oscuro</a></span>
  </figcaption>
</figure>

{: .table-caption}
**Tabla 3** — Desempeño fuera de muestra (modelos afinados: mediana de 10 semillas y rango mínimo–máximo del CSV completo)

| Modelo | Tau-b dic. 2025 | Tau-b jun. 2026 | RMSE dic. 2025 | AUC tramo 40 | Elegibles fuera por 1.000 (dic. / jun.) |
| --- | ---: | ---: | ---: | ---: | ---: |
| OLS PMT (econometría lineal) | 0,4589 | 0,4499 | 22,46 | 0,815 | 256 / 247 |
| Logit ordenado | 0,4617 | 0,4362 | 21,99 | 0,816 | 252 / 254 |
| Elastic net (penalización y mezcla en CV) | 0,4590 | 0,4499 | 22,46 | 0,815 | 256 / 247 |
| LightGBM por defecto (100 árboles) | 0,4900 | 0,4879 | 21,27 | 0,833 | 240 / 225 |
| LightGBM por defecto (500 árboles) | 0,4876 | 0,4783 | 21,34 | 0,832 | 240 / 227 |
| LightGBM + búsqueda aleatoria | 0,4917 [0,4914–0,4921] | 0,4899 [0,4885–0,4919] | 21,23 | 0,834 | 239 / 224 |
| LightGBM + hipercubo latino | 0,4919 [0,4916–0,4923] | 0,4905 [0,4888–0,4912] | 21,22 | 0,835 | 238 / 224 |
| LightGBM + Bayes GP+EI | 0,4918 [0,4914–0,4923] | 0,4906 [0,4899–0,4912] | 21,22 | 0,835 | 239 / 224 |
| LightGBM + recocido simulado | 0,4919 [0,4917–0,4924] | 0,4904 [0,4885–0,4915] | 21,22 | 0,835 | 238 / 224 |
| LightGBM + Bayes RF+EI (mlr3mbo) | 0,4919 [0,4915–0,4923] | 0,4904 [0,4887–0,4918] | 21,22 | 0,835 | 239 / 224 |
| *Diagnóstico: OLS + bandera de activos* | *0,5002* | *0,4975* | *21,50* | *0,843* | *234 / 225* |
| *Diagnóstico: LightGBM + bandera de activos* | *0,5330* | *0,5346* | *20,00* | *0,862* | *220 / 205* |
{: .table--compact .table--scroll}

La Figura 5 y la Tabla 3 se entienden en tres escalones visibles de abajo hacia arriba:
{: .text-justify}

**Primero, cambiar la forma funcional de lineal a árboles sí mueve la aguja (H1 respaldada).** De cada 1.000 hogares oficialmente clasificados en el tramo 40, bajo cobertura fija la regresión lineal deja fuera a **256** en diciembre (247 en junio) y el logit ordenado deja fuera a **252** (254 en junio). Al pasar a LightGBM afinado esa omisión cae a **238–239 hogares** en diciembre (224 en junio): entre **13 y 17 hogares del tramo 40 menos omitidos por cada 1.000** en diciembre (y entre 23 y 30 en junio). En tau-b, el salto del finalista representativo de Bayes sobre los tres modelos lineales está entre +0,0306 y +0,0333 en diciembre (y hasta +0,0546 frente al logit ordenado en junio), en la misma dirección que McBride y Nichols (2018[^mcbride2018]).
{: .text-justify}

**Segundo, afinar protege a un modelo grande contra el {% include gloss-term.html lang="es" term="sobreajuste (overfitting)" def="Fenómeno en que un modelo memoriza ruido o peculiaridades de los datos de entrenamiento y mejora su ajuste interno, pero empeora al predecir observaciones nuevas." example="Apilar 500 árboles con velocidad de aprendizaje alta (0,1) empeora la tau-b en junio de 2026 de 0,488 a 0,478." %}, pero entre los cinco afinadores ninguno gana de forma consistente fuera de muestra.** Fíjate en la fila de LightGBM con 500 árboles sin afinar: su desempeño cae a 0,4876 en diciembre y a **0,4783 en junio de 2026**, señal clásica de sobreajuste cuando se apilan 500 árboles sin bajar la velocidad de aprendizaje por defecto (0,1). Cualquiera de los cinco afinadores corrige ese golpe y recupera hasta +0,012 puntos en junio. Pero al enfrentar a los cinco afinadores entre sí a través de sus 10 semillas, la diminuta ventaja que Bayes mostró en validación cruzada no se sostiene como superioridad detectable: **en diciembre ningún par que involucre a Bayes alcanza significancia (Wilcoxon p ≥ 0,21), y en junio ninguno de los 10 pares posibles lo hace (p ≥ 0,10 tanto en tau-b como en RMSE)** —aunque no detectar diferencia con 10 semillas tampoco prueba equivalencia formal bajo el umbral estricto de 0,002 de H3, que queda rechazada en su formulación de dos olas por dos pares de finalistas únicos en junio—. En términos concretos, los cinco afinadores omiten prácticamente la misma cantidad de hogares del tramo 40 en junio: alrededor de **224 por cada 1.000** (diferencia menor a un hogar por cada mil).
{: .text-justify}

**Tercero, reevaluar en una partición fresca enseña a no sobreinterpretar milésimas (H5 respaldada como control de sensibilidad).** Al volver a evaluar a los 50 ganadores sobre una segunda partición de 5 folds del mismo entrenamiento, todos los afinadores mostraron desplazamientos pequeños (de +0,0027 en hipercubo latino a +0,0084 en Bayes). Pero cuando apliqué exactamente el mismo ejercicio a modelos **sin ninguna búsqueda de hiperparámetros**, OLS también se movió +0,0030 y LightGBM de 100 árboles +0,0054. Eso demuestra con honestidad que una partición fresca aislada mezcla un posible sesgo de selección (Cawley y Talbot 2010[^cawley2010]) con el ruido natural de repartir los datos en folds (Bates, Hastie y Tibshirani 2024[^bates2024]). Separar por completo ambos efectos exigiría validación cruzada anidada; aquí alcanza para confirmar que la diferencia entre afinadores es del mismo orden que el propio ruido de partición.
{: .text-justify}

<details class="editorial-details" markdown="1">
<summary>Detalle técnico fuera de muestra: contrastes H1, los 10 pares en diciembre y junio, y calibración de partición fresca</summary>

- **H1 (bootstrap pareado estratificado condicional a los finalistas entrenados, semilla 2 representativa de `tune_bayes`):** +0,0333 de tau-b frente a OLS (IC 95 %: 0,0299 a 0,0367; +0,0410 en junio), +0,0332 frente a *elastic net* (0,0298 a 0,0366) y +0,0306 frente al logit ordenado (0,0272 a 0,0339; +0,0546 en junio).
- **H3 entre las 10 semillas (Wilcoxon por par):** en diciembre de 2025 ningún par que involucre a `tune_bayes` alcanza significancia (p entre 0,21 y 0,91; aleatoria queda 0,0002–0,0003 por debajo de recocido y `mlr3mbo`). En junio de 2026 los 10 pares tienen p ≥ 0,10 tanto en tau-b como en RMSE (mediana Bayes − `mlr3mbo` = +0,00023, p = 0,52; Bayes − aleatoria = +0,00075, p = 0,10).
- **H3 sobre un único finalista representativo por estrategia:** en diciembre los 10 pares cruzan cero con \|Δtau-b\| < 0,0008. En junio (91.782 hogares) aparecen diferencias diminutas propias de esas semillas específicas: el finalista de LHS supera al de `mlr3mbo` en +0,00259 de tau-b y al de Bayes en −0,0176 de RMSE, mientras el de Bayes supera al de aleatoria en +0,00108 de tau-b (−0,040 de RMSE) y al de `mlr3mbo` en +0,00219 de tau-b. Ese resultado incumple la formulación estricta de H3 sobre finalistas individuales, aunque la distancia operativa sea inferior a 1 hogar elegible por cada 1.000.
- **Sensibilidad a partición fresca (`CV fresca − CV búsqueda`, mediana en RMSE):** LHS +0,0027, aleatoria +0,0043, recocido +0,0052, `mlr3mbo` +0,0056 y `tune_bayes` +0,0084 (rango +0,0028 a +0,0132). Referencia sin selección de hiperparámetros en esa misma partición: OLS +0,0030, LightGBM 100 árboles +0,0054 y LightGBM 500 árboles −0,0007. Descriptivamente, el RMSE en el holdout de diciembre fue +0,033 a +0,042 mayor que en CV en las cinco estrategias. Una hipótesis abierta —no probada aquí— es si el nugget fijo 10⁻⁶ en `tune` 2.1.0 explica parte del desplazamiento ligeramente mayor en `tune_bayes`.

</details>

{: .table-caption}
**Tabla 4** — Balance de las cinco hipótesis fijadas antes de lanzar la carrera

| ID | Hipótesis | Regla de decisión | Veredicto empírico |
| --- | --- | --- | --- |
| H1 | LightGBM afinado supera a los PMT lineales fuera de muestra | Δtau-b ≥ 0,010 e IC 95 % fuera de 0 en dic. 2025 | **Respaldada:** +0,0333 vs OLS, +0,0332 vs elastic net y +0,0306 vs logit ordenado (todos IC > 0) |
| H2 | Bayes GP+EI saca ventaja temprana en el intento 15 | Estrictamente menor que aleatoria y LHS con IC fuera de 0 | **No respaldada:** −0,0059 vs aleatoria y −0,0009 vs LHS (todos los IC cruzan 0) |
| H3 | En el intento 50 todas convergen en CV y fuera de muestra | Dif. CV < 2 EE y los 10 pares fuera de muestra con \|Δtau-b\| < 0,002 | **Respaldo parcial (rechazada en su forma estricta de dos olas):** se cumple en los 10 pares de dic. (\|Δtau-b\| < 0,0008) y en las 10 semillas de jun. (Wilcoxon p ≥ 0,10), pero dos pares de finalistas únicos en jun. superan 0,002. En CV, Wilcoxon da una ventaja mínima a Bayes sobre aleatoria y LHS |
| H4 | El óptimo vive en una meseta ancha dominada por 1–2 perillas | ≥ 10 % sin adaptación en 1 EE individual y ≥ 3 perillas > 75 % del rango | **Respaldada:** 18,3 % sin adaptación (67,0 % en Bayes); 4 perillas cubren ~100 % del rango; velocidad de aprendizaje concentra 92,5 % de la importancia |
| H5 | El desplazamiento en una partición fresca es pequeño | Mediana de desplazamiento ≤ 0,015 RMSE | **Respaldada como diagnóstico de sensibilidad:** +0,0027 (LHS) a +0,0084 (Bayes), del mismo orden que el ruido de partición en modelos sin selección |
{: .table--compact .table--scroll}

### Abrir la caja negra: qué revela la muestra del RSH con TreeSHAP y LIME

Si el análisis terminara en la Tabla 4, sabría que un árbol impulsado supera a una regresión lineal y que afinar con Bayes casi empata fuera de muestra, pero seguiría sin ver **qué señales concretas de los hogares chilenos está usando el modelo** ni por qué excluye a cerca de 239 de cada 1.000 hogares del tramo 40. Para responder esa pregunta de política pública abrí el mejor modelo de toda la carrera (la configuración óptima global en CV, hallada por mlr3mbo en la semilla 4, que marca 0,4923 de tau-b y 21,21 de RMSE en el holdout de diciembre) combinando dos enfoques complementarios de caja de cristal: los {% include gloss-term.html lang="es" term="valores de Shapley (TreeSHAP)" def="Método exacto basado en teoría de juegos que reparte la diferencia entre la predicción de un hogar y el promedio general entre todos los atributos del modelo, garantizando que las contribuciones sumen exactamente la predicción final." example="Si el promedio base es 44,62 y el modelo predice 27,18, TreeSHAP desglosa exactamente esos −17,44 puntos entre escolaridad, ocupación, vivienda y demás atributos." %} (Lundberg y Lee 2017[^lundberg2017]; Lundberg et al. 2020[^lundberg2020]) y {% include gloss-term.html lang="es" term="LIME" def="Acrónimo de Local Interpretable Model-agnostic Explanations: perturba los atributos alrededor de un hogar concreto y ajusta un modelo lineal local ponderado por cercanía para aproximar cómo decide la caja negra en ese vecindario." example="Para un hogar específico, LIME estima cuánto sube o baja el puntaje predicho al cambiar uno a uno sus atributos más cercanos." %} (Ribeiro, Singh y Guestrin 2016[^ribeiro2016]), en el formato de contribuciones aditivas popularizado por Biecek y Burzykowski (2021[^biecek2021]) con el clásico ejemplo del Titanic.
{: .text-justify}

Una cautela epistémica antes de leer las figuras: **ni TreeSHAP ni LIME estiman efectos causales**. Miden exactamente cómo el modelo entrenado combina las características observables para aproximar el tramo del RSH; que tener mayor escolaridad empuje la predicción hacia arriba no mide cuánto aumentaría el ingreso de un hogar al estudiar un año más, sino cuánto informa esa señal dentro de la ecuación PMT.
{: .text-justify}

<figure class="post3-figure data-visualization" id="fig6-shap-global">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-es-light-desktop.png' | relative_url }}" data-light-href="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-es-light-desktop.png' | relative_url }}" data-dark-href="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-es-dark-desktop.png' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" type="image/png" srcset="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-es-light-mobile.png' | relative_url }}" data-light-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-es-light-mobile.png' | relative_url }}" data-dark-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-es-dark-mobile.png' | relative_url }}">
      <img class="post3-theme-image" width="1300" height="680" src="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-es-light-desktop.png' | relative_url }}" data-light-src="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-es-light-desktop.png' | relative_url }}" data-dark-src="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-es-dark-desktop.png' | relative_url }}" alt="Gráfico en dos paneles con la descomposición TreeSHAP exacta del mejor modelo LightGBM sobre los 18.319 hogares del holdout de diciembre de 2025: a la izquierda los 12 atributos con mayor impacto medio absoluto encabezados por escolaridad promedio de adultos (4,84 puntos), personas ocupadas (2,93), adultos no ocupados (2,30), jefatura femenina (2,01), tamaño del hogar (1,99) y discapacidad o dependencia (1,31); a la derecha el reparto por bloque de la ecuación conceptual (trabajo y capital humano 48,9 %, demografía y cuidados 33,9 %, vivienda y servicios 13,0 % y territorio 4,3 %)." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figura 6.</strong> Atribución global TreeSHAP exacta del mejor modelo ganador sobre el examen de diciembre de 2025 (18.319 hogares; error de aditividad < 10⁻¹²). Izquierda: 12 atributos principales y dirección dominante (↑ empuja a tramos mayores; ↓ empuja hacia el tramo 40). Derecha: peso acumulado de cada bloque de la ecuación conceptual.
    <span class="figure-source">Fuente: MDSF, muestra pública RSH en BIDAT (dic. 2025). TreeSHAP agrupado sobre 18.319 hogares del holdout.</span>
    <span class="figure-data"><a href="{{ '/assets/images/bayes-hiperparametros-r/shap_global.csv' | relative_url }}">CSV</a> · <a href="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-es-light-desktop.png' | relative_url }}">PNG claro</a> · <a href="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-es-dark-desktop.png' | relative_url }}">PNG oscuro</a></span>
  </figcaption>
</figure>

La Figura 6 vuelve a conectar directamente con la ecuación de la Cucharada 1. Sumé las contribuciones TreeSHAP de las 64 columnas codificadas para agruparlas en los 34 atributos reales del hogar —lo que conserva exactamente la aditividad (*base* + Σ *φ* = ŷ con tolerancia verificada < 10⁻⁷ y error máximo de 2,7 × 10⁻¹³ en las 64 columnas originales del modelo, sin equivaler necesariamente a recalcular valores de Shapley desde cero sobre 34 jugadores agrupados)—. Expresado como **proporción de la suma total de atribuciones medias absolutas `|SHAP|`** (no porcentaje de varianza explicada), **el bloque de trabajo y capital humano concentra 48,9 %**: escolaridad promedio de adultos (4,84 puntos medios de impacto), personas ocupadas (2,93), adultos no ocupados (2,30) y jefatura ocupada (1,82). El segundo bloque es **demografía, género y cuidados (33,9 %)**, donde destacan tres señales con fuerte eco en la agenda social chilena: **jefatura femenina** aparece en cuarto lugar global (2,01 puntos empujando hacia tramos más vulnerables), seguida del **tamaño del hogar** (1,99) y la **presencia de discapacidad, dependencia o necesidades educativas especiales** (1,31 puntos, en octavo lugar global). **Vivienda y servicios** reúne 13,0 % (liderado por hacinamiento y tenencia del sitio) y **territorio** 4,3 % (región).
{: .text-justify}

Para aterrizar esos promedios en hogares concretos sin elegir ejemplos a conveniencia, apliqué en código una **regla fija** (la observación más cercana a la mediana predicha de su grupo) sobre el examen de diciembre (donde el corte de cobertura fija para entrar al tramo 40 quedó en 43,10 puntos). Extraje dos hogares reales contrastantes: el **Caso A**, más cercano a la mediana entre los hogares del tramo 40 bien ubicados (27,18 puntos), y el **Caso C**, más cercano a la mediana entre los hogares del tramo 40 que el modelo deja fuera (53,16 puntos). La Figura 7 y la Tabla 5 descomponen paso a paso —al estilo de la tabla clásica de contribuciones del Titanic— cómo TreeSHAP parte desde el promedio base global (44,62 puntos) y llega exactamente a cada predicción, junto al sustituto lineal aproximado LIME (que parte de su propio intercepto local).
{: .text-justify}

<figure class="post3-figure data-visualization" id="fig7-glassbox-cases">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-es-light-desktop.png' | relative_url }}" data-light-href="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-es-light-desktop.png' | relative_url }}" data-dark-href="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-es-dark-desktop.png' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" type="image/png" srcset="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-es-light-mobile.png' | relative_url }}" data-light-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-es-light-mobile.png' | relative_url }}" data-dark-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-es-dark-mobile.png' | relative_url }}">
      <img class="post3-theme-image" width="1380" height="690" src="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-es-light-desktop.png' | relative_url }}" data-light-src="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-es-light-desktop.png' | relative_url }}" data-dark-src="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-es-dark-desktop.png' | relative_url }}" alt="Gráfico de dos paneles comparando contribuciones locales TreeSHAP exactas (barras) y pesos locales LIME (diamantes) para dos hogares reales del holdout elegidos por regla mediana: a la izquierda el Caso A (tramo 40 bien ubicado, predicho 27,18 frente al corte 43,10) empujado hacia abajo por escolaridad de 6 años y cero ocupados; a la derecha el Caso C (tramo 40 excluido por el modelo, predicho 53,16) donde vivir solo, estar ocupado y el hacinamiento aparente de 0,25 superan las señales de vulnerabilidad de nacionalidad extranjera y vivir en una pieza arrendada." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figura 7.</strong> Radiografía estilo Titanic de dos hogares reales del holdout seleccionados por regla fija de mediana (sin selección manual): Caso A (tramo 40 bien ubicado, izquierda) frente a Caso C (tramo 40 excluido por el modelo, derecha). Las barras muestran la contribución exacta TreeSHAP desde la media base (44,62 puntos) y los diamantes el sustituto lineal local LIME.
    <span class="figure-source">Fuente: MDSF, muestra pública RSH en BIDAT (dic. 2025). TreeSHAP exacto y LIME tabular (5.000 perturbaciones).</span>
    <span class="figure-data"><a href="{{ '/assets/images/bayes-hiperparametros-r/glassbox_cases.csv' | relative_url }}">CSV</a> · <a href="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-es-light-desktop.png' | relative_url }}">PNG claro</a> · <a href="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-es-dark-desktop.png' | relative_url }}">PNG oscuro</a></span>
  </figcaption>
</figure>

{: .table-caption}
**Tabla 5** — Contribuciones paso a paso (estilo Titanic, Biecek y Burzykowski 2021) para dos hogares reales del tramo 40 elegidos por regla mediana (corte tramo 40 = 43,10 puntos)

| Paso / atributo del hogar | Caso A · Tramo 40 acertado (valor) | TreeSHAP A (pts) | Acum. A | LIME A (pts) | Caso C · Tramo 40 excluido (valor) | TreeSHAP C (pts) | Acum. C | LIME C (pts) |
| --- | --- | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| **Base TreeSHAP / intercepto LIME** | *Promedio global / base local LIME* | **44,62** | **44,62** | *35,01* | *Promedio global / base local LIME* | **44,62** | **44,62** | *26,45* |
| 1.º mayor aporte | Escolaridad adultos = 6 años | −6,81 | 37,81 | −7,29 | Integrante extranjero = sí | −3,03 | 41,59 | −3,70 |
| 2.º mayor aporte | Personas ocupadas = 0 | −6,09 | 31,72 | −10,85 | Tamaño del hogar = 1 | +3,03 | 44,62 | +6,65 |
| 3.º mayor aporte | Jefatura ocupada = no | −3,60 | 28,12 | −3,24 | Adultos no ocupados = 0 | +2,59 | 47,20 | +5,24 |
| 4.º mayor aporte | Adultos no ocupados = 1 | −2,72 | 25,40 | +1,52 | Jefatura femenina = no | +2,01 | 49,21 | +2,83 |
| 5.º mayor aporte | Escolaridad jefatura = 6 años | −2,37 | 23,03 | −2,46 | Jefatura ocupada = sí | +1,82 | 51,03 | +5,06 |
| 6.º mayor aporte | Escolaridad máxima = 6 años | −1,24 | 21,79 | −2,09 | Hacinamiento = 0,25 (4+ dorm.) | +1,59 | 52,62 | +3,42 |
| 7.º mayor aporte | Jefatura femenina = no | +1,19 | 22,97 | +0,85 | Mujeres en el hogar = 0 | +1,07 | 53,69 | +2,07 |
| 8.º mayor aporte | Educación superior = no | −1,09 | 21,89 | −1,80 | Personas ocupadas = 1 | +1,06 | 54,75 | −6,93 |
| Resto (26 atributos) | Casa propia, 1 dorm., RM, etc. | +5,29 | 27,18 | — | Pieza arrendada (−0,88), 12 años esc., etc. | −1,59 | 53,16 | — |
| **Predicción final (LightGBM / LIME)** | **Entra al tramo 40 (< 43,10)** | **27,18** | **27,18** | *27,80* | **Queda fuera (> 43,10 · omisión)** | **53,16** | **53,16** | *49,26* |
{: .table--compact .table--scroll}

Leer juntas la Figura 7 y la Tabla 5 deja dos hallazgos que ningún indicador agregado permite ver:
{: .text-justify}

- **Por qué el PMT acierta en un perfil clásico y falla en un hogar unipersonal en pieza arrendada:** en el **Caso A** (adulto mayor de 65+ viviendo solo en la Región Metropolitana, sin empleo y con 6 años de escolaridad), casi todas las señales empujan en la misma dirección y bajan el puntaje desde 44,62 hasta **27,18** (muy por debajo del corte de 43,10). El **Caso C** muestra el contraste: en la muestra consta como hombre extranjero de 25 a 44 años que vive solo, registra ocupación, 12 años de escolaridad, vivienda tipo pieza dentro de vivienda en tenencia arrendada y dormitorios ocupados codificados como 4 o más. Aunque la nacionalidad extranjera (−3,03 puntos) y el tipo de vivienda (−0,88) empujan hacia abajo, vivir solo (+3,03), no registrar adultos inactivos (+2,59), jefatura masculina (+2,01), estar ocupado (+1,82 y +1,06) y el cociente derivado `personas / dormitorios = 0,25` (+1,59) —una aproximación potencialmente problemática cuando el hogar ocupa solo una pieza en una vivienda con 4 o más dormitorios, cuya interpretación exacta exige validación adicional— empujan la predicción hasta **53,16** y lo dejan fuera del cupo del tramo 40. La muestra pública no informa sus ingresos ni su formalidad laboral; el contraste ilustra cómo perfiles compatibles con ingresos bajos pese a estar ocupados escapan a un PMT basado solo en rasgos observables.
- **Dónde coinciden TreeSHAP y LIME, y una cautela práctica sobre LIME tabular:** el sustituto lineal local LIME logra un ajuste moderado a alto sobre sus propias perturbaciones locales (R² local de 0,70; correlación entre semillas > 0,995) y coincide en signo con TreeSHAP en casi todos los atributos. Pero mira la fila de **personas ocupadas = 1** en el Caso C: TreeSHAP marca **+1,06**, mientras LIME invierte el signo a **−6,93** (y algo análogo ocurre con adultos no ocupados = 1 en el Caso A). Una hipótesis comprobable para esa inversión —junto a los distintos puntos de referencia de ambos métodos y la aproximación lineal local— es que perturbar columnas de forma independiente desde su distribución marginal reemplaza "1 ocupado" por valores de 2 o 3 ocupados manteniendo fijo tamaño del hogar = 1, generando vecinos imposibles (comprobar cuánto aporta ese mecanismo exigiría perturbaciones condicionadas que respeten `ocupados ≤ tamaño`). Contrastar ambos métodos enseña a no tratar LIME como oráculo automático cuando existen restricciones estructurales entre variables.

<details class="editorial-details" markdown="1">
<summary>Detalle técnico glassbox: protocolo de LIME tabular y Caso B de referencia (tramo 100 sobre el corte)</summary>

- **Verificación de TreeSHAP (`R/09_glassbox.R`):** calculado nativamente sobre `lightgbm::predict(..., type = "contrib")` en los 18.319 hogares del holdout; el error máximo registrado de `base_val + sum(phi_64) == y_hat` fue 2,70 × 10⁻¹³, y la agrupación posterior en 34 atributos pasó la compuerta dura < 10⁻⁷.
- **Protocolo LIME tabular:** 5.000 perturbaciones por hogar sobre los 34 atributos originales (discretizando variables continuas en cuartiles del entrenamiento y manteniendo categorías reales para factores), ponderadas por kernel exponencial con ancho *σ* = 0,75 × √34 y ajustadas con regresión ridge ponderada (`glmnet`, *α* = 0, *λ* = 0,05). El R² ponderado mide la fidelidad del modelo lineal local **sobre las perturbaciones generadas**: Caso A `R² = 0,696` (estabilidad entre dos semillas `r = 0,9975`), Caso B `R² = 0,764` (`r = 0,9938`) y Caso C `R² = 0,699` (`r = 0,9959`).
- **Caso B (referencia del polo superior, observación más cercana a la mediana del tramo 90–100):** adulto de 25–44 años viviendo solo en el Biobío (`tramo = 100`), ocupado, casa propia de 2 dormitorios y 12 años de escolaridad (`ŷ = 64,64`, ubicado con holgura fuera del cupo del tramo 40; `LIME = 58,55`). Sus mayores empujes positivos en TreeSHAP son tamaño del hogar = 1 (+2,90), jefatura masculina (+2,86), cero adultos no ocupados (+2,58), bajo hacinamiento 0,50 (+2,29), jefatura ocupada (+1,90), sitio propio (+1,36) y sin discapacidad (+1,13) —un perfil observable muy parecido al del Caso C, lo que explica por qué el modelo los acerca cuando no observa el ingreso.

</details>

### Veredicto honesto sobre mi premisa: ¿cuándo sí paga Bayes?

Mi premisa de partida —que la optimización bayesiana es una forma más robusta de afinar modelos— sale de este experimento mejor acotada. En las 10 repeticiones, Bayes nunca terminó en un mal rincón, metió **67,0 % de sus intentos dentro de la zona buena** (casi cuatro veces más que buscar al azar) y consiguió una ventaja pequeña pero repetible en validación cruzada. Pero fuera de muestra, frente a hogares nuevos y seis meses después, esa precisión extra no produjo un ganador consistente ni movió más de un hogar elegible por cada 1.000.
{: .text-justify}

Esto no contradice competencias amplias donde la optimización bayesiana vence con holgura a la búsqueda aleatoria (Turner et al. 2021[^turner2021]); más bien traza la frontera práctica de cuándo conviene usarla (Snoek, Larochelle y Adams 2012[^snoek2012]; Shahriari et al. 2016[^shahriari2016]; Bischl et al. 2023[^bischl2023]):
{: .text-justify}

- **Usa optimización bayesiana** cuando coinciden varias condiciones: cada ajuste demora minutos largos u horas, el modelo tiene **alta afinabilidad** con valles estrechos que realmente vale la pena explotar, el ruido de validación es pequeño frente a la señal buscada, el sustituto calza con el espacio de búsqueda (proceso gaussiano para pocas variables continuas; bosque o estimador de densidad para espacios mixtos o condicionales) y trabajas de forma secuencial o en lotes chicos.
- **Usa hipercubo latino o búsqueda aleatoria** cuando cada ajuste tarda segundos y tienes núcleos libres para correr varias pruebas en paralelo: sobre terrenos con meseta ancha llegas al mismo rendimiento fuera de muestra sin esperar a que termine cada turno.
- **Audita la ecuación y las variables antes de afinar.** Aquí una sola columna ligada a la regla administrativa pesó entre cuatro y diez veces más que afinar, y cambiar de econometría lineal a árboles impulsados pesó entre tres y catorce veces más según la ola y el comparador.
- **Reporta la meseta y abre el modelo ganador.** Publicar que "la velocidad óptima es 0,0402" vende una precisión ficticia; mostrar la meseta junto a TreeSHAP y casos reales revela qué está midiendo de verdad el modelo y dónde se equivoca.

**Invitación abierta a sumar evidencia:** ningún experimento aislado zanja el debate sobre la optimización bayesiana, porque su utilidad real depende de cada problema —su afinabilidad, el ancho de su meseta y el costo de cada ajuste—. Si trabajas con otros datos tabulares, series de tiempo, modelos espaciales o redes donde cada entrenamiento tarda minutos u horas, **te invito a tomar el protocolo reproducible de este repositorio y probarlo en tu propio caso de uso** para seguir acumulando evidencia empírica sobre dónde Bayes despega y dónde basta un hipercubo latino.
{: .text-justify}

<div class="editorial-callout">
  <p><strong>Cómo empezar hoy a explorar la muestra pública del RSH en R (en 10 minutos):</strong></p>
  <p>Más allá de la carrera entre afinadores, la muestra abierta del RSH en <a href="https://bidat.gob.cl/details/ficha/dataset/registro-social-de-hogares-muestra-diciembre-2025">BIDAT</a> (licencia CC BY, diccionario oficial y olas semestrales) permite responder preguntas concretas de política pública con unas pocas líneas de R:</p>
  <ul>
    <li><strong>Cuidados, dependencia y empleo intrahogar:</strong> cruzar el indicador de discapacidad, dependencia o necesidades educativas especiales (<code>DISC_DEP_NEE</code>), presencia de niños 0–5 y mayores de 65+ con participación laboral de las mujeres dentro del mismo hogar (<code>FOLIOF</code>).</li>
    <li><strong>Jefatura femenina y vulnerabilidad:</strong> descomponer por qué la jefatura femenina concentra el cuarto mayor peso predictivo en la muestra y cómo interactúa con composición familiar y escolaridad.</li>
    <li><strong>Vivienda compartida, allegamiento y hacinamiento:</strong> cruzar piezas dentro de una vivienda (<code>TIPOVIVIENDA = 3</code>, con cualquier tipo de tenencia) y hogares sin principal ocupante o sin información (<code>PRINCIPALOCUPANTE = 2</code>) para auditar posibles sesgos en el conteo de dormitorios.</li>
    <li><strong>Seguimiento entre olas (dic. 2025 → jun. 2026):</strong> comparar cambios agregados en tramos, escolaridad, nacionalidad y ocupación entre regiones con exactamente el mismo código reproducible.</li>
  </ul>
</div>

```r
# Descarga directa de la muestra pública RSH (dic. 2025, CC BY) y agregación mínima por hogar
library(data.table)
url_rsh <- "https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/df71a718-d849-4c2b-8cb5-c69585b44a58/resource/15ba35ba-356c-4089-aac1-cf936bd3632e/download/rsh_bidat_20251201_cor_reg171032.csv"
rsh <- fread(url_rsh, sep = ";", encoding = "UTF-8")
hogares <- rsh[, .(tramo = first(TRAMO_CSE), n_pers = .N, ocupados = sum(TRABAJO == 1),
                   cuidados_dep = sum(DISC_DEP_NEE == 1), esc_max = max(ESCOLARIDAD, na.rm = TRUE)),
               by = FOLIOF]
```

---

## Límites y reproducibilidad

Seis cautelas delimitan lo que este ejercicio permite afirmar:

- **Un conjunto de datos, una familia de árboles y un presupuesto.** Los resultados de la carrera valen para este problema tabular de ~73.000 hogares con baja afinabilidad y 50 evaluaciones; en redes neuronales, pipelines condicionales o presupuestos distintos el orden entre afinadores puede invertirse.
- **RMSE frente a ordenamiento ordinal.** Aunque en el corte de dos perillas ambos criterios tuvieron una correlación de Spearman de −0,986, no repetí la carrera completa optimizando directamente la tau-b.
- **Depuración previa del pipeline y validación temporal.** Ambos exámenes se ejecutaron una vez durante la depuración técnica inicial del pipeline antes de fijar la corrida definitiva, y la muestra de junio de 2026 puede compartir hogares con diciembre de 2025. Además, el Ministerio agrupó categorías raras por privacidad y eligió diciembre como la mejor de 1.000 extracciones (MDSF 2026[^mdsf2026]).
- **Partición fresca frente a validación anidada.** El control H5 usa una segunda partición única del entrenamiento y no reemplaza una validación cruzada anidada completa.
- **Interpretabilidad predictiva, no causalidad.** Tanto TreeSHAP como LIME explican la mecánica del modelo ajustado sobre variables correlacionadas; no estiman impactos causales de la escolaridad, el género o la vivienda sobre el ingreso real.
- **Aproximación indirecta frente a clasificación administrativa real.** Dejar fuera del cupo fijo a cerca de 239 de cada 1.000 hogares del tramo 40 en diciembre —ilustrado por el Caso C— recuerda por qué la literatura de PMT (Brown, Ravallion y van de Walle 2018[^brown2018]) advierte contra usar proxies observables como sustituto de registros administrativos de ingreso.

Todo el experimento es reproducible desde el directorio [`research/bayes-hpo-r`](https://github.com/tatanlabra/3cucharadas/tree/main/research/bayes-hpo-r): `R/01_data.R` descarga directamente desde BIDAT los CSV oficiales de [diciembre de 2025](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/df71a718-d849-4c2b-8cb5-c69585b44a58/resource/15ba35ba-356c-4089-aac1-cf936bd3632e/download/rsh_bidat_20251201_cor_reg171032.csv) y [junio de 2026](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/f78246ba-c9ae-42a7-b4c0-94c36b41738e/resource/adef244d-efcd-48fc-859e-6167e3571f9b/download/rsh_muestra_junio2026_reg170842.csv) (junto al [diccionario actualizado](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/df71a718-d849-4c2b-8cb5-c69585b44a58/resource/bd0c4817-8fd3-43be-9d9e-388c7be99bda/download/diccionario_rsh_muestra_actualizada.csv)) y comprueba sus sumas SHA-256; `run_all.sh` ejecuta el pipeline completo de punta a punta —modelos base, corte bidimensional, carrera de afinadores, análisis, TreeSHAP/LIME y generación de las siete figuras, videos HD 1080p y portada determinista sin píxeles de IA—. Las versiones exactas del entorno quedan fijadas en `environment.yml` y `conda-lock.txt` (R 4.5.3, tune 2.1.0, GauPro 0.2.18, LightGBM 4.7.0, glmnet y mlr3mbo 0.3.3).
{: .text-justify}

[^nota-resguardo]: **Resguardo práctico en `tidymodels` + LightGBM.** Cuando una categoría aparece en un solo hogar de entrenamiento (por ejemplo, una jefatura en un rango etario extremo), su variable indicadora puede desaparecer en un fold de validación cruzada y hacer que LightGBM aborte ese fold justo cuando `mtry` iguala el total global de columnas; si el afinador promedia los cuatro folds sobrevivientes, puede terminar explotando ese fallo silencioso. Aquí evité la trampa con tres reglas explícitas: estratificar con `factor(tramo)` y `pool = 0` en `rsample` (para respetar los siete tramos exactos), agrupar niveles rarísimos dentro de la receta con `step_other(..., threshold = 0.001)` y verificar `stopifnot(all(collect_metrics(...)$n == 5L))` tras cada corrida.

[^nota-gaupro]: Hasta `tune` 2.0.1 el proceso gaussiano se ajustaba con `GPfit::GP_fit()`. Desde `tune` 2.1.0 (versión instalada aquí), el paquete migró a `GauPro::gpkm()` con núcleo Matérn 3/2, cinco reinicios del optimizador, `nug.est = FALSE` (`nug = 1e-6`) y una compuerta interna (`check_gp()`) que exige R² *leave-one-out* mayor a 0,1 y cobertura del 95 % al menos de 0,1 antes de usar el sustituto; si falla, recurre a muestreo por distancia al conjunto ya evaluado (que `tune` llama *uncertainty sample*).

[^nota-reconstruccion]: La visualización del sustituto en el Video 2 y la Figura 2 es una **reconstrucción aproximada**: repite la misma llamada a `GauPro::gpkm()` y progresión de semillas (`seed + iter`) que `tune` 2.1.0 ejecuta internamente, y pasó `check_gp()` en 126 de 130 cuadros reconstruidos (24 de 26 en la semilla 1; en los dos cuadros iniciales bajo el umbral, el subtítulo avisa que el mapa aún es inestable y salta a una zona alejada). La marca `×` de siguiente prueba, en cambio, se dibuja directamente sobre la configuración real que evaluó `tune_bayes()` en el paso `k + 1`.

## Referencias

[^bates2024]: Bates, Stephen, Trevor Hastie y Robert Tibshirani. 2024. ["Cross-Validation: What Does It Estimate and How Well Does It Do It?"](https://doi.org/10.1080/01621459.2023.2197686) *Journal of the American Statistical Association* 119 (546): 1434–1445. [Scholar](https://scholar.google.com/scholar_lookup?title=Cross-Validation%3A+What+Does+It+Estimate+and+How+Well+Does+It+Do+It%3F&doi=10.1080%2F01621459.2023.2197686)

[^bergstra2012]: Bergstra, James y Yoshua Bengio. 2012. ["Random Search for Hyper-Parameter Optimization."](http://jmlr.org/papers/v13/bergstra12a.html) *Journal of Machine Learning Research* 13 (10): 281–305. [Scholar](https://scholar.google.com/scholar_lookup?title=Random+Search+for+Hyper-Parameter+Optimization&author=Bergstra&publication_year=2012)

[^biecek2021]: Biecek, Przemysław y Tomasz Burzykowski. 2021. [*Explanatory Model Analysis: Explore, Explain, and Examine Predictive Models*.](https://doi.org/10.1201/9780429027192) Boca Raton, FL: CRC Press. [Scholar](https://scholar.google.com/scholar_lookup?title=Explanatory+Model+Analysis%3A+Explore%2C+Explain%2C+and+Examine+Predictive+Models&doi=10.1201%2F9780429027192)

[^bischl2023]: Bischl, Bernd, Martin Binder, Michel Lang, Tobias Pielok, Jakob Richter, Stefan Coors, Janek Thomas, et al. 2023. ["Hyperparameter Optimization: Foundations, Algorithms, Best Practices, and Open Challenges."](https://doi.org/10.1002/widm.1484) *WIREs Data Mining and Knowledge Discovery* 13 (2): e1484. [Scholar](https://scholar.google.com/scholar_lookup?title=Hyperparameter+Optimization%3A+Foundations%2C+Algorithms%2C+Best+Practices%2C+and+Open+Challenges&doi=10.1002%2Fwidm.1484)

[^brown2018]: Brown, Caitlin, Martin Ravallion y Dominique van de Walle. 2018. ["A Poor Means Test? Econometric Targeting in Africa."](https://doi.org/10.1016/j.jdeveco.2018.05.004) *Journal of Development Economics* 134: 109–124. [Scholar](https://scholar.google.com/scholar_lookup?title=A+Poor+Means+Test%3F+Econometric+Targeting+in+Africa&doi=10.1016%2Fj.jdeveco.2018.05.004)

[^cawley2010]: Cawley, Gavin C. y Nicola L. C. Talbot. 2010. ["On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation."](http://jmlr.org/papers/v11/cawley10a.html) *Journal of Machine Learning Research* 11 (70): 2079–2107. [Scholar](https://scholar.google.com/scholar_lookup?title=On+Over-fitting+in+Model+Selection+and+Subsequent+Selection+Bias+in+Performance+Evaluation&author=Cawley&publication_year=2010)

[^gobcl2015]: Gobierno de Chile. 2015. ["Conoce el Registro Social de Hogares que desde enero de 2016 reemplazará a la Ficha de Protección Social."](https://www.gob.cl/noticias/conoce-el-registro-social-de-hogares-que-desde-enero-de-2016-reemplazara-a-la-ficha-de-proteccion-social/) Portal gob.cl. Comunicación oficial.

[^grosh1995]: Grosh, Margaret E. y Judy L. Baker. 1995. [*Proxy Means Tests for Targeting Social Programs: Simulations and Speculation*.](https://doi.org/10.1596/0-8213-3313-5) Living Standards Measurement Study Working Paper 118. Washington, DC: World Bank. [Scholar](https://scholar.google.com/scholar_lookup?title=Proxy+Means+Tests+for+Targeting+Social+Programs%3A+Simulations+and+Speculation&doi=10.1596%2F0-8213-3313-5)

[^hutter2014]: Hutter, Frank, Holger Hoos y Kevin Leyton-Brown. 2014. ["An Efficient Approach for Assessing Hyperparameter Importance."](https://proceedings.mlr.press/v32/hutter14.html) En *Proceedings of the 31st International Conference on Machine Learning*, 754–762. PMLR 32 (1). [Scholar](https://scholar.google.com/scholar_lookup?title=An+Efficient+Approach+for+Assessing+Hyperparameter+Importance&author=Hutter&publication_year=2014)

[^jones1998]: Jones, Donald R., Matthias Schonlau y William J. Welch. 1998. ["Efficient Global Optimization of Expensive Black-Box Functions."](https://doi.org/10.1023/A:1008306431147) *Journal of Global Optimization* 13 (4): 455–492. [Scholar](https://scholar.google.com/scholar_lookup?title=Efficient+Global+Optimization+of+Expensive+Black-Box+Functions&doi=10.1023%2FA%3A1008306431147)

[^ke2017]: Ke, Guolin, Qi Meng, Thomas Finley, Taifeng Wang, Wei Chen, Weidong Ma, Qiwei Ye y Tie-Yan Liu. 2017. ["LightGBM: A Highly Efficient Gradient Boosting Decision Tree."](https://papers.nips.cc/paper_files/paper/2017/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html) En *Advances in Neural Information Processing Systems 30*. [Scholar](https://scholar.google.com/scholar_lookup?title=LightGBM%3A+A+Highly+Efficient+Gradient+Boosting+Decision+Tree&author=Ke&publication_year=2017)

[^kuhn2022]: Kuhn, Max y Julia Silge. 2022. ["Iterative Search."](https://www.tmwr.org/iterative-search.html) Cap. 14 en *Tidy Modeling with R*. Sebastopol, CA: O'Reilly Media. [Scholar](https://scholar.google.com/scholar_lookup?title=Tidy+Modeling+with+R&author=Kuhn&publication_year=2022)

[^lundberg2017]: Lundberg, Scott M. y Su-In Lee. 2017. ["A Unified Approach to Interpreting Model Predictions."](https://proceedings.neurips.cc/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html) En *Advances in Neural Information Processing Systems 30*. [Scholar](https://scholar.google.com/scholar_lookup?title=A+Unified+Approach+to+Interpreting+Model+Predictions&author=Lundberg&publication_year=2017)

[^lundberg2020]: Lundberg, Scott M., Gabriel Erion, Hugh Chen, Alex J. DeGrave, Jordan M. Prutkin, Bala G. Nair, Ronit Katz, Jonathan Himmelfarb, Nisha Bansal y Su-In Lee. 2020. ["From Local Explanations to Global Understanding with Explainable AI for Trees."](https://doi.org/10.1038/s42256-019-0138-9) *Nature Machine Intelligence* 2 (1): 56–67. [Scholar](https://scholar.google.com/scholar_lookup?title=From+local+explanations+to+global+understanding+with+explainable+AI+for+trees&doi=10.1038%2Fs42256-019-0138-9)

[^mcbride2018]: McBride, Linden y Austin Nichols. 2018. ["Retooling Poverty Targeting Using Out-of-Sample Validation and Machine Learning."](https://doi.org/10.1093/wber/lhw056) *World Bank Economic Review* 32 (3): 531–550. [Scholar](https://scholar.google.com/scholar_lookup?title=Retooling+Poverty+Targeting+Using+Out-of-Sample+Validation+and+Machine+Learning&doi=10.1093%2Fwber%2Flhw056)

[^mdsf2024]: Ministerio de Desarrollo Social y Familia (MDSF), División de Focalización. 2024. ["Orientaciones para el Cálculo de la Calificación Socioeconómica."](https://www.registrosocial.gob.cl/docs/Orientaciones_para_el_calculo_de_la_Calificacion_Socieconomica.pdf) Junio de 2024. Basado en la Resolución Exenta N.º 082 del 15 de noviembre de 2023. Documento técnico oficial.

[^mdsf2026]: Ministerio de Desarrollo Social y Familia (MDSF), BIDAT. 2026. ["Registro Social de Hogares – Muestra diciembre 2025"](https://bidat.gob.cl/details/ficha/dataset/registro-social-de-hogares-muestra-diciembre-2025) (muestra actualizada, diccionario oficial y documento metodológico) y ["Muestra junio 2026"](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/f78246ba-c9ae-42a7-b4c0-94c36b41738e). Licencia CC BY. Consultado el 26 de diciembre de 2026.

[^probst2019]: Probst, Philipp, Anne-Laure Boulesteix y Bernd Bischl. 2019. ["Tunability: Importance of Hyperparameters of Machine Learning Algorithms."](http://jmlr.org/papers/v20/18-444.html) *Journal of Machine Learning Research* 20 (53): 1–32. [Scholar](https://scholar.google.com/scholar_lookup?title=Tunability%3A+Importance+of+Hyperparameters+of+Machine+Learning+Algorithms&author=Probst&publication_year=2019)

[^ribeiro2016]: Ribeiro, Marco Tulio, Sameer Singh y Carlos Guestrin. 2016. ["\"Why Should I Trust You?\": Explaining the Predictions of Any Classifier."](https://doi.org/10.1145/2939672.2939778) En *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, 1135–1144. [Scholar](https://scholar.google.com/scholar_lookup?title=Why+Should+I+Trust+You%3F+Explaining+the+Predictions+of+Any+Classifier&doi=10.1145%2F2939672.2939778)

[^shahriari2016]: Shahriari, Bobak, Kevin Swersky, Ziyu Wang, Ryan P. Adams y Nando de Freitas. 2016. ["Taking the Human Out of the Loop: A Review of Bayesian Optimization."](https://doi.org/10.1109/JPROC.2015.2494218) *Proceedings of the IEEE* 104 (1): 148–175. [Scholar](https://scholar.google.com/scholar_lookup?title=Taking+the+Human+Out+of+the+Loop%3A+A+Review+of+Bayesian+Optimization&doi=10.1109%2FJPROC.2015.2494218)

[^snoek2012]: Snoek, Jasper, Hugo Larochelle y Ryan P. Adams. 2012. ["Practical Bayesian Optimization of Machine Learning Algorithms."](https://papers.nips.cc/paper_files/paper/2012/hash/05311655a15b75fab86956663e1819cd-Abstract.html) En *Advances in Neural Information Processing Systems 25*. [Scholar](https://scholar.google.com/scholar_lookup?title=Practical+Bayesian+Optimization+of+Machine+Learning+Algorithms&author=Snoek&publication_year=2012)

[^turner2021]: Turner, Ryan, David Eriksson, Michael McCourt, Juha Kiili, Eero Laaksonen, Zhen Xu e Isabelle Guyon. 2021. ["Bayesian Optimization Is Superior to Random Search for Machine Learning Hyperparameter Tuning: Analysis of the Black-Box Optimization Challenge 2020."](https://proceedings.mlr.press/v133/turner21a.html) En *Proceedings of the NeurIPS 2020 Competition and Demonstration Track*, 3–26. PMLR 133. [Scholar](https://scholar.google.com/scholar_lookup?title=Bayesian+Optimization+Is+Superior+to+Random+Search+for+Machine+Learning+Hyperparameter+Tuning&author=Turner&publication_year=2021)
