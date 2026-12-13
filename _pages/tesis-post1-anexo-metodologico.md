---
layout: single
classes: [thesis-recreation-post, thesis-extension-post, post3-evidence]
title: "Anexo de la parte I: notas técnicas, especificación y custodia de la réplica 1992–2012"
description: "Detalle técnico de la recreación de la tesis de 2014 (1992–2012): ecuación CRE de Mundlak, calibración prospectiva del modelo cloglog, inventario completo de 34 juicios y definición RCID v1."
permalink: /datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/anexo-metodologico/
ref: tesis-post1-anexo-metodologico
lang: es
author: clabra
author_profile: true
math: true
toc: true
toc_sticky: true
table_contract: explicit-v1
last_modified_at: 2026-12-13 10:00:00 -0300
published: true
scientific_status: ASSOCIATIONAL_ONLY
readiness: READY_FOR_PUBLICATION
---

{% include thesis-series-nav.html current=1 %}

El [artículo principal]({{ '/datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/' | relative_url }}) sintetiza en tres cucharadas qué sobrevivió y qué corrigió la auditoría de mi tesis de magíster (1992–2012). Este anexo documenta la ecuación de efectos aleatorios correlacionados (CRE), la descomposición de la “sombra de la muerte”, la validación prospectiva del modelo de riesgo, el inventario completo de los 34 juicios auditados y la definición operativa de cierres inferidos RCID v1. Ninguna estimación aquí identifica efectos causales.

## 1. Descomposición entre y dentro de escuelas (Cuadro 7 · dispositivo de Mundlak, CRE)

El modelo jerárquico original del Gran Santiago (Cuadro 7, *N* = 14.704 observaciones en 2.640 establecimientos) presentaba dos problemas distintos. Por un lado, la varianza de la pendiente aleatoria en el borde numérico (2,1 × 10⁻¹⁵) indicaba ausencia de heterogeneidad detectable y tres covariables provenientes del corte transversal de 2006 no variaban en el tiempo dentro de cada escuela. Por otro lado —la falla metodológica central—, un modelo lineal mixto estándar supone que los rasgos permanentes no observados de cada colegio no se correlacionan con sus covariables; cuando ese supuesto falla, mezcla la selección estructural *entre* escuelas con la asociación temporal *dentro* de una misma escuela.

Para separar ambos componentes sobre el logaritmo de la matrícula, se aplicó el dispositivo de Mundlak (1978) —en el marco de efectos aleatorios correlacionados (CRE) desarrollado junto a Chamberlain (1982)— estimado por mínimos cuadrados ordinarios (MCO) combinados (*pooled*) con errores estándar por conglomerado de RBD:

$$y_{it} = \beta_W(x_{it} - \bar{x}_i) + \beta_B \bar{x}_i + z_i'\gamma + u_{it}$$

donde $$y_{it}$$ es el logaritmo de la matrícula del establecimiento $$i$$ en el año $$t$$, $$x_{it}$$ agrupa las variables variantes en el tiempo con media histórica $$\bar{x}_i$$ por colegio, $$z_i$$ reúne las covariables invariantes en el panel (grupo socioeconómico, repitencia y matrícula preescolar de 2006), $$\beta_W$$ captura la asociación *dentro* de cada escuela y $$\beta_B$$ captura la asociación *entre* escuelas.

{: .table-caption}
**Tabla A1.** Descomposición entre y dentro del SIMCE de matemáticas rezagado sobre ln(matrícula) (Cuadro 7 · Gran Santiago)

