---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Anexo de la parte III: definiciones, cobertura, reconciliación de diseños y replicación 2026"
description: "Especificación metodológica, cobertura 2004–2026, conciliación de muestras y diseños DiD, replicación en Python, R y Julia, y análisis de sensibilidad de la parte III."
permalink: /datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/anexo-metodologico/
ref: tesis-post3-anexo-metodologico
lang: es
author: clabra
author_profile: true
math: true
toc: true
toc_sticky: true
table_contract: explicit-v1
last_modified_at: 2026-12-12 13:30:00 -0300
published: true
f2_complete: true
publication_authorized: true
scientific_status: DESCRIPTIVE_ONLY
readiness: READY_FOR_PUBLICATION
---

<!-- SCIENTIFIC_STATUS: DESCRIPTIVE_ONLY; READINESS: READY_FOR_PUBLICATION; F2_COMPLETE: true; PUBLICATION_AUTHORIZED: true. -->

{% include thesis-series-nav.html current=3 %}

El [artículo principal]({{ '/datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/' | relative_url }}) presenta las conclusiones y sus límites en lenguaje directo. Este anexo documenta las definiciones exactas, la cobertura del panel nacional 2004–2026, la conciliación entre muestras y diseños de diferencias en diferencias, la replicación computacional en Python, R y Julia y las pruebas de sensibilidad. Todas las estimaciones de esta revisión son descriptivas: ni la coincidencia entre programas estadísticos ni la inclusión de controles acreditan un efecto causal.

## Qué representa un evento y marco institucional

Llamo **G al primer año en que la escuela de origen ya no registra matrícula**. Un episodio en G identifica una pérdida de oferta inferida desde registros administrativos del Ministerio de Educación, no una resolución jurídica de cierre. La era histórica (2005–2015) clasifica episodios por desaparición sin reaparición observada hasta 2025 más revisión de flujos estudiantiles; la era moderna (2016–2024 en las figuras congeladas, extendida hasta G = 2025 con Matrícula Oficial 2026) incorpora además información anual de estado e identidad del establecimiento.

Además del cambio de regla documental, el corte de 2016 coincide con la implementación de la **Ley 20.845 de Inclusión Escolar** y el despliegue gradual del **Sistema de Admisión Escolar (SAE)**, lo que altera las condiciones de matrícula y competencia entre establecimientos. Por ambas razones no se combinan las eras como una exposición homogénea ni se interpreta su diferencia como una tendencia temporal. La clasificación histórica utiliza información posterior a G y no habría sido aplicable en tiempo real.

La regla más amplia (D1) y la depurada por flujos (D2) evalúan sensibilidad a versiones múltiples del evento. En el inventario histórico ambas reglas entregan los mismos episodios; en la era moderna D2 descarta desapariciones de código donde la concentración de traslados sugiere continuidad administrativa o fusión encubierta.

La literatura chilena sobre cierre y movilidad escolar (Grau et al. 2018) y disponibilidad de alternativas cercanas para familias vulnerables (Elacqua et al. 2012) aporta contexto, pero no identifica el contraste de esta serie.

## Población y diseño pareado principal

La unidad de observación en el diseño pareado es una **observación estudiante–cohorte**, con matrícula inicial en la escuela de origen en G−1. Como una misma persona puede integrar más de una cohorte a lo largo del panel, los conteos acumulados corresponden a observaciones estudiante–cohorte y no necesariamente a personas únicas. Las asignaciones basales ambiguas se excluyen del pareo conservando su diagnóstico de cobertura.

| Decisión | Comparación pareada principal |
|---|---|
| Características de pareo | Año del evento, región, dependencia, ruralidad, código de enseñanza, curso, género y edad basales. |
| Soporte mínimo en las figuras hasta 2024 | Al menos un estudiante tratado y cinco controles por celda, con una escuela tratada y dos de control (umbrales computacionales, no garantías de identificación). |
| Selección de controles (hasta 2024) | Depuración previa de elegibilidad y tope determinista de veinte controles por estudiante tratado. |
| Exposición local | Exclusión de controles de la misma comuna y nivel educativo; su reincorporación se evalúa como sensibilidad. |
| Cierres posteriores | Un evento propio de una escuela de control dentro de la ventana del desenlace la excluye según inventario y calendario, no según el resultado estudiantil. |
| Ponderación | Dentro de cada era, cada celda pesa según los estudiantes tratados con desenlace clasificable. Dar igual peso a cada cohorte constituye una sensibilidad aparte. |
{: .table--compact .table--scroll}

No encontrar una celda comparable estrecha la población efectiva del contraste. La literatura internacional tampoco fija un signo universal: Engberg et al. (2012) observan una caída inicial de asistencia que se atenúa sin efectos adversos en escuelas receptoras; Brummet (2014) documenta costos modestos en receptoras; y Beuchert et al. (2018) registran pérdidas de corto plazo tras consolidaciones en Dinamarca. Ninguno de esos trabajos valida el pareo en esta serie.

## Dos desenlaces que no son intercambiables

