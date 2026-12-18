---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Extender mi tesis en 3 cucharadas (parte III): seguir la trayectoria escolar después de perder la escuela"
subtitle: "Observo más dificultades de avance y más ausencias prolongadas de matrícula en escuelas que pierden oferta; al descontar el mismo rezago previo o comparar cada escuela consigo misma, la brecha se reduce y cruza cero."
date: 2026-10-23 10:00:00 -0300
categories: [datos, educacion, politica-publica]
tags: [educacion, cierre-escolar, trayectorias, mineduc, datos-administrativos, politica-publica]
description: "Trayectorias escolares tras la pérdida de una escuela en Chile (2005–2026): avance de curso, matrícula observada, escalera de selección previa y límites de la comparación."
excerpt: "Comparo trayectorias escolares entre 2005 y 2026 tras la pérdida de una escuela en Chile. Reviso el avance de curso, dos años sin matrícula y cómo la brecha se reduce al descontar desventajas previas."
author: clabra
lang: es
ref: costos-cierre-escolar-trayectorias
permalink: /datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/
math: true
toc: true
toc_sticky: true
comments: true
author_profile: true
ai_disclosure:
  level: some_ai
  components:
    text: assisted
    hero: generated
    audio: generated
last_modified_at: 2026-12-12 13:30:00 -0300
header:
  teaser: /assets/images/heroes-v2/costos-cierre-escolar-trayectorias/teaser-1280x720.webp
  og_image: /assets/images/heroes-v2/costos-cierre-escolar-trayectorias/og-1200x630.webp
  og_image_alt: "Estudiantes y pupitres recorren caminos ramificados desde una escuela cerrada hacia distintas escuelas, como metáfora de una transición educativa incierta."
  overlay_image: /assets/images/heroes-v2/costos-cierre-escolar-trayectorias/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/costos-cierre-escolar-trayectorias/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser_mobile: /assets/images/heroes-v2/costos-cierre-escolar-trayectorias/teaser-mobile-640x360.webp
visual_id: costos-cierre-escolar-trayectorias
editorial_contract: societal-contribution-v1
table_contract: explicit-v1
distribution:
  social: false
  republish: []
  skip_reason: "Diffusion deferred by author."
audio:
  duracion_s: 768
  fecha: "2026-11-10"
  generador: NotebookLM (Google)
  voces: 2
  idioma: es
  plataformas:
    - nombre: Spotify
      url: https://open.spotify.com/episode/4VIIXt7nDk8RwrtkqEVVZ7
    - nombre: Apple Podcasts
      url: https://podcasts.apple.com/cl/podcast/id6811713988
published: true
f2_complete: true
publication_authorized: true
scientific_status: DESCRIPTIVE_ONLY
readiness: READY_FOR_PUBLICATION
---

<!-- SCIENTIFIC_STATUS: DESCRIPTIVE_ONLY; READINESS: READY_FOR_PUBLICATION; F2_COMPLETE: true; PUBLICATION_AUTHORIZED: true. -->
<!-- scientific-state: DESCRIPTIVE_ONLY -->
<!-- publication-readiness: READY_FOR_PUBLICATION -->

{% include thesis-series-nav.html current=3 %}

{% include thesis-takeaway.html
  lang="es"
  gloss_hint=true
  lead="Tras perder su escuela, los estudiantes muestran más atraso y ausencias de matrícula que pares comparables, pero al descontar el rezago previo la brecha se reduce y cruza cero."
  c1="**Progresión:** la falta de avance sube +5,92 puntos (2016–2025), pero cae al descontar desventajas previas."
  c2="**Ausencias:** entre 35,3 % y 45,3 % de quienes salen un año reaparece al siguiente; dos años seguidos suman +1,26 puntos."
  c3="**Límite:** al comparar cada escuela consigo misma o restar el rezago previo, la diferencia no se distingue de cero."
  annex_url="/datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/anexo-metodologico/"
  annex_label="Anexo metodológico III"
%}

Cuando una escuela deja de ofrecer sus cursos, conseguir otra vacante no resuelve toda la transición: importa que cada estudiante siga matriculado y avance al curso esperado. En los registros escolares chilenos entre 2005 y 2026, quienes estudiaban en establecimientos que perdieron su oferta muestran peores resultados posteriores que pares comparables. **Esa desventaja ya existía antes del evento y se achica de manera ordenada a medida que se controla la selección previa.** El análisis documenta una brecha real en las trayectorias observadas; no permite medir qué fracción se debe a perder la escuela. <!-- CLAIM: P3-01 -->

La literatura previa motiva medir progresión, continuidad y escuelas receptoras por separado, aunque no identifica este contraste chileno: en Chile, Grau, Hojman y Mizala (2018[^grau2018]) estudian deserción y repitencia tras cierres y Elacqua y colaboradores (2012[^elacqua2012]) muestran escasez de alternativas cercanas para familias vulnerables; fuera del país, Engberg y colaboradores (2012[^engberg2012]), Brummet (2014[^brummet2014]) y Beuchert y colaboradores (2018[^beuchert2018]) documentan perturbaciones iniciales acotadas o costos modestos en receptoras.