| Especificación | Parámetro SIMCE matemáticas rezagado | Coeficiente | EE conglomerado (RBD) | Estadístico *t* | IC al 95 % | Lectura no causal |
|---|---|---:|---:|---:|---|---|
| Estática (dispositivo de Mundlak, CRE) | Entre colegios ($$\hat{\beta}_B$$) | 0,012131 | 0,000745 | 16,27 | [0,01067; 0,01359] | Asociación permanente de selección: colegios con mayor SIMCE histórico registran mayor matrícula. |
| Estática (dispositivo de Mundlak, CRE) | Dentro de cada colegio ($$\hat{\beta}_W$$) | −0,000048 | 0,000091 | −0,53 | [−0,00023; +0,00013] | Nulo preciso frente a 0,0121: no se detecta asociación dentro de un mismo colegio con la matrícula siguiente. |
| Dinámica (con ln(matrícula) rezagada y su media) | Entre colegios ($$\hat{\beta}_B$$) | 0,000543 | 0,000075 | 7,26 | [0,00040; 0,00069] | Atenuada al condicionar en el tamaño histórico del colegio. |
| Dinámica (con ln(matrícula) rezagada y su media) | Dentro de cada colegio ($$\hat{\beta}_W$$) | 0,000174 | 0,000071 | 2,44 | [+0,000035; +0,000313] | Cota superior de sensibilidad, expuesta al sesgo de Nickell en panel corto. |
{: .table--compact .table--scroll}

Las especificaciones estática y dinámica deben leerse como **cotas de sensibilidad**, no como una elección excluyente ni como prueba causal. La componente *dentro* enfrenta tres límites explícitos: (a) los años intermedios sin aplicación SIMCE fueron interpolados por crecimiento anual antes de rezagar, por lo que el rezago incorpora información posterior; (b) la variación anual del promedio SIMCE escolar contiene ruido de medición que atenúa el coeficiente interno hacia cero; y (c) el puntaje SIMCE se publica al año siguiente de rendido, de modo que un rezago de un año puede adelantarse a la información disponible para las familias. Una verificación futura requiere restringir el panel a años efectivamente rendidos y evaluar rezagos de dos años.

## 2. Descomposición de la “sombra de la muerte” (Cuadro 3 · 2004–2011)

En la tradición de Griliches y Regev (1995), la “sombra de la muerte” describe el deterioro observable de una unidad varios años antes de su salida. Para separar el nivel basal de la velocidad de contracción en la razón alumnos por docente, se compararon establecimientos municipales y particulares subvencionados entre 2004 y 2011 (**59.808 observaciones**: 36.493 municipales y 23.315 particulares subvencionados):

{: .table-caption}
**Tabla A2.** Brecha permanente y pendiente anual de la razón alumnos por docente antes de la salida (Cuadro 3 · 2004–2011)

| Dependencia | Brecha media permanente entre quienes salen e incumbentes | Caída anual quienes salen | Caída anual incumbentes | Diferencia adicional anual |
|---|---:|---:|---:|---:|
| Municipal (36.493 obs.; 475 salidas) | −5,90 alumnos/docente | −0,849 / año | −0,632 / año | −0,216 / año (descriptiva, sin EE) |
| Particular subvencionado (23.315 obs.; 249 salidas) | −6,23 alumnos/docente | −0,565 / año | −0,417 / año | −0,148 / año (descriptiva, sin EE) |
{: .table--compact .table--scroll}

En la trayectoria de siete años previos, la razón desciende de 17,95 a 12,22 alumnos por docente entre los establecimientos que salen, frente a 20,31 entre los incumbentes. Tres cautelas delimitan su alcance: (a) exigir siete años previos observables excluye las salidas tempranas; (b) la razón cae en parte de forma mecánica cuando la matrícula se contrae más rápido que la dotación docente; y (c) las diferencias adicionales anuales (−0,216 y −0,148) son descriptivas y carecen aún de errores estándar por *bootstrap* agrupado por RBD.

## 3. Validación temporal prospectiva del modelo de riesgo (Cuadro 10 · tasa de riesgo *cloglog*)

En la tesis de 2014, el modelo de duración en tiempo discreto con tasa de riesgo (*hazard*) complementaria log-log (*cloglog*) sobre 2007–2011 (**30.484 observaciones colegio-año** en **7.460 RBD** y **237 salidas brutas de RBD**) solo se evaluó dentro de la muestra de ajuste. Para comprobar su desempeño fuera de muestra, se entrenó exclusivamente sobre las transiciones de 2007–2008 (12.495 filas y 86 salidas brutas) y se evaluó en 2009–2011 (17.989 filas y 151 salidas brutas):