| Desenlace | Población inicial (G−1) | Observación posterior | Qué no demuestra |
|---|---|---|---|
| Falta de progresión escolar observada | Primero básico a segundo medio | En G+1 no existe matrícula enlazable, o el grado interpretable es menor al grado basal más dos cursos. | No separa por sí solo repitencia efectiva, salida de cobertura u otras trayectorias. |
| Dos años sin matrícula observada | Primero básico a primero medio | Ausencia de registro enlazable tanto en G+1 como en G+2. | No acredita abandono escolar. |
{: .table--compact .table--scroll}

Cuando existe matrícula en G+1 pero el grado es ambiguo o discordante, la progresión queda sin clasificar y se evalúa mediante cotas de identificación parcial. En el segundo desenlace, cualquier matrícula enlazable en G+1 o en G+2 acredita continuidad registrada.

En relación con el enlace longitudinal de personas, existe además un punto ciego institucional relevante en Chile: los estudiantes migrantes que ingresan con **Identificador Provisorio Escolar (IPE)** y luego regularizan su situación con **RUT** pueden experimentar una ruptura de enlace administrativo que aparece como ausencia de matrícula aunque continúen escolarizados. El panel anonimizado público no permite auditar la proporción exacta de transiciones IPE a RUT por brazo de tratamiento, lo que refuerza interpretar la ausencia administrativa como una señal de seguimiento y no como deserción comprobada.

## Incertidumbre y datos faltantes

El contraste pareado principal compara niveles posteriores ajustados; no es una diferencia en diferencias. Su incertidumbre se calcula mediante 9.999 remuestreos por multiplicadores escolares positivos, asignando el mismo peso aleatorio a todas las apariciones de cada establecimiento. Agrupar por escuela reconoce correlación intra-establecimiento, pero no corrige selección ni error de medición.

Los cuatro agregados primarios de dos años (dos desenlaces en dos eras) conforman una familia con intervalos nominales del **98,75 %**. Los intervalos anuales y la alerta temprana complementaria de un año utilizan intervalos nominales del **95 %** de carácter descriptivo. Un intervalo que incluye cero no prueba equivalencia entre grupos.

Las **cotas de identificación parcial** (Manski 2003) responden una pregunta distinta a los intervalos de confianza: delimitan el conjunto de valores compatibles con la información faltante asignando los casos desconocidos a sus extremos lógicos, sobre una población basal fija antes de excluir esos casos. Por esa diferencia de población basal, las cotas no tienen por qué rodear a las estimaciones puntuales calculadas sobre casos clasificables.

## Comprobaciones complementarias del panel hasta 2024

El indicador previo de continuidad compara matrícula entre G−2 y G−1 sobre una población inicial distinta y sin ajuste estadístico: aporta una señal descriptiva previa, pero no identifica anticipación ni corrige la estimación principal.