El [anexo metodológico]({{ '/datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/anexo-metodologico/' | relative_url }}) conserva definiciones completas, tablas de cobertura, pruebas de sensibilidad y replicación en Python, R y Julia; las tres cucharadas se entienden sin abrirlo.

Llamo **G al primer año en que la escuela de origen ya no registra matrícula**. El seguimiento parte de estudiantes matriculados un año antes (G−1) en establecimientos identificados con la {% include gloss-term.html term="regla de cierre inferido (D2)" def="Criterio que clasifica una pérdida de oferta solo cuando un colegio deja de registrar matrícula y el traslado de sus estudiantes no corresponde a una continuidad administrativa encubierta bajo otro código." example="Si el 80 % del alumnado aparece junto al año siguiente en un mismo colegio vecino, D2 lo descarta como posible fusión o cambio de código en vez de cierre." %}. El pareo principal empareja alumnos del mismo año, región, dependencia, ruralidad, tipo de enseñanza, curso, género y edad basales, excluyendo controles de la misma comuna y nivel. Eso evita comparaciones dispares a simple vista, pero **no iguala el tamaño escolar —las escuelas que cierran son mucho más pequeñas— ni circunstancias familiares o territoriales no observadas**. <!-- CLAIM: P3-02 -->

Separo la era histórica (2005–2015) de la era moderna (2016–2025) porque cambia la regla documental para reconocer pérdida de oferta y el corte de 2016 coincide con la Ley 20.845 de Inclusión Escolar y el despliegue gradual del Sistema de Admisión Escolar (SAE). **No combino ambas eras ni leo su diferencia como evolución temporal.** Un código desaparecido en registros del Ministerio de Educación[^mineduc-matricula] *no equivale por sí solo a cierre jurídico* ni descarta traslado de sede, y la clasificación histórica usa información posterior a G. Cada desenlace conserva su propia ventana de seguimiento. <!-- CLAIM: P3-03 -->

**Cómo leer las cifras.** Si una tasa es 12 % y otra 10 %, su diferencia es de 2 puntos porcentuales (pp), no un alza relativa de 2 %. Los intervalos pareados reflejan variación entre escuelas mediante remuestreo: uso 98,75 % para los cuatro agregados principales de dos años y 95 % para cada cohorte anual. Miden incertidumbre muestral bajo el procedimiento elegido; no cubren sesgos de clasificación ni selección previa. <!-- CLAIM: P3-04 -->
{: .notice--info}

## Cucharada 1: ¿avanzaron al curso esperado?

Conservar la matrícula no basta si el cambio de escuela viene acompañado de atraso o interrupción. Para evaluar el avance escolar tomé a estudiantes de educación regular desde primero básico hasta segundo medio, con grado inicial interpretable en G−1, y verifiqué si en G+1 aparecían al menos dos cursos por encima del inicial. La medida registra **falta de avance escolar observado** cuando no hay matrícula enlazable o cuando el grado válido queda bajo ese umbral. Si existe matrícula pero el grado es ambiguo, no se cuenta como fracaso: queda sin clasificar y se evalúa con cotas específicas. <!-- CLAIM: P3-05 -->

El contraste pareado compara niveles posteriores dentro de grupos equivalentes en las ocho variables basales; no resta una brecha previa. En el panel hasta 2024 (figuras siguientes), la falta de avance observado marcó **+9,58 pp** en 2005–2015 (IC 98,75 % de +6,83 a +15,87; 61.597 observaciones tratadas y 1.143.559 controles) y **+4,98 pp** en 2016–2024 (IC de +2,65 a +8,16; 9.242 y 181.532 observaciones). Como una persona puede aparecer en más de una cohorte, los conteos reflejan *observaciones estudiante-cohorte y no personas únicas*. <!-- CLAIM: P3-06 --> <!-- CLAIM: P3-07 -->

El promedio oculta variación entre años: en las 20 cohortes de 2005 a 2024 varias estimaciones cruzan cero (por ejemplo, 2017 con +1,96 pp, IC 95 % de −1,64 a +8,09, y 2024 con +1,90, IC de −2,19 a +8,62). **Un intervalo anual que cruza cero no demuestra igualdad; muestra que ese año es impreciso para fijar una dirección única.** <!-- CLAIM: P3-08 -->