{: .table-caption}
**Tabla A3.** Desempeño prospectivo del modelo de riesgo *cloglog* sobre salidas brutas de RBD (Cuadro 10 · prueba 2009–2011)

| Métrica fuera de muestra (2009–2011) | Valor observado | Referencia e interpretación |
|---|---:|---|
| Área bajo la curva ROC (AUC) | 0,8517 | Ordena correctamente 85 % de los pares salida/no salida (IC aproximado de Hanley–McNeil: 0,813–0,890; supone independencia entre filas aunque los mismos RBD se repiten en tres años). |
| Captura en el decil superior de riesgo (10 %) | 43,7 % | Concentra 66 de las 151 salidas brutas observadas. |
| Valor predictivo positivo (VPP) y *lift* en el decil superior | ≈ 3,7 % (*lift* = 4,4) | Marca cerca de 1.799 filas para capturar 66 salidas: aproximadamente 26 falsas alarmas por cada salida acertada frente a la tasa base de 0,84 %. |
| Captura en el quintil superior de riesgo (20 %) | 69,5 % | Concentra 105 de las 151 salidas brutas observadas. |
| Riesgo medio predicho frente al observado | 0,60 % vs. 0,84 % | Subestima el nivel incluso respecto del entrenamiento (86/12.495 = 0,69 %), atribuible al alza de la tasa de salida, la contracción *ridge* y el desplazamiento de covariables. |
| Puntaje de Brier frente al modelo nulo | 0,008196 vs. 0,008324 | Mejora relativa (puntaje de habilidad) de 1,5 %: discrimina bien el orden, pero calibra débilmente la probabilidad absoluta. |
{: .table--compact .table--scroll}

*Transparencia técnica:* los 237 eventos del Cuadro 10 son salidas brutas de RBD (no cierres netos confirmados; como muestra RCID v1, los filtros D1 y D2 retiran al menos 15 % de los eventos brutos, por lo que la AUC puede premiar parcialmente la predicción de recodificaciones administrativas). La estimación prospectiva incorpora penalización *ridge* fija con $$\lambda = 1$$ (término cuadrático 0,5 · ‖*β*‖² sobre covariables estandarizadas, sin penalizar el intercepto) para estabilizar la optimización en 2007–2008. Además, la selección de variables proviene de la tesis de 2014 (validación pseudo fuera de muestra respecto de la especificación) y las covariables se estandarizaron con las medias de todo el bloque 2007–2011, fuga menor declarada explícitamente.

## 4. Inventario verificable de los 34 juicios y 50 hipótesis técnicas

La cadena de custodia mantuvo separadas tres fuentes —texto publicado en 2014, archivos productores originales de Stata y Excel, y reconstrucción canónica en Python y Stata 17— y sometió a prueba **50 hipótesis técnicas** sobre el origen de las divergencias en los 26 objetos visuales (8 cuadros y 18 figuras), registrando tanto las hipótesis refutadas como las sostenidas.

Cuatro hallazgos resumen los errores de mayor impacto: (a) en el **Cuadro 7**, el rezago del SIMCE de matemáticas figuró como 0,003 en vez de 0,001 (0,000533 en reestimación) y la varianza del intercepto como 0,001 en vez de 0,0018; (b) en el **Cuadro 6**, las filas 3,82 y 2,791 eran logaritmos de desviaciones estándar sin exponenciar y cruzados (varianzas reales *e*<sup>2 × 2,791</sup> = 265,6 entre comunas y *e*<sup>2 × 3,82</sup> = 2.079,7 ≈ 2.080 residual); (c) en la **Figura 11**, el IHH se almacenó en escala 0–100 y se filtró con mayor que 2,5 (equivalente a 250 canónicos), marcando 330 de 346 comunas en la hoja original y 318 de 337 en el panel reconstruido en vez de 66 sobre 2.500 y 113 sobre 1.800 (Santiago: 1.534 publicado, 153,4 en la planilla corregida y ≈ 152 reconstruido; pendiente negativa con *p* = 0,084 proveniente de la regresión bivariada sobre la variable del *do-file*, no del reescalamiento lineal); y (d) en el **Cuadro 2** (IVE en el Gran Santiago), las 42 celdas coinciden al redondeo, pero el *N* impreso (8.089) no corresponde al universo que las genera (8.407 en dependencias visibles y 8.573 en el margen total).