{% assign reset_figure = site.data.tesis_reset_figures["post3-anticipation-persistent_nonenrollment_two_years-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset/anticipation" %}

{% assign reset_figure = site.data.tesis_reset_figures["post3-anticipation-persistent_nonenrollment_two_years-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset/anticipation" %}

El diagnóstico entre generaciones simétricas compara cohortes con punto de partida en G−4 y en G−1 bajo horizontes equivalentes. Las cotas y sensibilidades de pesos iguales del panel hasta 2024 se resumen en la tabla siguiente (en puntos porcentuales):

| Pregunta y población (panel hasta 2024) | 2005–2015 | 2016–2024 (o 2016–2023 con G+2) | Lectura permitida |
|---|---:|---:|---|
| Falta de progresión con grado desconocido, población basal fija | +6,00 a +12,90 | +3,02 a +7,19 | Cotas por información faltante, sin intervalo estadístico propio. |
| No escolarización real fuera del panel, población basal fija | −2,82 a +4,76 | −1,76 a +2,89 | Ambos signos son compatibles; ausencia de registro no equivale a abandono. |
| Igual peso por cohorte: falta de progresión | +10,09 | +5,06 | Sensibilidad puntual sin intervalo propio. |
| Igual peso por cohorte: dos años sin registro | +2,08 | +0,88 | Sensibilidad puntual sin intervalo propio. |
{: .table--compact .table--scroll}

En el diagnóstico pareado entre generaciones simétricas, la era histórica comienza en 2008 para observar completa la generación previa. El primer intervalo usa 9.999 multiplicadores escolares y el segundo incorpora dependencia bidireccional escuela-estudiante mediante una aproximación asintótica (ambos nominalmente del 95 %, conservando advertencia de precisión débil para el segundo):

| Desenlace y era | DiD entre generaciones (pp) | Intervalo escolar | Intervalo escuela y estudiante |
|---|---:|---:|---:|
| Falta de progresión, 2008–2015 | +4,36 | +2,07 a +8,60 | +0,90 a +7,81 |
| Falta de progresión, 2016–2024 | +0,40 | −1,74 a +2,50 | −1,78 a +2,58 |
| Dos años sin registro, 2008–2015 | +0,45 | −0,30 a +1,23 | −0,31 a +1,20 |
| Dos años sin registro, 2016–2023 | +0,28 | −0,47 a +1,14 | −0,49 a +1,05 |
{: .table--compact .table--scroll}

Al ampliar la clasificación moderna de D2 a D1 en el panel hasta 2024, los contrastes sobre muestras completas pasan de +4,98 a +1,88 puntos en falta de progresión y de +1,13 a +0,33 en dos años sin registro. En el subconjunto común ambos criterios dan exactamente +4,96 y +1,11 de manera mecánica porque comparten exposición y desenlace. Las variantes pareadas con controles locales y tres de cuatro filtros de escuelas receptoras permanecen reservadas por resguardo de grupos pequeños; reservar un resultado no implica nulidad ni robustez, y filtrar por escuela receptora selecciona una condición posterior al evento.

### Asistencia y notas entre estudiantes observados

En casos completos (estudiantes con registro válido tanto en G−1 como en G+1 en el panel hasta 2024), las tasas de observación se informan en bandas de cinco puntos para evitar reconstruir grupos pequeños: 65–70 % en tratados históricos frente a 85–90 % en controles, y 70–75 % frente a 90–95 % en la era moderna. Esta selección impide generalizar los resultados a toda la cohorte inicial.

| Medida condicionada a observación | 2005–2015, diferencia [IC 95 %] | 2016–2024, diferencia [IC 95 %] | Unidad |
|---|---:|---:|---|
| Asistencia | −0,31 [−0,73; +0,12] | −2,13 [−4,89; −0,08] | Puntos porcentuales de asistencia. |
| Promedio de notas | −0,092 [−0,114; −0,068] | −0,041 [−0,093; +0,014] | Puntos en escala 1–7. |
{: .table--compact .table--scroll}

Las variantes de asistencia que excluyen ceros se suprimen por un grupo pequeño. Las subventanas anteriores, coincidentes y posteriores a la pandemia constituyen contexto exploratorio sin contraste formal entre períodos.

## Cobertura longitudinal, balance previo y conciliación de escuelas (2004–2026)

Todas las métricas siguientes corresponden estrictamente a agregados públicos, sin identificadores personales ni conteos celulares entre uno y nueve estudiantes o establecimientos en desgloses analíticos.

- **Cobertura longitudinal deduplicada (2004–2026):** el panel nacional reúne **83,18 millones** de filas estudiante-año deduplicadas (83.176.078 registros) correspondientes a **10,12 millones** de personas únicas en el registro administrativo (10.116.248 identificadores agregados). El directorio oficial 2015–2026 suma 196.657 registros establecimiento-año con cero llaves duplicadas.
- **Homologación territorial de Ñuble:** se armonizaron **21 comunas** en la transición 2018–2019, consolidando un panel balanceado de 346 comunas entre 2015 y 2026.
- **Soporte común exacto (8 variables basales):** en 2005–2015 entran en soporte 65.498 de 68.738 observaciones tratadas junto a 6.873.068 controles; en 2016–2025 entran 11.443 de 11.568 observaciones tratadas junto a 4.137.826 controles.
- **Conciliación exacta de escuelas modernas D2 (135 → 134 → 133 → 132):** el universo moderno D2 con trayectorias elegibles reúne **135 escuelas** en 83 comunas (11.568 observaciones estudiante-cohorte tratadas —no necesariamente personas únicas— frente a 19.404.019 observaciones de control limpias); **134 escuelas** tienen al menos un estudiante con progresión clasificable y entran en los modelos de efectos fijos (una escuela carece de grados no ambiguos); **133 escuelas** sobreviven al pareo exacto de ocho variables y filtro de edad 5–22 años en la extensión 2016–2025; y **132 escuelas** disponen simultáneamente de cohortes previas observadas en g − 2 y g − 3 para la escalera en muestra común (70.916 observaciones escuela-cohorte y 11.215 estudiantes tratados con progresión válida).
- **Tamaño efectivo de conglomerados:** por la marcada concentración de matrícula en pocas escuelas más grandes, el tamaño efectivo de Kish —calculado como el cuadrado de la suma de pesos dividido por la suma de los pesos al cuadrado— equivale a **≈ 46 escuelas efectivas (Kish)** (46,23 exacto). Por ello la inferencia complementa errores estándar agrupados con remuestreo *wild cluster bootstrap* (MacKinnon y Webb 2017; Webb 2023). Los desgloses anuales con menos de diez escuelas tratadas se omiten por resguardo estadístico.

| Variable basal (universo moderno D2, 2016–2025) | Diferencia media estandarizada (SMD) | Lectura de balance |
|---|---:|---|
| Tamaño escolar | −1,1107 | Fuerte asimetría: las escuelas que cierran son mucho más pequeñas. |
| Repitencia previa condicional a 1 año (G−2 a G−1) | +0,4411 | Desbalance sustantivo previo incluso restringido a matriculados en ambos años. |
| Ruralidad | −0,1893 | Menor proporción rural ponderada por matrícula en el universo tratado. |
| Edad media basal | +0,0723 | Balance razonable en edad promedio. |
| Proporción de mujeres | −0,0190 | Balance cercano a cero en composición por sexo. |
{: .table--compact .table--scroll}

## Extensión con Matrícula Oficial 2026 y conciliación de muestras

Al integrar la Matrícula Oficial 2026, el inventario suma **29 cierres confirmados** en la cohorte G = 2025 bajo D1 y D2 (cero establecimientos filtrados por regla de flujos). Para 2026 constan en el directorio oficial abierto de establecimientos del MINEDUC 63 colegios no activos de carácter provisional respecto del directorio 2025 (46 con código 3 cerrado, 12 con código 2 en receso y ≤ 9 en otros estados no activos o ausentes del directorio 2026; 58 al exigir además matrícula positiva en 2025 y registro presente en 2026; todos estos conteos se refieren a establecimientos del directorio abierto y nunca a estudiantes). Esos episodios provisionales no ingresan como cierres confirmados por carecer todavía de ventana confirmatoria posterior. Entre los establecimientos de control del panel, la tasa de salida en 2025–2026 fue de 0,349 %, muy por debajo del umbral operativo propio de contaminación de 5 %.

| Contraste pareado (extensión con Matrícula 2026) | Estimación (pp) | Tasa tratada / control (%) | Intervalo de confianza | Escuelas / obs. tratadas |
|---|---:|---:|---:|---:|
| Falta de progresión moderna (2016–2025) | +5,92 | 13,61 / 7,69 | +3,29 a +8,53 (IC 98,75 %) | 133 / 11.169 |
| Falta de progresión, cohorte provisional G = 2025 | +11,58 | 16,95 / 5,37 | +4,55 a +17,73 (IC 95 %) | 15 / 1.522 |
| Dos años sin matrícula observada (2016–2024) | +1,26 | 3,25 / 1,99 | +0,26 a +2,50 (IC 98,75 %) | 118 / 8.792 |
| Dos años sin matrícula, cohorte G = 2024 destapada | +2,87 | 6,28 / 3,41 | −1,51 a +7,81 (IC 95 %) | 13 / 557 |
| Alerta temprana 1 año sin matrícula (2016–2025, secundaria) | +3,25 | 6,08 / 2,83 | +1,32 a +5,22 (IC 95 %) | 133 / 10.204 |
| Alerta temprana 1 año, cohorte provisional G = 2025 | +8,93 | 12,39 / 3,46 | +1,70 a +14,84 (IC 95 %) | 15 / 1.412 |
{: .table--compact .table--scroll}

**Peso de la cohorte provisional G = 2025.** La cohorte G = 2025 concentra 1.522 observaciones tratadas (13,6 % del agregado 2016–2025) en 15 escuelas y registra +11,58 puntos porcentuales; al depender exclusivamente del archivo de matrícula 2026, cualquier matrícula tardía figura aún como ausencia de enlace. Sin esa cohorte provisional, el contraste moderno 2016–2024 queda en torno a +5,0 puntos.

**Conciliación de observaciones tratadas entre las figuras hasta 2024 y la extensión 2026.** La suma aritmética de las observaciones tratadas de las figuras hasta 2024 más la cohorte añadida resulta inferior al total de la extensión 2026 (+405 observaciones en falta de progresión 2016–2024 y +356 en dos años sin matrícula 2016–2023):

| Desenlace y ventana común | Figuras hasta 2024 | Extensión 2026 (misma ventana) | Diferencia | Cohorte añadida | Total extensión |
|---|---:|---:|---:|---:|---:|
| Falta de progresión (2016–2024 + G = 2025) | 9.242 | 9.647 | +405 | +1.522 | 11.169 |
| Dos años sin matrícula (2016–2023 + G = 2024) | 7.879 | 8.235 | +356 | +557 | 8.792 |
{: .table--compact .table--scroll}

La diferencia procede de tres cambios exactos en el procedimiento de emparejamiento de la extensión 2026: (1) se empareja toda celda tratada que cuente con al menos un control en lugar del filtro mínimo de cinco controles y dos escuelas de control usado en las figuras hasta 2024; (2) no se impone el tope de veinte controles por tratado y se retienen estudiantes con exposición previa que antes se excluían; y (3) se opera sobre el panel de matrícula actualizado 2004–2026.

### Doble métrica (1 año frente a 2 años) y revinculación empírica

La alerta temprana de un año sin matrícula (G+1) permite vigilar hasta G = 2025 sin censurar su segundo año, pero no sustituye al criterio primario de dos años consecutivos. El seguimiento empírico de quienes no aparecían matriculados en G+1 muestra altas tasas de reaparición en G+2:

| Era evaluada | Ausentes en G+1 (tratados) | Revinculados en G+2 (tratados) | Reaparición tratados (%) | Reaparición controles (%) | Reaparición general (%) |
|---|---:|---:|---:|---:|---:|
| Histórica (2005–2015) | 5.898 | 2.669 | 45,25 | 42,83 | 42,89 |
| Moderna (2016–2024) | 456 | 161 | 35,31 | 25,64 | 25,69 |
{: .table--compact .table--scroll}

En la era moderna, el 35,3 % de los estudiantes expuestos ausentes al primer año (25,7 % en el total general) reaparece matriculado al año siguiente; en la era histórica la tasa alcanza 45,3 % entre expuestos y 42,9 % general (42,89 % exacto). Tomar una ausencia de un solo año como desvinculación prolongada sobrestimaría severamente la pérdida de continuidad.

## Replicación computacional en Python, R y Julia

Para verificar que los contrastes con Matrícula Oficial 2026 no dependan de una librería específica, repliqué el modelo de **efectos fijos a nivel escuela-cohorte** ponderado por estudiantes (controles: edad media, proporción de mujeres, curso promedio y logaritmo del tamaño escolar; efectos fijos: cohorte-región y dependencia-ruralidad) en tres entornos independientes: Python 3.12 (*pyfixest* 0.70.1 y *wildboottest* 0.3.2), R 4.6.2 (*fixest* 0.14.2) y Julia 1.10.12 (*FixedEffectModels.jl*). La inferencia *wild cluster bootstrap* utiliza pesos de seis puntos (Webb 2023) adecuados para conglomerados de tamaño desigual (MacKinnon y Webb 2017), ejecutados mediante la ruta de respaldo por puntajes sobre residuos Frisch–Waugh–Lovell (1.999 réplicas en Python y R; 4.999 réplicas en Julia).

| Estimando escuela-cohorte (2016–2025 / 2016–2024) | Python (pp) | R (pp) | Julia (pp) | SE CRV1 (pp) | Dif. máx. (pp) | WCB p (Py / R / Jl) |
|---|---:|---:|---:|---:|---:|---|
| Falta de progresión 2016–2025 (clúster escuela; N = 71.596) | +4,2176 | +4,2176 | +4,2176 | 0,9559 | 0,0000 | ≤ 0,0005 / ≤ 0,0005 / ≤ 0,0002 |
| Falta de progresión 2016–2025 (clúster comuna; N = 71.596) | +4,2176 | +4,2176 | +4,2176 | 0,9604 | 0,0000 | ≤ 0,0005 / ≤ 0,0005 / ≤ 0,0002 |
| Alerta 1 año sin matrícula 2016–2025 (clúster escuela; N = 71.607) | +2,7499 | +2,7499 | +2,7499 | 0,8861 | 0,0000 | 0,0010 / 0,0010 / 0,0006 |
| Dos años sin matrícula 2016–2024 (clúster escuela; N = 64.626) | +1,4285 | +1,4285 | +1,4285 | 0,6048 | 0,0000 | 0,0080 / 0,0110 / 0,0084 |
{: .table--compact .table--scroll}

Los tres programas producen coeficientes y errores estándar CRV1 idénticos a cuatro decimales (diferencia máxima 0,0000). Los valores p ≤ 0,0005 (Python y R) y ≤ 0,0002 (Julia) corresponden al mínimo alcanzable con 1.999 y 4.999 réplicas, respectivamente. En falta de progresión, el intervalo del 95 % con conglomerado escolar es +2,34 a +6,09 pp y con conglomerado comunal es +2,34 a +6,10 pp (el agrupamiento bidireccional escuela-comuna en R mantiene +4,2176 pp). Como referencia histórica (2005–2015, N = 60.025 y 60.028 escuela-cohortes, 1.056 y 1.057 observaciones tratadas), Python y R coinciden en +8,84 pp para falta de progresión (SE 2,01 pp, WCB p ≤ 0,0005) y +2,14 pp para dos años sin matrícula (SE 0,39 pp, WCB p ≤ 0,0005). Esta coincidencia valida la implementación computacional, no la identificación causal.

## Reconciliación de los diseños DiD, escalera en muestra común y controles locales

Una contradicción aparente entre el DiD interno bajo efectos fijos (+3,32 pp, con placebo de +0,95 pp) y el DiD pareado entre generaciones (+0,40 pp) se resuelve al inspeccionar las variables restadas:

- **Qué restaba el DiD interno de +3,32 pp:** restaba la tasa de **repitencia previa condicional a un año (G−2 a G−1)**, restringida a estudiantes matriculados con grado válido en ambos años (excluye por construcción las ausencias del sistema; media ponderada en muestra común de 5,06 % en tratadas frente a 2,85 % en controles; placebo bajo efectos fijos de **+0,95 pp**, SE 0,32, IC 95 % +0,33 a +1,57, WCB p = 0,005, N = 71.502).
- **Qué mide el desenlace principal:** mide **falta de progresión a dos años (G−1 a G+1) incluyendo la ausencia del registro** (media ponderada en muestra común de 13,73 % frente a 7,38 %).
- **Qué ocurre al restar el mismo desenlace a dos años en cohortes previas de las mismas escuelas:** en las cohortes estrictamente anteriores g − 2 (seguimiento G−3 a G−1; medias 13,38 % frente a 8,07 %) y g − 3 (seguimiento G−4 a G−2; medias 13,49 % frente a 8,59 %), el placebo bajo efectos fijos ya asciende a **+2,65 pp** (SE 0,75, WCB p ≤ 0,0005, N = 71.249, 134 D2) y **+2,18 pp** (SE 0,83, WCB p = 0,0135, N = 71.045, 132 D2), respectivamente. Al restar esa brecha previa comparable, la estimación se desploma a **+1,57 pp** en g − 2 (IC 95 % −0,29 a +3,43, WCB p = 0,1085) y **+2,01 pp** en g − 3 (IC 95 % −0,10 a +4,13, WCB p = 0,0720), en consonancia con el estudio de eventos intra-escuela (+1,42 pp) y el DiD pareado (+0,40 pp).

Para descartar que la caída se deba a cambios de muestra entre especificaciones, la siguiente tabla presenta la **escalera de cinco escalones sobre la muestra común exacta** (N = 70.916 observaciones escuela-cohorte, 9.059 escuelas, 132 escuelas D2 y 11.215 estudiantes tratados con progresión válida):

| Escalón en muestra común (N = 70.916; 132 escuelas D2) | Brecha (pp) | SE CRV1 (pp) | IC 95 % (pp) | WCB p | RV_q=1 (Cinelli–Hazlett) |
|---|---:|---:|---:|---:|---:|
| 1. Diferencia bruta sin ajustar | +6,35 | — | — | — | — |
| 2. Efectos fijos escuela-cohorte (nivel) | +4,20 | 0,96 | +2,32 a +6,07 | ≤ 0,0005 | 4,51 % |
| 3. FE menos repitencia condicional 1 año (G−2 a G−1) | +3,27 | 0,97 | +1,37 a +5,16 | ≤ 0,0005 | 3,49 % |
| 4. FE menos falta de progresión 2 años en g − 2 | +1,56 | 0,96 | −0,32 a +3,43 | 0,1295 | 1,70 % |
| 5. FE menos falta de progresión 2 años en g − 3 | +2,01 | 1,08 | −0,10 a +4,13 | 0,0730 | 1,94 % |
{: .table--compact .table--scroll}

En muestra completa, los escalones 2 y 3 corresponden a +4,22 pp (134 D2) y +3,32 pp (134 D2, N = 71.494, RV_q=1 = 3,55 %). Los valores de robustez de Cinelli y Hazlett (2020) —que cuantifican cuánta varianza residual de tratamiento y resultado tendría que explicar un confusor omitido para reducir la estimación a cero— caen de 4,51 % en niveles a apenas 1,70 %–1,94 % cuando se descuenta el mismo desenlace previo, lo que ilustra que, frente a un desbalance observado tan fuerte como el de tamaño escolar (SMD −1,11), factores no observados relativamente modestos bastan para llevar a cero los contrastes diferenciados.

**Sensibilidad a controles locales (SUTVA en modelo de efectos fijos).** Reincorporar todas las escuelas de la misma comuna y nivel dentro del modelo de efectos fijos escuela-cohorte (un diseño distinto del pareo exacto, cuyas variantes con controles locales siguen reservadas por celdas pequeñas; N = 86.105 escuela-cohortes, 9.134 escuelas, 134 observaciones tratadas) deja la falta de progresión 2016–2025 en **+4,04 pp** (SE 0,97; IC 95 % +2,14 a +5,93; WCB p ≤ 0,0005; RV_q=1 = 4,27 %). El supuesto de ausencia de interferencia (SUTVA) abarca tanto derrames entre escuelas vecinas —puestos a prueba aquí— como ausencia de versiones múltiples del tratamiento, evaluada mediante el contraste D1 frente a D2.

## Estudio de eventos intra-escuela D2 y sensibilidad a tendencias previas

Para comparar generaciones dentro de los mismos establecimientos D2, estimé en R (*fixest*) un estudio de eventos ponderado por cohortes (Sun y Abraham 2021; N = 131.126 observaciones escuela-cohorte) fijando el período de referencia en **g = −2**, la **última cohorte cuyo seguimiento termina antes de G** (parte en G−3 y se evalúa en G−1). La cohorte g = −1 parte en G−2 y se observa en el año G, ya sin su escuela, por lo que cuenta como **expuesta** y no como anticipación previa; la cohorte g = 0 parte en G−1 y se evalúa en G+1.

| Período relativo al cierre (referencia g = −2) | Coeficiente (pp) | Error estándar (pp) | Valor p | Lectura de diseño |
|---|---:|---:|---:|---|
| g = −5 | −1,11 | 0,53 | 0,0374 | Período estrictamente previo; deriva respecto de g = −2. |
| g = −4 | −0,69 | 0,55 | 0,2119 | Período estrictamente previo. |
| g = −3 | −0,73 | 0,45 | 0,1061 | Período estrictamente previo. |
| g = −2 | 0,00 | — | — | Última cohorte cuyo seguimiento termina antes de G (en G−1). |
| g = −1 | +2,02 | 0,87 | 0,0208 | Observada en el año G, ya sin su escuela (cuenta como expuesta). |
| g = 0 | +1,42 | 0,81 | 0,0806 | Cohorte de cierre (seguimiento en G+1); IC 95 % de −0,17 a +3,01 pp. |
{: .table--compact .table--scroll}

La **prueba conjunta de Wald** sobre los tres períodos estrictamente previos (g = −5, −4 y −3) arroja un estadístico chi-cuadrado de 6,73 con 3 grados de libertad (p = 0,0812). Aunque la deriva individual descansa sobre todo en g = −5 (p = 0,0374), los coeficientes previos suben unos +0,33 a +0,37 puntos por período hasta g = −2 en paralelo al desplome previo de matrícula documentado en la parte II; prolongar esa pendiente hacia g = 0 explica alrededor de +0,7 de los +1,42 puntos estimados.

Como el intervalo convencional en g = 0 (−0,17 a +3,01 pp; p = 0,0806) **ya incluye cero**, el diagnóstico de sensibilidad a tendencias previas inspirado en Rambachan y Roth (2023) **no tiene ningún margen positivo** de desviación que sobreviva sin cruzar cero. La tabla siguiente conserva la grilla completa del **diagnóstico plug-in de magnitudes relativas** (estrictamente diagnóstico: no reemplaza una inferencia formal completa ARP/FLCI de *HonestDiD* para valores positivos de Mbar). El salto previo plug-in máximo entre períodos adyacentes es de 0,73 pp (en g = −3), mientras que la cota +1 SE se calculó como la magnitud absoluta de g = −5 más su error estándar (1,1086 + 0,5325 = 1,64 pp):

| Parámetro Mbar | Rango plug-in (pp) | Rango +1 SE sobre g = −5 (pp) | ¿Excluye cero? |
|---:|---:|---:|---|
| 0,00 (IC convencional) | −0,17 a +3,01 | −0,17 a +3,01 | No |
| 0,25 | −0,54 a +3,38 | −0,99 a +3,83 | No |
| 0,50 | −0,90 a +3,74 | −1,81 a +4,65 | No |
| 1,00 | −1,62 a +4,46 | −3,45 a +6,30 | No |
| 2,00 | −3,08 a +5,92 | −6,74 a +9,58 | No |
{: .table--compact .table--scroll}

## Cotas de Manski sin ajuste frente a imputación extrema bajo efectos fijos

En la extensión 2016–2025 se separan explícitamente dos ejercicios sobre grados ambiguos que corresponden a estimandos diferentes:

1. **Cotas de Manski (2003) sin ajuste:** sobre la diferencia bruta ponderada por estudiantes (+6,35 pp), asignar cada grado ambiguo a sus extremos lógicos delimita el conjunto identificado **[+4,85; +8,62] puntos porcentuales** (+4,8532 a +8,6162 pp). La cota inferior (+4,85) supera la estimación condicional con efectos fijos (+4,22) precisamente porque acota el estimando bruto sin controles, no la regresión ajustada. Este cálculo entrega los límites del conjunto identificado y no incluye un intervalo de confianza de Imbens y Manski (2004) para el parámetro parcialmente identificado.
2. **Escenarios de imputación extrema bajo efectos fijos:** imputar los mismos extremos dentro de la regresión FE con covariables produce coeficientes puntuales entre **+2,12 y +6,52 puntos porcentuales** (+2,1239 a +6,5233 pp; extremo inferior del IC 95 % en +0,29 y superior en +8,61). Miden sensibilidad dentro de la regresión ajustada, pero no son cotas formales de Manski para ese estimando.

**Dictamen epistémico consolidado.** Considerando ≈ 46 escuelas efectivas (Kish), el fuerte desbalance previo en tamaño escolar (SMD −1,11) y repitencia (SMD +0,44; placebo +0,95 pp), los placebos previos del mismo desenlace a dos años (+2,18 a +2,65 pp), la compresión en muestra común hasta intervalos que cruzan cero (+1,56 y +2,01 pp, junto a +0,40 en el DiD pareado) y la deriva previa en el estudio de eventos intra-escuela (+1,42 pp en g = 0 con IC convencional que cruza cero), la parte III se clasifica estrictamente como **evidencia descriptiva bajo especificaciones auditadas**, sin autorización para afirmaciones causales.
{: .notice--info}

## Versiones y resguardo estadístico

Esta reconstrucción es retrospectiva sobre una población ya analizada anteriormente: el protocolo y sus enmiendas permiten auditar las decisiones, pero no constituyen un prerregistro independiente. Las cifras anteriores al ajuste metodológico se conservan bajo custodia y no se mezclan con esta edición.

Las descargas públicas contienen únicamente agregados revisados, sin identificadores personales (cero MRUN o RUT), sin rutas privadas y sin celdas pequeñas reconstruibles por resta entre tablas ni desgloses analíticos de uno a nueve casos. Toda supresión por privacidad conserva su motivo y no equivale a un cero ni a ausencia de soporte estadístico.

## Referencias

- Beuchert, Louise, Maria Knoth Humlum, Helena Skyt Nielsen y Nina Smith. 2018. ["The Short-Term Effects of School Consolidation on Student Achievement: Evidence of Disruption?"](https://doi.org/10.1016/j.econedurev.2018.05.004) *Economics of Education Review* 65: 31–47. [Scholar](https://scholar.google.com/scholar_lookup?title=The+short-term+effects+of+school+consolidation+on+student+achievement%3A+Evidence+of+disruption%3F&doi=10.1016%2Fj.econedurev.2018.05.004)
- Brummet, Quentin. 2014. ["The Effect of School Closings on Student Achievement."](https://doi.org/10.1016/j.jpubeco.2014.06.010) *Journal of Public Economics* 119: 108–124. [Scholar](https://scholar.google.com/scholar_lookup?title=The+effect+of+school+closings+on+student+achievement&doi=10.1016%2Fj.jpubeco.2014.06.010)
- Cinelli, Carlos y Chad Hazlett. 2020. ["Making Sense of Sensitivity: Extending Omitted Variable Bias."](https://doi.org/10.1111/rssb.12348) *Journal of the Royal Statistical Society Series B (Statistical Methodology)* 82 (1): 39–67. [Scholar](https://scholar.google.com/scholar_lookup?title=Making+Sense+of+Sensitivity%3A+Extending+Omitted+Variable+Bias&doi=10.1111%2Frssb.12348)
- Elacqua, Gregory, Matías Martínez, Humberto Santos y Daniela Urbina. 2012. ["School Closures in Chile: Access to Quality Alternatives in a School Choice System."](http://www.scielo.cl/pdf/ede/v39n2/art05.pdf) *Estudios de Economía* 39 (2): 179–202. [DOI](https://doi.org/10.4067/S0718-52862012000200005) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closures+in+Chile%3A+Access+to+quality+alternatives+in+a+school+choice+system&doi=10.4067%2FS0718-52862012000200005)
- Engberg, John, Brian Gill, Gema Zamarro y Ron Zimmer. 2012. ["Closing Schools in a Shrinking District: Do Student Outcomes Depend on Which Schools Are Closed?"](https://doi.org/10.1016/j.jue.2011.10.001) *Journal of Urban Economics* 71 (2): 189–203. [Scholar](https://scholar.google.com/scholar_lookup?title=Closing+schools+in+a+shrinking+district%3A+Do+student+outcomes+depend+on+which+schools+are+closed%3F&doi=10.1016%2Fj.jue.2011.10.001)
- Grau, Nicolás, Daniel A. Hojman y Alejandra Mizala. 2018. ["School Closure and Educational Attainment: Evidence from a Market-Based System."](http://www.econ.uchile.cl/uploads/publicacion/b5a96b0864935586496a4959e10220c588993d2b.pdf) *Economics of Education Review* 65: 1–17. [DOI](https://doi.org/10.1016/j.econedurev.2018.05.003) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closure+and+educational+attainment%3A+Evidence+from+a+market-based+system&doi=10.1016%2Fj.econedurev.2018.05.003)
- Imbens, Guido W. y Charles F. Manski. 2004. ["Confidence Intervals for Partially Identified Parameters."](https://www.cemmap.ac.uk/wp-content/uploads/2020/08/CWP0903.pdf) *Econometrica* 72 (6): 1845–1857. [DOI](https://doi.org/10.1111/j.1468-0262.2004.00555.x) · [Scholar](https://scholar.google.com/scholar_lookup?title=Confidence+Intervals+for+Partially+Identified+Parameters&doi=10.1111%2Fj.1468-0262.2004.00555.x)
- MacKinnon, James G. y Matthew D. Webb. 2017. ["Wild Bootstrap Inference for Wildly Different Cluster Sizes."](https://doi.org/10.1002/jae.2508) *Journal of Applied Econometrics* 32 (2): 233–254. [Scholar](https://scholar.google.com/scholar_lookup?title=Wild+Bootstrap+Inference+for+Wildly+Different+Cluster+Sizes&doi=10.1002%2Fjae.2508)
- Manski, Charles F. 2003. [*Partial Identification of Probability Distributions*](https://doi.org/10.1007/b97478). Springer. [Scholar](https://scholar.google.com/scholar_lookup?title=Partial+Identification+of+Probability+Distributions&doi=10.1007%2Fb97478)
- Ministerio de Educación de Chile. s. f. "Matrícula por estudiante." Portal de Datos Abiertos. <https://datosabiertos.mineduc.cl/matricula-por-estudiante-2/>. Los cortes y transformaciones locales constan en el protocolo de la serie; el portal no certifica por sí solo esos archivos.
- Rambachan, Ashesh y Jonathan Roth. 2023. ["A More Credible Approach to Parallel Trends."](https://doi.org/10.1093/restud/rdad018) *The Review of Economic Studies* 90 (5): 2555–2591. [Scholar](https://scholar.google.com/scholar_lookup?title=A+More+Credible+Approach+to+Parallel+Trends&doi=10.1093%2Frestud%2Frdad018)
- Roth, Jonathan, Pedro H. C. Sant’Anna, Alyssa Bilinski y John Poe. 2023. ["What’s Trending in Difference-in-Differences? A Synthesis of the Recent Econometrics Literature."](https://arxiv.org/pdf/2201.01194) *Journal of Econometrics* 235 (2): 2218–2244. [DOI](https://doi.org/10.1016/j.jeconom.2023.03.008) · [Scholar](https://scholar.google.com/scholar_lookup?title=What%E2%80%99s+trending+in+difference-in-differences%3F+A+synthesis+of+the+recent+econometrics+literature&doi=10.1016%2Fj.jeconom.2023.03.008)
- Sun, Liyang y Sarah Abraham. 2021. ["Estimating Dynamic Treatment Effects in Event Studies with Heterogeneous Treatment Effects."](https://doi.org/10.1016/j.jeconom.2020.09.006) *Journal of Econometrics* 225 (2): 175–199. [Scholar](https://scholar.google.com/scholar_lookup?title=Estimating+dynamic+treatment+effects+in+event+studies+with+heterogeneous+treatment+effects&doi=10.1016%2Fj.jeconom.2020.09.006)
- Webb, Matthew D. 2023. ["Reworking Wild Bootstrap-Based Inference for Clustered Errors."](https://doi.org/10.1111/caje.12661) *Canadian Journal of Economics* 56 (3): 839–858. [Scholar](https://scholar.google.com/scholar_lookup?title=Reworking+wild+bootstrap%E2%80%90based+inference+for+clustered+errors&doi=10.1111%2Fcaje.12661)