{% assign reset_figure = site.data.tesis_reset_figures["post3-grade_progression_or_lag-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset" %}

{% assign reset_figure = site.data.tesis_reset_figures["post3-grade_progression_or_lag-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset" %}

Al incorporar la Matrícula Oficial 2026, la serie moderna suma 29 cierres confirmados en G = 2025 bajo D1 y D2 (15 escuelas con cohortes regulares clasificables) y el agregado 2016–2025 sube a **+5,92 pp** (IC 98,75 % de +3,29 a +8,53; 133 escuelas y 11.169 observaciones tratadas; 13,61 % frente a 7,69 % en controles). Dos cautelas condicionan esta cifra. Primero, depende en buena medida de la cohorte **provisional G = 2025**, que marca +11,58 pp (IC 95 % de +4,55 a +17,73; 1.522 observaciones, un 13,6 % del total) y solo se observa con el archivo 2026, donde una matrícula tardía aparece como falta de enlace: **sin ella, el agregado moderno queda cerca de +5,0 pp**. Segundo, la extensión relajó el filtro mínimo de controles por celda respecto de las figuras hasta 2024, sumando 405 observaciones tratadas en 2016–2024 (detallado en el anexo). <!-- CLAIM: P3-23 -->

Para evaluar los grados ambiguos sin supuestos distribucionales, fijé la población basal y calculé {% include gloss-term.html term="cotas de Manski" def="Rango que delimita los valores mínimos y máximos compatibles con los datos faltantes sin asumir nada sobre cómo se comportaron los casos no observados." example="Si 2 % de los alumnos tiene grado ambiguo, se calcula la brecha suponiendo primero que todos avanzaron y luego que ninguno avanzó." %}. En el panel hasta 2024, asignar esos casos a ambos extremos arroja +6,00 a +12,90 pp en 2005–2015 y +3,02 a +7,19 pp en 2016–2024. Las cotas no son intervalos de confianza ni deben rodear el punto anterior porque mantienen una población basal más amplia; **confirman que los grados ambiguos no explican por sí solos el signo positivo posterior**. <!-- CLAIM: P3-09 -->

## Cucharada 2: ¿quién deja de aparecer en la matrícula durante dos años?

Perder el rastro administrativo de un estudiante durante dos años consecutivos constituye una alerta operativa concreta. Para evitar confundir egreso normal con ausencia, restringí la muestra inicial a estudiantes de primero básico a primero medio y definí **dos años sin matrícula observada** como la falta de cualquier registro enlazable tanto en G+1 como en G+2. Un solo registro válido en cualquiera de esos dos años basta para descartar la alerta. <!-- CLAIM: P3-10 -->

En las figuras siguientes, el contraste agregado alcanzó **+1,94 pp** en 2005–2015 (IC 98,75 % de +1,32 a +2,83; 58.960 observaciones tratadas y 1.087.452 controles) y **+1,13 pp** en 2016–2023 (IC 98,75 % de +0,23 a +2,56; 7.879 y 155.145 observaciones). En ese panel la cohorte 2024 quedó fuera porque aún faltaba su segundo año posterior. <!-- CLAIM: P3-11 --> <!-- CLAIM: P3-12 -->

Una brecha de 1,94 pp equivale a cerca de dos registros adicionales sin matrícula por cada cien observaciones iniciales respecto del grupo comparable; no es una tasa por escuela cerrada ni identifica personas. Además, **no aparecer en el panel no equivale a abandono escolar**: puede reflejar estudios fuera del sistema cubierto, fallas de enlace o, en estudiantes migrantes que ingresan con Identificador Provisorio Escolar (IPE) y luego obtienen RUT, un cambio de identificador administrativo que interrumpe el seguimiento longitudinal. <!-- CLAIM: P3-13 -->

La serie anual tampoco es uniforme: en 2020 marca −0,50 pp (IC 95 % de −1,56 a +1,55) y en 2023 llega a −1,12 pp (IC 95 % de −1,60 a −0,40). **El agregado resume un promedio ponderado entre cohortes, no una ley de cada año**, y el signo de 2023 tampoco demuestra protección. <!-- CLAIM: P3-14 -->

{% assign reset_figure = site.data.tesis_reset_figures["post3-persistent_nonenrollment_two_years-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset" %}

{% assign reset_figure = site.data.tesis_reset_figures["post3-persistent_nonenrollment_two_years-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset" %}

Con la Matrícula Oficial 2026 se completa la ventana para la cohorte G = 2024 (+2,87 pp, IC 95 % de −1,51 a +7,81; 13 escuelas) y el agregado moderno 2016–2024 llega a **+1,26 pp** (IC 98,75 % de +0,26 a +2,50; 118 escuelas y 8.792 observaciones tratadas; 3,25 % frente a 1,99 % en controles), en línea con el +1,13 previo (el alza de 356 observaciones en 2016–2023 obedece a la misma ampliación de soporte del anexo). <!-- CLAIM: P3-24 -->

Para vigilar también la cohorte provisional G = 2025 sin censurar su segundo año, calculé una alerta temprana de un año sin matrícula (ausencia en G+1), que arroja +3,25 pp en 2016–2025 (IC 95 % de +1,32 a +5,22; 6,08 % frente a 2,83 %; +8,93 en G = 2025). Sin embargo, el seguimiento empírico confirma por qué dos años consecutivos son el estándar: entre los estudiantes expuestos ausentes en G+1, un **35,3 % en la era moderna** (25,7 % general) y un **45,3 % en la histórica** (42,9 % general) reaparece matriculado en G+2. **Medir solo un año sobrestimaría la ausencia prolongada.** <!-- CLAIM: P3-25 -->

Sobre la no escolarización real fuera del panel (hasta 2023), las cotas van de −2,82 a +4,76 pp en 2005–2015 y de −1,76 a +2,89 pp en 2016–2023. Como admiten ambos signos, **las cifras administrativas justifican activar comprobaciones de seguimiento, pero no equivalen a una cuenta de abandono escolar**. <!-- CLAIM: P3-20 -->

{% assign reset_figure = site.data.tesis_reset_figures["post3-sensitivity-bounds"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset/sensitivity" %}

## Cucharada 3: ¿qué cambia al exigir una comparación más rigurosa?

La pregunta decisiva es si las escuelas que pierden oferta ya presentaban peores trayectorias antes de cerrar. Al revisar la continuidad de matrícula entre G−2 y G−1 en 19 cohortes (2006–2024), **las 15 cohortes con ambas tasas públicas muestran menor continuidad previa en las escuelas que después perderían oferta** (diferencias descriptivas sin ajuste de 0,1 a 8,2 puntos; cuatro cohortes tienen una tasa reservada por privacidad). Esa señal *cuestiona que los grupos fueran intercambiables antes de G*, aunque no distingue entre vulnerabilidad preexistente, cambio de composición o anticipación. <!-- CLAIM: P3-15 -->

Para descontar una desventaja estable en el pareo hasta 2024, comparé la brecha de la generación próxima al cierre (partida en G−1) con la de una generación anterior de las mismas escuelas (partida en G−4) bajo horizontes equivalentes. Esta {% include gloss-term.html term="diferencias en diferencias (DiD)" def="Comparación que resta a la brecha posterior al cierre la brecha que ya existía entre las mismas escuelas en una generación anterior." example="Si las escuelas que luego cerraron ya tenían 4 puntos más de rezago antes y 5 puntos después, el cambio neto es de 1 punto." %} puede eliminar desventajas fijas, pero no corrige tendencias cambiantes (Roth et al. 2023[^roth2023]). <!-- CLAIM: P3-16 -->

{% assign reset_figure = site.data.tesis_reset_figures["post3-anticipation-grade_progression_or_lag-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset/anticipation" %}

{% assign reset_figure = site.data.tesis_reset_figures["post3-anticipation-grade_progression_or_lag-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset/anticipation" %}

En los cuatro contrastes pareados entre generaciones (con IC 95 % por remuestreo escolar; la era histórica parte en 2008 para observar la generación previa), **tres intervalos cruzan cero** y en la era moderna la brecha de progresión cae a **+0,40 puntos** (IC 95 % de −1,74 a +2,50). Los intervalos diagnósticos con agrupamiento bidireccional escuela-estudiante entregan un veredicto similar (+0,90 a +7,81; −1,78 a +2,58; −0,31 a +1,20 y −0,49 a +1,05, con advertencia de precisión débil). Incluso el valor histórico positivo (+4,36 puntos) no autoriza lectura causal por las diferencias previas no resueltas. <!-- CLAIM: P3-16 -->

| Desenlace | Era y cohortes | DiD entre generaciones (pp) | IC 95 % escolar |
|---|---|---:|---:|
| Falta de progresión observada | Histórica, 2008–2015 | +4,36 | +2,07 a +8,60 |
| Falta de progresión observada | Moderna, 2016–2024 | +0,40 | −1,74 a +2,50 |
| Dos años sin matrícula observada | Histórica, 2008–2015 | +0,45 | −0,30 a +1,23 |
| Dos años sin matrícula observada | Moderna, 2016–2023 | +0,28 | −0,47 a +1,14 |
{: .table--compact .table--scroll}

{% assign reset_figure = site.data.tesis_reset_figures["post3-sensitivity-did"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset/sensitivity" %}

La definición del evento también modifica la composición de la muestra. En la era moderna hasta 2024, pasar de la regla depurada D2 a la regla más amplia D1 mueve la falta de progresión de +4,98 a +1,88 puntos y dos años sin registro de +1,13 a +0,33. Sin embargo, al restringir a la muestra común **ambas reglas coinciden exactamente (+4,96 y +1,11)** de forma mecánica porque comparten exposición y desenlace; en la era histórica D1 y D2 seleccionan los mismos episodios. <!-- CLAIM: P3-17 -->

{% assign reset_figure = site.data.tesis_reset_figures["post3-sensitivity-d1-d2"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset/sensitivity" %}

Algunas variantes pareadas —como reincorporar controles locales o tres de cuatro filtros de escuelas receptoras— se calculan pero quedan reservadas para evitar reconstruir grupos pequeños por diferencia entre tablas. Dar igual peso a cada cohorte mantiene signos positivos puntuales sin intervalos propios, y las subventanas pandémicas son exploratorias sin identificar un efecto específico de la pandemia. <!-- CLAIM: P3-17 --> <!-- CLAIM: P3-22 -->

### Reconciliación de diseños y escalera de selección (2016–2025)

Para contrastar la serie moderna con Matrícula Oficial 2026 fuera del pareo exacto, estimé un modelo a nivel escuela-cohorte (N = 71.596, ponderado por estudiantes) con {% include gloss-term.html term="efectos fijos" def="Controles estadísticos que descuentan diferencias promedio estables entre grupos aditivos —cohorte-región y dependencia-ruralidad— antes de estimar la brecha." example="Así se descuenta el promedio de cada región en cada año y el promedio de cada combinación de dependencia y zona urbana o rural." %} de cohorte-región y dependencia-ruralidad más edad media, proporción de mujeres, curso promedio y tamaño escolar (cuyo desbalance previo es fuerte: SMD de −1,11). Como la concentración de matrícula deja ≈ 46 escuelas efectivas (Kish), complementé los errores estándar agrupados con {% include gloss-term.html term="bootstrap por conglomerados" def="Método de remuestreo que recalcula la estimación miles de veces asignando pesos aleatorios a escuelas completas, en vez de tratar a cada estudiante como independiente." example="Sirve para no exagerar la precisión cuando hay miles de estudiantes concentrados en pocas decenas de escuelas." %} de seis puntos (MacKinnon y Webb 2017[^mackinnonwebb2017]; Webb 2023[^webb2023]). <!-- CLAIM: P3-26 -->

Como verificación de código, la **replicación computacional** en Python (*pyfixest*), R (*fixest*) y Julia (*FixedEffectModels.jl*) produce el mismo resultado hasta la cuarta decimal: **+4,22 pp** (+4,2176 exacto; diferencia 0,0000; error estándar 0,96 y p de bootstrap ≤ 0,0005, mínimo alcanzable con 1.999 réplicas, por escuela o por comuna). También coincide en la alerta de un año (+2,75 pp; p ≤ 0,001) y en dos años sin matrícula 2016–2024 (+1,43 pp; p ≤ 0,011). **Esto valida el cálculo, no la causalidad.** Reincorporar todos los controles locales dentro de este diseño de efectos fijos —una sensibilidad a controles locales frente a posible {% include gloss-term.html term="interferencia entre escuelas cercanas (SUTVA)" def="Supuesto según el cual el resultado de una escuela de comparación no se altera por el cierre de una vecina y el tratamiento representa el mismo tipo de episodio en todas partes." example="Si un colegio vecino recibe de golpe a decenas de estudiantes desplazados, deja de ser un control completamente ajeno al cierre." %}— deja el contraste en +4,04 pp (p ≤ 0,0005). <!-- CLAIM: P3-27 -->

Aquí aparece una contradicción aparente que conviene resolver de frente. Al restar el rezago previo del modelo de efectos fijos (placebo de +0,95 pp, p = 0,005), la brecha baja solo de +4,22 a +3,32 pp (p ≤ 0,0005), mientras el DiD pareado entre generaciones caía a +0,40 pp. **Ambas cifras no se contradicen porque restaban variables distintas.** El placebo de +0,95 pp mide repitencia condicional de un año (G−2 a G−1) entre alumnos matriculados ambos años y excluye ausencias (5,06 % frente a 2,85 %), mientras el desenlace principal mide falta de progresión a dos años (G−1 a G+1) incluyendo ausencias del registro (13,73 % frente a 7,38 %). Al restar el **mismo desenlace a dos años** en cohortes anteriores de las mismas escuelas, el placebo ya es de +2,65 pp (g − 2) o +2,18 pp (g − 3) y la brecha restante **se comprime hasta cruzar cero**. <!-- CLAIM: P3-28 -->

La **escalera de cinco escalones en muestra común** (70.916 escuela-cohortes y 132 escuelas D2 con cohortes previas completas) muestra esa compresión ordenada:

| Escalón en muestra común (2016–2025, 132 escuelas D2) | Brecha (pp) | IC 95 % (WCB p) | Qué descuenta |
|---|---:|---:|---|
| 1. Diferencia bruta sin ajustar (ref. pareo: +5,92) | +6,35 | — | Ningún control (13,73 % frente a 7,38 %). |
| 2. Efectos fijos escuela-cohorte (completa: +4,22) | +4,20 | +2,32 a +6,07 (p ≤ 0,0005) | Región, año, dependencia, ruralidad y tamaño. |
| 3. FE menos repitencia condicional 1 año (completa: +3,32) | +3,27 | +1,37 a +5,16 (p ≤ 0,0005) | Solo repitencia entre matriculados (sin ausencias). |
| 4. FE menos falta de progresión 2 años en g − 2 | +1,56 | −0,32 a +3,43 (p = 0,130) | Mismo desenlace previo (placebo +2,65 pp); cruza cero. |
| 5. FE menos falta de progresión 2 años en g − 3 | +2,01 | −0,10 a +4,13 (p = 0,073) | Mismo desenlace previo (placebo +2,18 pp); ref. DiD pareado +0,40. |
{: .table--compact .table--scroll}

Para aislar la dinámica dentro de los mismos establecimientos D2, estimé un {% include gloss-term.html term="estudio de eventos intra-escuela" def="Diseño que compara generaciones anteriores y posteriores dentro de los mismos establecimientos que terminan cerrando, usando a las escuelas que cierran más tarde como referencia." example="Permite ver si el atraso ya venía subiendo tres o cinco años antes de que el colegio perdiera su matrícula." %} ponderado por cohortes (Sun y Abraham 2021[^sunabraham2021]; N = 131.126 escuela-cohortes), con referencia en g = −2, la **última cohorte cuyo seguimiento termina antes de G** (en G−1). La cohorte g = −1 se observa en el año G, ya sin su escuela, por lo que cuenta como expuesta y no como anticipación previa. Frente a g = −2, la falta de progresión marca +2,02 pp en g = −1 (IC 95 % de +0,31 a +3,73) y **+1,42 pp** en g = 0 (IC 95 % de −0,17 a +3,01; p = 0,081). **Los períodos estrictamente previos ya muestran pendiente ascendente desde −1,11 pp en g = −5** (+0,33 a +0,37 pp por período; Wald conjunto p = 0,081), en paralelo al vaciamiento previo de la parte II: prolongar esa deriva explica cerca de +0,7 de los +1,42 pp en g = 0, y como el intervalo convencional ya incluye cero, **la sensibilidad a pre-tendencias** (Rambachan y Roth 2023[^rambachan2023], tabla en el anexo) **no deja ningún margen positivo que resista desvíos adicionales**. <!-- CLAIM: P3-29 -->

<figure class="post3-figure data-visualization" id="fig-p3-event-study-and-triangulation-2026">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-es-light-desktop.svg' | relative_url }}" data-light-href="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-es-light-desktop.svg' | relative_url }}" data-dark-href="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-es-dark-desktop.svg' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" srcset="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-es-light-mobile.svg' | relative_url }}" data-light-srcset="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-es-light-mobile.svg' | relative_url }}" data-dark-srcset="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-es-dark-mobile.svg' | relative_url }}">
      <img class="post3-theme-image" width="805" height="330" src="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-es-light-desktop.svg' | relative_url }}" data-light-src="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-es-light-desktop.svg' | relative_url }}" data-dark-src="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-es-dark-desktop.svg' | relative_url }}" alt="Figura en dos paneles sobre falta de progresión escolar 2016–2025. Panel A: estudio de eventos intra-escuela D2 con referencia en g = −2 (última cohorte previa a G), deriva desde −1,11 en g = −5, cohorte g = −1 observada en G en +2,02 y cohorte g = 0 en +1,42 con intervalo que cruza cero. Panel B: tres bloques separados por tipo de intervalo; estimaciones con IC desde pareo (+5,92), FE en tres programas (+4,22), controles locales (+4,04), FE menos repitencia 1 año (+3,32), FE menos progresión previa en g − 3 (+2,01) y DiD pareado (+0,40); rango de imputación extrema FE (+2,12 a +6,52); y conjunto de Manski sin ajuste (+4,85 a +8,62 pp)." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Estudio de eventos intra-escuela y escalera de especificaciones 2016–2025.</strong> Panel A: Sun y Abraham (2021) dentro de escuelas D2 con referencia en g = −2, última cohorte cuyo seguimiento termina antes de G (g = −1 se observa en el año G, ya sin su escuela; cuenta como expuesta). Panel B: tres bloques separados por tipo de intervalo: (1) estimaciones con IC desde pareo exacto (+5,92 pp), FE replicados (+4,22), controles locales (+4,04), FE menos repitencia 1 año (+3,32), FE menos el mismo desenlace en g − 3 (+2,01) y DiD pareado (+0,40); (2) rango puntual de imputación extrema FE (+2,12 a +6,52 pp); y (3) conjunto identificado de Manski sin ajuste (+4,85 a +8,62 pp).
    <span class="figure-source">Datos: Registros de Matrícula MINEDUC 2004–2026 y replicación en Python, R y Julia.</span>
    <span class="figure-data"><a href="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026.csv' | relative_url }}">Tabla de datos (CSV)</a> · <a href="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-es-light-desktop.png' | relative_url }}">PNG claro</a> · <a href="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-es-dark-desktop.png' | relative_url }}">PNG oscuro</a></span>
  </figcaption>
</figure>

Los dos bloques inferiores del Panel B acotan grados ambiguos en 2016–2025 sobre estimandos distintos. Las **cotas de Manski sin ajuste** (+4,85 a +8,62 pp; Manski 2003[^manski2003]) enmarcan la diferencia bruta (+6,35 pp), por lo que su extremo inferior (+4,85) supera la estimación condicional FE (+4,22). Los **escenarios de imputación extrema bajo FE** (+2,12 a +6,52 pp) evalúan los mismos extremos dentro de la regresión ajustada, sin ser cotas formales de Manski. Ninguno elimina la selección previa. <!-- CLAIM: P3-30 -->

### Una mirada secundaria a asistencia y notas

Entre estudiantes con registro válido en G−1 y G+1 (panel hasta 2024), comparé el cambio en asistencia y notas. Es una lectura exploratoria condicionada a seguir observado: la cobertura de casos completos está en 65–70 % en expuestos históricos frente a 85–90 % en controles, y en 70–75 % frente a 90–95 % en la era moderna (bandas de cinco puntos por resguardo; las variantes sin ceros de asistencia quedan reservadas). <!-- CLAIM: P3-21 -->

| Indicador y unidad | 2005–2015: diferencia de cambios [IC 95 %] | 2016–2024: diferencia de cambios [IC 95 %] |
|---|---:|---:|
| Asistencia, puntos porcentuales | −0,31 [−0,73; +0,12] | −2,13 [−4,89; −0,08] |
| Promedio de notas, escala 1–7 | −0,092 [−0,114; −0,068] | −0,041 [−0,093; +0,014] |
{: .table--compact .table--scroll}

En suma, **mientras más exigente es el control por trayectoria previa dentro de las mismas escuelas, más se achica la brecha y menos se distingue de cero**. *Replicar una regresión en tres programas valida el código, no el contrafactual.*

## Lo que aprendí y lo que falta

La evidencia deja tres conclusiones. **Primero, la falta de avance observado es mayor en niveles posteriores** (+5,92 pp en el pareo 2016–2025 —cerca de +5,0 sin la cohorte provisional G = 2025— y +4,22 con efectos fijos), y las cotas por grados ambiguos conservan signo positivo. **Segundo, dos años sin matrícula suman +1,26 pp en 2016–2024, pero las cotas de no escolarización real admiten ambos signos** y entre 35,3 % y 45,3 % de los expuestos ausentes un año reaparece al siguiente. **Tercero, al descontar el mismo desenlace previo a dos años o comparar cada escuela consigo misma, la brecha cae al rango de +0,40 a +2,01 pp y sus intervalos cruzan cero, impidiendo atribuirla al cierre.** <!-- CLAIM: P3-18 -->

En política pública, estos resultados **respaldan protocolos tempranos de seguimiento de vacantes y revinculación tras una pérdida de oferta, sin presentar las brechas administrativas como daño atribuible al cierre**. Avanzar hacia inferencia causal exigiría verificar destinos fuera del panel, auditar cambios de identificador y contar con variación institucional que separe el cierre del deterioro previo.

En la [parte IV de esta serie]({{ '/datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/' | relative_url }}) extiendo este seguimiento hacia la educación superior (SIES) para examinar el acceso tras cierres de enseñanza media y los límites muestrales que impiden estimar efectos heterogéneos confiables con pocos liceos cerrados.

*Nota de revisión (2026-12-13):* edición revisada que integra Matrícula Oficial 2026, reconcilia los diseños DiD en muestra común y verifica los modelos en Python, R y Julia (cifras anteriores no comparables; el episodio de podcast refleja la edición del 2026-10-17). <!-- CLAIM: P3-19 -->

## Referencias

[^beuchert2018]: Beuchert, Louise, Maria Knoth Humlum, Helena Skyt Nielsen y Nina Smith. 2018. ["The Short-Term Effects of School Consolidation on Student Achievement: Evidence of Disruption?"](https://doi.org/10.1016/j.econedurev.2018.05.004) *Economics of Education Review* 65: 31–47. [Scholar](https://scholar.google.com/scholar_lookup?title=The+short-term+effects+of+school+consolidation+on+student+achievement%3A+Evidence+of+disruption%3F&doi=10.1016%2Fj.econedurev.2018.05.004)

[^brummet2014]: Brummet, Quentin. 2014. ["The Effect of School Closings on Student Achievement."](https://doi.org/10.1016/j.jpubeco.2014.06.010) *Journal of Public Economics* 119: 108–124. [Scholar](https://scholar.google.com/scholar_lookup?title=The+effect+of+school+closings+on+student+achievement&doi=10.1016%2Fj.jpubeco.2014.06.010)

[^elacqua2012]: Elacqua, Gregory, Matías Martínez, Humberto Santos y Daniela Urbina. 2012. ["School Closures in Chile: Access to Quality Alternatives in a School Choice System."](http://www.scielo.cl/pdf/ede/v39n2/art05.pdf) *Estudios de Economía* 39 (2): 179–202. [DOI](https://doi.org/10.4067/S0718-52862012000200005) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closures+in+Chile%3A+Access+to+quality+alternatives+in+a+school+choice+system&doi=10.4067%2FS0718-52862012000200005)

[^engberg2012]: Engberg, John, Brian Gill, Gema Zamarro y Ron Zimmer. 2012. ["Closing Schools in a Shrinking District: Do Student Outcomes Depend on Which Schools Are Closed?"](https://doi.org/10.1016/j.jue.2011.10.001) *Journal of Urban Economics* 71 (2): 189–203. [Scholar](https://scholar.google.com/scholar_lookup?title=Closing+schools+in+a+shrinking+district%3A+Do+student+outcomes+depend+on+which+schools+are+closed%3F&doi=10.1016%2Fj.jue.2011.10.001)

[^grau2018]: Grau, Nicolás, Daniel A. Hojman y Alejandra Mizala. 2018. ["School Closure and Educational Attainment: Evidence from a Market-Based System."](http://www.econ.uchile.cl/uploads/publicacion/b5a96b0864935586496a4959e10220c588993d2b.pdf) *Economics of Education Review* 65: 1–17. [DOI](https://doi.org/10.1016/j.econedurev.2018.05.003) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closure+and+educational+attainment%3A+Evidence+from+a+market-based+system&doi=10.1016%2Fj.econedurev.2018.05.003)

[^mackinnonwebb2017]: MacKinnon, James G. y Matthew D. Webb. 2017. ["Wild Bootstrap Inference for Wildly Different Cluster Sizes."](https://doi.org/10.1002/jae.2508) *Journal of Applied Econometrics* 32 (2): 233–254. Referencia sobre inferencia con conglomerados de tamaño muy desigual. [Scholar](https://scholar.google.com/scholar_lookup?title=Wild+Bootstrap+Inference+for+Wildly+Different+Cluster+Sizes&doi=10.1002%2Fjae.2508)

[^manski2003]: Manski, Charles F. 2003. [*Partial Identification of Probability Distributions*](https://doi.org/10.1007/b97478). Springer. [Scholar](https://scholar.google.com/scholar_lookup?title=Partial+Identification+of+Probability+Distributions&doi=10.1007%2Fb97478)

[^mineduc-matricula]: Ministerio de Educación de Chile. s. f. "Matrícula por estudiante." Portal de Datos Abiertos. <https://datosabiertos.mineduc.cl/matricula-por-estudiante-2/>. Los cortes y transformaciones locales constan en el protocolo de la serie; el portal no certifica por sí solo esos archivos.

[^rambachan2023]: Rambachan, Ashesh y Jonathan Roth. 2023. ["A More Credible Approach to Parallel Trends."](https://doi.org/10.1093/restud/rdad018) *The Review of Economic Studies* 90 (5): 2555–2591. Referencia metodológica para evaluar sensibilidad a desvíos de tendencias previas; no reemplaza inferencia formal completa aquí. [Scholar](https://scholar.google.com/scholar_lookup?title=A+More+Credible+Approach+to+Parallel+Trends&doi=10.1093%2Frestud%2Frdad018)

[^roth2023]: Roth, Jonathan, Pedro H. C. Sant’Anna, Alyssa Bilinski y John Poe. 2023. ["What’s Trending in Difference-in-Differences? A Synthesis of the Recent Econometrics Literature."](https://arxiv.org/pdf/2201.01194) *Journal of Econometrics* 235 (2): 2218–2244. Referencia metodológica para evaluar tendencias, no evidencia de identificación en estos datos. [DOI](https://doi.org/10.1016/j.jeconom.2023.03.008) · [Scholar](https://scholar.google.com/scholar_lookup?title=What%E2%80%99s+trending+in+difference-in-differences%3F+A+synthesis+of+the+recent+econometrics+literature&doi=10.1016%2Fj.jeconom.2023.03.008)

[^sunabraham2021]: Sun, Liyang y Sarah Abraham. 2021. ["Estimating Dynamic Treatment Effects in Event Studies with Heterogeneous Treatment Effects."](https://doi.org/10.1016/j.jeconom.2020.09.006) *Journal of Econometrics* 225 (2): 175–199. Referencia del estimador ponderado por cohortes usado en el estudio de eventos intra-escuela. [Scholar](https://scholar.google.com/scholar_lookup?title=Estimating+dynamic+treatment+effects+in+event+studies+with+heterogeneous+treatment+effects&doi=10.1016%2Fj.jeconom.2020.09.006)

[^webb2023]: Webb, Matthew D. 2023. ["Reworking Wild Bootstrap-Based Inference for Clustered Errors."](https://doi.org/10.1111/caje.12661) *Canadian Journal of Economics* 56 (3): 839–858. Referencia de la distribución de pesos de seis puntos usada en el remuestreo por conglomerados. [Scholar](https://scholar.google.com/scholar_lookup?title=Reworking+wild+bootstrap%E2%80%90based+inference+for+clustered+errors&doi=10.1111%2Fcaje.12661)