El balance canónico cerrado de los **34 juicios** (todos con tercera fuente independiente verificada: 23 por archivos productores, 9 por reejecución trazable y 2 por estándar externo) suma **18 respaldados**, **15 errores o matices exclusivos de 2014** (todos medidos y corregidos en la reconstrucción, incluidos tres casos de truncamiento editorial a tres decimales y cuatro paneles con prosa o especificaciones parcialmente sostenidas), **1 calce heredado** (J-001, escala errónea compartida del IHH, corregida), **0 errores abiertos hoy** y **0 juicios inconclusos**. La revisión posterior del 2026-12-13 depuró cuatro discrepancias de la versión inicial de septiembre: corrigió la comparación de universos en J-009 (Figura 1) y la convención de año de cierre en J-014 (Figura 6), corrigió la lectura de entradas en J-034 (Figura 10) y reubicó la atribución de prosa entre J-028 y J-029 (Figuras 4 y 5). El registro completo y saneado de los 34 juicios puede descargarse en formato abierto ([JSON público de los 34 juicios]({{ '/assets/data/tesis-post1/f5_judgment_registry_v2_public.json' | relative_url }})).

{: .table-caption}
**Tabla A4.** Inventario completo y cerrado (v2) de los 34 juicios auditados sobre los 26 objetos visuales de la tesis (1992–2012)

| ID | Objeto | Afirmación auditada | Publicado (2014) | Fuente independiente / productor | Reconstruido | Veredicto |
|---|---|---|---|---|---|---|
| J-001 | Figura 11 | Nivel del IHH comunal en su escala canónica (Santiago) | 1.534 | Planilla hoja hhi: 1,5335 (escala 0–100; canónico 153,4) | 1.517,5 en escala errónea (corregido a ≈ 152) | Calce heredado (corregido) |
| J-002 | Figura 11 | Umbral de alta concentración aplicado en la planilla | Filtro > 2,5: 330/346 comunas (95 %) | Estándar IHH 0–10.000 (umbral 2.500) | 84/346 (24 %) en hoja; 66/337 en panel | Error de 2014 |
| J-003 | Figura 11 | Movilidad del orden de 1 % en Freirina, Huasco, Caldera y Mejillones | Las cuatro en ~1 % | Planilla hoja hhi: 0,95 %, 0,79 %, 3,90 % y 3,33 % | 0,79 %, 0,79 %, 3,63 % y 3,10 % | Error de 2014 |
| J-004 | Figura 11 | Relación descriptiva entre mayor concentración y movilidad | Modelo comunal 2014: signo positivo sobre salidas | Cruce productor con movilidad identificada: 1,66 % sobre umbral vs. 2,01 % bajo umbral | Pendiente negativa no significativa (*p* = 0,084; 337 comunas) | Error de 2014 |
| J-005 | Cuadro 7 | Coeficiente del rezago del SIMCE de matemáticas | 0,003 | Salida original Stata (outreg 2014): 0,001 | 0,000533 (redondea a 0,001) | Error de 2014 |
| J-006 | Cuadro 1 | Universo de observaciones del cuadro de copago | *N* = 5.465 en nota | Planilla hoja fc: medias reproducidas solo en panel de 5.022 | 5.022 (panel restringido) | Error de 2014 |
| J-007 | Cuadro 1 | Medias de copago de entrantes y salientes | $17.051,23 y $9.665,54 | Planilla hoja fc (único panel de 10 que coincide) | Calce a 0,00 y 0,005 pesos | Respaldado |
| J-008 | Figura 1 | Totales filtrados de entradas y salidas del período | 2.160 y 2.065 | Planilla hoja terr2: 2.160 y 2.065 exactos (nota explícita en el manuscrito) | 2.168 y 2.069 (dif. 0,37 % y 0,19 %) | Respaldado |
| J-009 | Figura 1 | Reparto porcentual de flujos por dependencia (universo sin filtro) | 65/19/17 % entradas; 50/33/17 % salidas | Planilla hoja datos (2.704/2.637) y gráfico incrustado chart1.xml | 64,68/18,60/16,72 % y 50,40/33,41/16,19 % (5/6 exactos; +0,81 pp en PP salidas) | Respaldado |
| J-010 | Figura 2 | Tasas anuales medias de movilidad bruta por dependencia | 6,3 %, 4,5 % y 1,6 % | Planilla hoja datos y gráfico incrustado (80/80 puntos) | 6,342 %, 4,454 % y 1,616 % | Respaldado |
| J-011 | Figura 12 | Brecha SIMCE en particulares subvencionados que cierran | −4,3 % respecto de la media comunal | Planilla hoja simce: −4,3 % (5/6 celdas < 0,5 pp) | −4,3 % canónico (−6,27 % sensibilidad) | Respaldado |
| J-012 | Cuadro 7 | Los otros diez coeficientes de la parte fija | Diez términos publicados | Salida Stata 2014 + reejecución Stata 17 (14.704 obs.; 2.640 grupos) | Coinciden a cuatro decimales | Respaldado |
| J-013 | Cuadro 7 | Varianza del intercepto del modelo jerárquico | 0,001 | Salida Stata 2014: lns = −3,160 → exp(2·lns) = 0,0018 (redondea a 0,002; trunca a 0,001) | 0,001801 en Stata 17 (patrón de truncamiento a 3 decimales) | Error de 2014 (truncamiento) |
| J-014 | Figura 6 | Años pico de salidas municipales | 1994, 1998, 2003, 2006 y 2011 (> 250 en 2006+2011) | Planilla hoja datos, gráfico chart6.xml y panel por año efectivo de cierre | 46 (2,30×), 53 (2,65×), 92 (1,77×), 137 (1,85×) y 153 (1,70×); 2006+2011 = 290 (253 en panel) | Respaldado |
| J-015 | Cuadro 2 | Porcentaje de matrícula vulnerable (Gran Santiago, fila Total y dependencias) | 78,3 / 87,4 / 62,8 / 72,2 / 68,4 / 74,9 % | Planilla hoja ive1 idéntica a lo publicado | Dentro de 0,05 pp en las seis celdas (*N* no calza) | Respaldado |
| J-016 | Cuadro 3 | 48 celdas de razón alumnos por docente de aula (2004–2011) | 48 celdas (24,9 a 10,3) | Planilla hoja rad: 48/48 celdas exactas | 48/48 canónico (panel alternativo diverge en 41/48) | Respaldado |
| J-017 | Cuadro 4 | Establecimientos con movilidad por quintil de IVE | 12 celdas; *N* = 955 | Reejecución trazable en Stata 17 (do de tabulados) | 12/12 celdas exactas; *N* = 955 | Respaldado |
| J-018 | Cuadro 5 | Coeficientes y EE del modelo de duración | 20 coeficientes y 20 EE | Reejecución duracion3 (*N* = 30.484): patrón sistemático de truncamiento (binomial descriptivo *p* = 1,91 × 10⁻⁶ bajo independencia) | 19/20 coef. y 18/20 EE exactos por truncamiento; 3 celdas restantes (duracion 0,099898→0,100 y EE 0,048640→0,049; schsize 3 EE 0,271999→0,272) coinciden por redondeo (≤ 0,000102); duracion.doc guarda probabilidades | Error de 2014 (truncamiento) |
| J-019 | Cuadro 6 | Varianzas de intercepto y residuo del modelo jerárquico | 3,82 (intercepto) y 2,791 (residuo) | Salida Stata 2014: lns1_1_1 = 2,791 y lnsig_e = 3,820 (20/21 términos) | Varianzas reales: 265,6 y ≈ 2.080 (Stata: 265,77 y 2.080,04) | Error de 2014 |
| J-020 | Cuadro 8 | Coeficientes y varianzas del modelo jerárquico municipal | 12 términos y 12 EE (*N* = 3.414) | Salida municipal 2014 + Stata 17 (dif. máx. 0,00004): 12/12 y EE delta exactos bajo truncamiento | 12/12 coeficientes, EE y estrellas reconciliados (8/12 truncados a 3 decimales en 2014) | Error de 2014 (truncamiento) |
| J-021 | Figura 3 | Destrucción anual del sector particular pagado en 2003 | Mayor que 9,0 % en 2003 | Planilla hoja datos y gráfico incrustado (40/40 puntos) | 9,5376 % en 2003 | Respaldado |
| J-022 | Figura 8 | Participación de capitales regionales de Valparaíso y Biobío | 58 % y 29 % | Planilla hoja terr: 57,76 % y 28,54 % | 57,9 % en Valparaíso (dentro de 0,5 pp) | Respaldado |
| J-023 | Figura 9 | Comunas con movilidad anual media mayor al 5 % del stock | 7 comunas de 346 | Reejecución Stata 17 sobre receta original del autor | Exactamente 7 comunas (sobre 345; 7.ª = 5,10 %, 8.ª = 4,37 %) | Respaldado |
| J-024 | Figura 10 | Salidas de establecimientos municipales en básica exclusiva | ~950 salidas (76 %) | Planilla hoja tipo (fila 72): 953 de 1.260 (75,63 %) | 941 salidas (1,3 % bajo el productor) | Respaldado |
| J-025 | Figura 14 | Brecha SIMCE significativa en particulares subvencionados que cierran | ~10 % significativa | Reejecución Stata 17 y Python sobre panel 2014: 10,2036 (IC excluye 0) | 10,63 % en panel principal | Respaldado |
| J-026 | Figura 15 | Brecha PSU de matemáticas en particulares subvencionados | 10,0 puntos | Reejecución Stata 17 y Python: 8,7291 | 10,4028 (tras corregir un error previo de 11,25) | Respaldado |
| J-027 | Figura 16 | Diferencias significativas solo en los dos quintiles superiores | Q4 y Q5 | Planilla hoja desvest: dos bloques dan Q4 y Q5 con IC disjuntos | Q4 y Q5 | Respaldado |
| J-028 | Figura 4 | Movilidad neta, ciclo PIB, absorción municipal y sendas opuestas 1998/2003/2006 | Prosa de sensibilidad macroeconómica y absorción municipal | Planilla hojas datos y pib (1993–2012) + chart4.xml (80/80 exacto) | PIB rezagado PP (*r* = +0,706; *p* = 0,0005) y 1998/2003/2006 sostenidos; sin evidencia de absorción municipal (*r* = −0,018; *p* = 0,94; IC 95 % −0,46 a +0,43; saldo municipal < 0 en 18/20 años) | Error de 2014 (prosa parcial) |
| J-029 | Figura 5 | Crecimiento anual de la subvención (1985–2012) e intercambio por dependencia | Dos paneles (subvención y flujos) | Planilla hojas subxmes y datos + gráficos chart5.xml y chart6.xml | 6/6 barras subvención (dif. < 10⁻¹²) y 40/40 puntos exactos; prosa L156 reubicada en J-028 | Respaldado |
| J-030 | Figura 7 | Movilidad en ciudades menores de 15.000 habitantes (6 regiones) | ~80 % | Receta de tabulados en Stata 17 y Python: partición capital/no capital | 78,34 % por capital regional; 11 % con umbral < 15.000 hab. | Error de 2014 |
| J-031 | Figura 13 | Estabilidad de brechas SIMCE entre años, niveles (4.º, 8.º, 2.º medio) y áreas | Estabilidad temporal y transversal | Planilla hoja simce ↔ chart13.xml (10/10 exacto) + EE agrupados por RBD | Signo negativo en 6/6 pares (*p* ≤ 0,0017), pero 8.º se amplía significativamente de −0,25 % (2000) a −8,06 % (2011) (dif. −7,81 pp; EE 1,54; *z* = −5,08; *p* < 0,0001) y municipales 2.º medio cruzan cero | Error de 2014 (prosa parcial) |
| J-032 | Figura 17 | Estabilidad y especificaciones de los seis modelos MCO/HLM (coefplot) | Seis especificaciones descritas en prosa | Log de reejecución multinivel (líneas 1440–2040, 6 modelos exactos) | Señal de cierre estable (−4,04 a −5,38; *p* ≤ 0,019) en 5 modelos; 4.º modelo (Lenguaje RM) tiene 1 clúster y EE faltantes, y 2.º MCO no quita controles ni agrupa por colegio | Error de 2014 (especificación) |
| J-033 | Figura 18 | Estabilidad tras imputación por mediana RBD y cobertura muestral | Estabilidad y salto de cobertura de 72 % a ~90 % | Log multinivel y panel jerárquico (*N* = 255.431; 241.540 válidos; 244.310 en mdesc) | Señal de cierre estable (−5,09 vs. −5,21 y −5,11; *p* < 0,001), pero cobertura real sube de 71,9 % a 81,3 % (80,4 % sobre mdesc), aritméticamente imposible llegar a 90 % | Error de 2014 (cobertura) |
| J-034 | Figura 10 | Entradas y porcentaje de particulares subvencionados | 900 (67 %) | Planilla hoja tipo: fila 56 son entradas B+B-PV (901/1.365 = 66,01 %) y fila 58 total entradas (1.450/2.160 = 67,13 %) | Reconstrucción corregida: 873/1.305 = 66,90 % en B+B-PV y 1.413/2.082 = 67,87 % total (0 errores abiertos) | Error de 2014 |
{: .table--compact .table--scroll}

### Revisión posterior y cierre de los 34 juicios (2026-12-13)

Para cerrar los casos que habían quedado abiertos o con límite declarado en la revisión inicial de septiembre y contrastar nuevamente los 26 juicios restantes, se ejecutó una revisión posterior reproducible contra las planillas originales, los gráficos XML incrustados en el manuscrito de 2014, las salidas de Stata y los paneles reconstruidos.

{: .table-caption}
**Tabla A4b.** Evolución del balance de 34 juicios entre la versión inicial y la revisión posterior

| Categoría de veredicto | Revisión inicial (2026-09-05) | Revisión posterior (2026-12-13) | Cambio explicado |
|---|---:|---:|---|
| Respaldados con tercera fuente | 15 | 18 | +3: corrección de universo/calendario en J-009 y J-014 y verificación de J-029 (6/6 y 40/40) |
| Errores o matices exclusivos de 2014 (corregidos/medidos) | 10 | 15 | −2 reclasificados como respaldados; +7 cierres cuantitativos (J-018, J-020, J-028, J-031, J-032, J-033 y J-034) |
| Calce heredado (corregido) | 1 | 1 | Sin cambios (J-001, escala del IHH corregida) |
| Error en ambos lados (abierto hoy) | 1 | 0 | −1: J-034 resuelto tras recomputar entradas B+B-PV (873/1.305 = 66,90 %) |
| Límites declarados / estructurales / solo procedencia | 7 | 0 | −7: todos contrastados cuantitativamente con fuentes primarias |
{: .table--compact .table--scroll}

Cuatro resultados sintetizan la revisión posterior: (1) **dos ajustes de universo y calendario**: J-009 había comparado las cuotas sin filtro de la Figura 1 contra la tabla filtrada de 2.160/2.065 introducida páginas después con nota explícita, y J-014 había agrupado las salidas municipales por último año activo (*t−1*) en lugar del año efectivo de cierre (*t*); (2) **lectura corregida en J-034**: la fila 56 de la hoja de tipos suma entradas de básica y básica-párvulos (747 + 618 = 1.365, con 901 subvencionados = 66,01 %), no salidas, y al corregir el etiquetado nuestra reconstrucción da 873 de 1.305 (66,90 %) y 1.413 de 2.082 (67,87 %) en el total; (3) **patrón editorial unificado de truncamiento a tres decimales**: explica de una sola vez la varianza del Cuadro 7 (J-013), 19/20 coeficientes y 18/20 EE del Cuadro 5 (J-018, con tres celdas residuales coincidentes por redondeo a ≤ 0,000102) y los 12/12 términos y EE delta del Cuadro 8 (J-020); y (4) **contraste cuantitativo de figuras de prosa y especificación**: confirma los núcleos descriptivos de las Figuras 4, 13, 17 y 18 mientras acota con exactitud dónde la prosa de 2014 exageró la estabilidad temporal (*z* = −5,08; *p* < 0,0001 entre 2000 y 2011), la absorción municipal (sin evidencia con esta medida, *r* = −0,018; *p* = 0,94; IC 95 % −0,46 a +0,43), la cobertura imputada (81,3 % real frente al 90 % citado, imposible con un aumento muestral de 173.751 a 196.458 = 1,1307×) o las especificaciones ejecutadas en el código.

*Acceso a datos y código:* los microdatos administrativos del Ministerio de Educación utilizados para reconstruir y extender la serie están sujetos a restricciones de acceso y no tienen depósito abierto con DOI. Los artefactos agregados sin identificadores individuales o escolares que alimentan las figuras y verificadores de esta serie se publican junto al sitio; la liberación depurada del código de replicación queda pendiente de empaquetado público.

## 5. Regla puente hacia las entregas II–V: RCID v1 (definida; validación empírica en la parte II)

Mientras la tesis de 1992–2012 solo contaba salidas brutas de RBD en el directorio (2.069), el enlace longitudinal de estudiantes desde 2004 permitió formular la **Regla de Cierre Escolar Inferido desde los Datos (RCID v1)**. En esta entrega la regla queda definida de forma transparente; su contraste empírico y su comportamiento en modelos longitudinales se evalúan en la parte II.

{: .table-caption}
**Tabla A5.** Embudo de depuración de cierres inferidos RCID v1 (2005–2025)

| Nivel RCID v1 | Regla operativa | Serie 2005–2025 | 2005–2015 | 2016–2025 |
|---|---|---:|---:|---:|
| **D0 (salida bruta)** | Cierres permanentes con matrícula positiva en *t−1* y cero matrícula o cierre administrativo desde *t* en adelante, sin reapertura | 1.981 | 1.635 | 346 |
| **D1 (directorio estricto)** | Descuenta continuidades de directorio, anexos con casa matriz activa, consolidaciones parvularias y reemplazos registrados de RBD | 1.807 | 1.477 | 330 |
| **D2 con censura 2025 incluida** | Descuenta absorciones en bloque (≥ 10 alumnos basales y asignados, ≥ 70 % trasladado a un mismo receptor estable en *t* y *t+1*, con IHH de destinos ≥ 5.000) | 1.678 | 1.382 | 296 |
| **D2 estricto (*t+1* completo)** | Exige observar completo el año siguiente al cierre, descontando 30 eventos recientes de 2025 aún censurados a la derecha | 1.648 | 1.382 | 266 |
{: .table--compact .table--scroll}

Dos precisiones técnicas acompañan a la Tabla A5. Primero, en el filtro de absorciones en bloque, el denominador exige al menos 10 alumnos en la cohorte basal y al menos 10 alumnos asignados en el año siguiente; cuando al menos 70 % de los estudiantes se concentra en un único colegio receptor, el IHH de destinos ya alcanza al menos 4.900 (0,7² × 10.000), por lo que el requisito adicional de IHH de destinos ≥ 5.000 actúa como confirmación de alta concentración en ese receptor y descarta casos de borde. Segundo, la marcada caída de eventos entre 2005–2015 (1.382) y 2016–2025 (296, o 266 en versión estricta) refleja tanto el cambio de régimen regulatorio como diferencias de horizonte y censura, cuyo análisis detallado corresponde a las entregas siguientes.

{% assign part_five_post = site.posts | where: 'ref', 'vaciamiento-escolar-reconversion-cuidados' | where: 'lang', 'es' | first %}En las [entregas II]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/' | relative_url }}) a {% if part_five_post %}[V]({{ part_five_post.url | relative_url }}){% else %}V (próximamente){% endif %}, esta arquitectura se extiende con la matrícula oficial hasta 2026 para analizar cierres recientes, trayectorias escolares, acceso a educación superior y reconversión de infraestructura escolar hacia cuidados.
