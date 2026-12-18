---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Anexo de la parte IV: cohortes escolares, verificación SIES hasta 2026 y diagnóstico de soporte"
description: "Calendarios, denominadores, libro de tamaños muestrales, verificación cruzada en Python, R y Julia, estudio de eventos y diagnóstico de soporte DML/IPW."
permalink: /datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/anexo-metodologico/
ref: tesis-post4-anexo-metodologico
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
<!-- scientific-state: DESCRIPTIVE_ONLY -->
<!-- publication-readiness: READY_FOR_PUBLICATION -->

{% include thesis-series-nav.html current=4 %}

El [artículo principal]({{ '/datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/' | relative_url }}) presenta las tres preguntas y las conclusiones en lenguaje llano. Este anexo documenta el calendario, las definiciones D1 y D2, el libro de tamaños muestrales, la verificación exploratoria SIES 2007–2026, la verificación cruzada entre Python, R y Julia, el estudio de eventos intra-liceo y el diagnóstico algebraico de soporte para estimadores basados en propensión. El diseño compara generaciones escolares; no sigue a las mismas personas antes y después ni identifica efectos causales.

## Dos generaciones y un calendario común

Llamo **G** al año del evento y **g** al curso inicial de enseñanza media: primero, segundo o tercero. Distingo dos definiciones de exposición usadas en la serie: **D1** marca toda pérdida estricta de oferta escolar en el registro, mientras **D2** retiene solo cierres reales confirmados tras depurar fusiones, cambios de código y reapariciones mediante reconstrucción longitudinal. La generación anterior estaba matriculada en G−5; la posterior, en G−1. Si **B** es el año basal, el primer año posterior al egreso escolar esperado es B+5−g bajo avance regular:

| Generación | Año basal | Primer año posterior al egreso esperado |
|---|---|---|
| Anterior | G−5 | G−g |
| Posterior | G−1 | G+4−g |
{: .table--compact .table--scroll}

Por ejemplo, primero medio en 2015 conduce a cuarto medio en 2018 y al primer año posterior en 2019; la ventana de acceso comprende 2019 y 2020. La etiqueta generación anterior no garantiza que su resultado sea estrictamente anterior a G: con G = 2016 y primero medio basal en 2011, el acceso cae en 2015–2016, la persistencia en 2015–2017 y la titulación en 2015–2020. El calendario esperado no se recalcula según el egreso efectivo de cada estudiante, por lo que mezcla posibles atrasos escolares con decisiones postsecundarias.

El diseño primario de cohortes repetidas cubre eventos entre 2009 y 2024 (y hasta 2025 en la alerta de acceso a un año). La serie parte en 2009 porque la generación G−5 exige matrícula escolar desde 2004. Las eras histórica (2009–2015) y moderna (2016–2024/2025) se mantienen separadas porque cambian las fuentes documentales y porque el corte de 2016 coincide con la entrada de la Gratuidad universitaria, a lo que se suman la Ley de Inclusión 20.845 y la pandemia de COVID-19 (2020–2021) como choques estructurales que afectan asistencia, composición y matrícula SIES.

## Qué se cuenta en cada resultado

El denominador es la cohorte escolar basal elegible, con identificación válida y seguimiento completo dentro de las celdas comparables; nunca se restringe a ingresantes. Los conteos exactos de estudiantes se publican solo para el acceso primario agregado de dos años en cada era (generación posterior); los conteos de escuelas abarcan ambas generaciones. Los demás contrastes omiten conteos de personas por privacidad combinada.

| Resultado | Registro requerido desde el primer año posterior al egreso esperado |
|---|---|
| Acceso observado | Al menos una matrícula de pregrado SIES durante dos años. No acredita primera entrada de la persona. |
| Destinos | En esos mismos dos años: solo universidad, solo instituto profesional o centro de formación técnica, ambos tipos, o ninguno. Un tipo desconocido se trata como información incompleta. |
| Persistencia registrada | Matrícula en al menos dos años distintos de una ventana de tres; no necesariamente consecutivos. |
| Titulación observada | Al menos un título de pregrado durante seis años calendario, incluidos los extremos. |
{: .table--compact .table--scroll}

SIES corresponde al Servicio de Información de Educación Superior. El extracto de matrícula cubre 2007–2026 y el de títulos, 2007–2025. El seguimiento moderno permite agregar acceso en dos años para 2016–2024 (con la cohorte 2025 censurada a la derecha hasta SIES 2027), alerta de acceso a un año para 2016–2025, persistencia para 2016–2023 y titulación para 2016–2019. Tampoco todos los años reúnen los mismos grados: en persistencia y titulación, tercero medio es el único grado que aporta en sus extremos modernos de 2023 y 2019; las exclusiones obedecen a seguimiento incompleto o falta de comparador elegible —segundo medio de 2023 tiene ventana completa, pero sin comparador suficiente—, y básica superior queda fuera de esta entrega. Seguimiento incompleto, falta de comparadores y supresión por privacidad son estados distintos y ninguno se reemplaza por cero.

## Cómo se construye el contraste e incertidumbre

El pareo principal exige igual año de evento, región, dependencia, ruralidad, código de enseñanza y curso basal, con las cuatro combinaciones presentes en cada celda (escuelas con evento y controles, en generación anterior y posterior). Los controles principales no registran un evento D1 en el inventario 2005–2024; eso selecciona escuelas supervivientes y puede sesgar la comparación. Conservar controles de la misma comuna favorece soporte local pero permite desplazamientos hacia ellos.

Dentro de cada celda se calcula el cambio entre generaciones en escuelas con evento y se resta el cambio de los controles; luego se agregan celdas con pesos de estudiantes tratados de la generación posterior. Restar cambios no garantiza tendencias paralelas en ausencia del evento (Roth et al. 2023).

El remuestreo multiplicativo por escuelas del diseño primario usa 9.999 réplicas y entrega intervalos del 97,5 % para acceso en las dos eras, 98,75 % para la familia de destinos y 95 % para seguimiento. La heterogeneidad aplica Holm (1979) dentro de familias predefinidas. No corresponde comparar la significación de dos filas como prueba formal de que sus efectos difieren (Gelman y Stern 2006). El diagnóstico de varianza de dos vías (escuela y estudiante repetido) mantiene el punto y arroja cocientes de varianza de 0,99861 a 1,00519 frente al agrupamiento escolar CR0 en los 16 resultados agregados, sin resolver la fragilidad de pocos liceos tratados.

Un identificador inválido excluye a la persona del estimando de identificación válida; un identificador válido sin registro SIES refleja ausencia en el extracto, no necesariamente ausencia real de estudios superiores. Las cotas de capacidad nacional de enlace abarcan −80,95 a +74,03 puntos en la era histórica y −71,70 a +66,18 en la moderna: son demasiado amplias para fijar una dirección por sí solas.

## Resultados y cobertura de los ocho desenlaces primarios

La tabla está expresada en puntos porcentuales (intervalos al 97,5 % para acceso a dos años, 98,75 % para destinos y 95 % para año exacto, persistencia y titulación).

| Desenlace | 2009–2015: contraste [intervalo] | 2016–2024: contraste [intervalo] |
|---|---:|---:|
| Matrícula observada en dos años | −2,31 [−5,26; +0,29] | −2,43 [−5,67; +1,27] |
| Matrícula en el año nominal exacto | −1,71 [−4,04; +0,17] | −2,10 [−5,56; +1,57] |
| Solo universidad en dos años | −2,07 [−4,18; −0,23] | +0,83 [−2,59; +3,88] |
| Solo IP/CFT en dos años | −0,31 [−2,97; +2,40] | −2,61 [−5,51; +1,00] |
| Ambos tipos en dos años | +0,07 [−0,33; +0,43] | −0,64 [−1,93; +0,18] |
| Ningún registro superior en dos años | +2,31 [−0,61; +5,58] | +2,43 [−1,68; +6,05] |
| Matrícula en al menos dos de tres años | −3,13 [−5,30; −1,20] | −1,90 [−5,01; +1,31] |
| Título de pregrado en seis años | −1,47 [−2,69; −0,28] | −2,28 [−5,56; +0,71] |
{: .table--compact .table--scroll}

En la columna moderna, persistencia cubre 2016–2023 y título 2016–2019; en acceso a dos años, 2023 y 2024 aportan solo tercero medio. La variante de años comunes retiene solo años con soporte simultáneo en primero, segundo y tercero medio (2010–2015 y 2016–2022 para acceso; 2016–2021 para persistencia; 2016–2017 para título). *Ningún registro* es el complemento aritmético del acceso en dos años, no una señal independiente.

## Sensibilidades del diseño pareado y factibilidad DR-DiD

| Comparación predefinida | Resultado observado | Límite |
|---|---|---|
| Atributos escolares estables, controles de otra comuna y años con tres grados | Los 16 agregados por variante están estimados; acceso conserva punto negativo en ambas eras. | Cambian población o comparador; coincidencia de signo no demuestra equivalencia ni ausencia de interferencia. |
| Estandarización de edad y género basales | Los 16 agregados están estimados; acceso moderno pasa de −2,43 a −1,59 puntos. | Exige soporte de categorías presentes entre tratados; no atribuye la diferencia a un mecanismo individual. |
| Efectos fijos como diagnóstico | Los 16 agregados están estimados; acceso histórico −2,47 [IC 95 %: −4,85; −0,21] frente al primario −2,31 [IC 97,5 %: −5,26; +0,29]. | Usa otros pesos, estimando y nivel de confianza; sus cruces de cero no prueban diferencia formal. |
| Controles sin D1 observado más D1 futuro, dos horizontes | Los 16 agregados de cada horizonte están estimados y el acceso queda cercano al primario. | En 180 filas elegibles combinadas (76 y 104) no aportó ningún control D1 futuro; ahí la semejanza no prueba robustez. |
| Solo controles D1 futuro, dos horizontes | 15 de 16 agregados bajo horizonte de desenlace y 16 de 16 bajo exposición escolar; título moderno bajo horizonte de desenlace pierde soporte. | Cambian muestra y comparador; varios resultados modernos tienen menos de diez escuelas tratadas y precisión escolar débil. |
| Varianza de dos vías escuela por estudiante | Puntos idénticos al primario; cociente de varianza escolar 0,99861–1,00519. | La aproximación CR0 no resuelve pocos conglomerados tratados ni identifica efectos. |
| Generaciones anteriores A y estrictamente previas B | A conserva G−6/G−5 y G−7/G−6 aunque ventanas lleguen a G; B exige que ambas terminen antes de G. En acceso moderno G−6/G−5: A −3,12 [−5,24; −0,68] y B −2,28 [−5,09; +0,70]. | B excluye primero medio y recalcula soporte y pesos; para título, las 96 filas de B (48 por variante) quedan no estimables por superposición temporal, nunca cero. |
| Heterogeneidad por grado, dependencia, ruralidad y región | 800 pares predefinidos: 388 estimables y 412 sin soporte o protegidos por privacidad; 34 tienen p de Holm menor que 0,05. | Holm opera dentro de familias desenlace por era (65 o 35 pruebas), no sobre las 800 juntas; acceso y ausencia duplican señales. |
{: .table--compact .table--scroll}

En persistencia moderna, el contraste tardío A arroja −2,41 [IC 95 %: −4,50; −0,07] en 2016–2024; con solo controles futuros bajo horizonte de desenlace da −10,02 [−19,51; −0,81] en 2016–2017 (cuatro liceos), y la titulación histórica con ese comparador da +4,05 [−0,64; +8,80] en 2009–2014 (27 liceos). Para el acceso histórico con solo controles futuros, el punto pasa a +0,73 (exposición escolar) y +1,03 (horizonte del desenlace), ambos cruzando cero. El inventario exhaustivo registra 4.992 estados de cobertura, 2.200 estados de sensibilidades, 144 claves primarias y 800 pares de heterogeneidad.

{% assign reset_figure = site.data.tesis_reset_figures["post4-sensitivity-comparison-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset/sensitivity" csv="post4-sensitivity-comparison-all.csv" %}

{% assign reset_figure = site.data.tesis_reset_figures["post4-sensitivity-comparison-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset/sensitivity" csv="post4-sensitivity-comparison-all.csv" %}

[Tabla accesible de comparaciones]({{ '/assets/images/tesis-post4/scientific-reset/sensitivity/post4-sensitivity-comparison-table-es.html' | relative_url }})

<details class="post3-methods">
<summary>Ver los 22 contrastes de comparación y sus intervalos</summary>
<div class="tabla-desliza" role="region" tabindex="0" aria-label="Sensibilidades de comparación. Se omiten conteos de personas para proteger la privacidad.">
{% include tesis-reset-tables/post4-sensitivity-comparison-table-es.html %}
</div>
</details>

En las pruebas entre generaciones anteriores del corte 2016–2024, el análogo histórico G−6/G−5 marca −0,35 [IC 97,5 %: −1,55; +0,82] y la prueba más temprana G−7/G−6 arroja −1,17 [−3,15; +1,13] en 2016–2024 (con ventanas enteramente previas en esa era; en la era histórica el calendario limita el soporte a 2010–2015 y 2011–2015):

{% assign reset_figure = site.data.tesis_reset_figures["post4-sensitivity-calendar-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset/sensitivity" csv="post4-sensitivity-calendar-all.csv" %}

{% assign reset_figure = site.data.tesis_reset_figures["post4-sensitivity-calendar-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset/sensitivity" csv="post4-sensitivity-calendar-all.csv" %}

[Tabla accesible del calendario]({{ '/assets/images/tesis-post4/scientific-reset/sensitivity/post4-sensitivity-calendar-table-es.html' | relative_url }}) · [Matriz accesible de ventanas]({{ '/assets/images/tesis-post4/scientific-reset/sensitivity/post4-sensitivity-calendar-window-matrix-es.html' | relative_url }})

<div class="tabla-desliza" role="region" tabindex="0" aria-label="Calendario A/B. Se omiten conteos de personas para proteger la privacidad.">
{% include tesis-reset-tables/post4-sensitivity-calendar-table-es.html %}
</div>

<details class="post3-methods">
<summary>Ver las ventanas completas por desenlace y grado</summary>
<div class="tabla-desliza" role="region" tabindex="0" aria-label="Finales de ventanas relativos al año G del evento; G no es estrictamente previo. B exige que ambas generaciones terminen antes de G, además de soporte observado.">
{% include tesis-reset-tables/post4-sensitivity-calendar-window-matrix-es.html %}
</div>
</details>

La comprobación de factibilidad del estimador DR-DiD para cortes repetidos de Sant’Anna y Zhao (2020) examinó 152 estratos históricos y 72 modernos; fallaron 39 y 29 respectivamente por separación o soporte insuficiente, dejando los ocho desenlaces de cada era no estimables sin recortar estratos.

## Libro de tamaños muestrales y balance basal (2016–2025)

Como los requisitos de ventana, covariables y pareo varían entre diseños, el número de establecimientos tratados cambia según la especificación. La siguiente tabla concilia todas las cuentas de la era moderna y distingue explícitamente los dos sentidos del número 29:

| Especificación o universo moderno | Tratados (escuelas o liceo-cohortes) | Controles / total observaciones | Motivo de la diferencia muestral |
|---|---:|---:|---|
| Cierres confirmados en cohorte G = 2025 (todos los niveles) | 29 establecimientos (D1 y D2) | — | Total nacional básica y media en 2025; no confundir con las 29 liceo-cohortes D2 de tercero medio en 2016–2024. |
| Panel exploratorio tercero medio D2 (2016–2025) | 35 liceos únicos (36 liceo-cohortes, 25 comunas) | 27.750 liceo-cohortes (total 27.786) | Universo completo antes de exigir notas y asistencia basales. |
| Regresión transversal FE 1 año y diagnóstico DML (2016–2025) | 35 liceo-cohortes D2 (34 liceos únicos) | 27.731 liceo-cohortes (total 27.766) | Excluye 20 liceo-cohortes sin notas o asistencia completas en G−1 (1 tratado y 19 controles); suma 1.096 estudiantes tratados entre 2.099.080. |
| Regresión transversal FE muestra común 1 y 2 años (2016–2024) | 29 liceo-cohortes D2 (28 liceos únicos) | 24.816 liceo-cohortes (total 24.845) | Restringe a G ≤ 2024 (excluye los 6 liceo-cohortes D2 de 2025 censurados a 2 años hasta SIES 2027). |
| DiD intra-liceo G frente a G−5 (acceso 1 año, 2016–2025) | 32 liceo-cohortes D2 | 25.412 liceo-cohortes (total 25.444) | Exige observar la tasa SIES a 1 año rezagada cinco años (G−5) en el mismo establecimiento. |
| Cohortes repetidas pareadas acceso 2 años (primario 2016–2024) | 27 liceos (ambas generaciones) | 806.153 obs. estudiante-cohorte post. | Pareo exacto en celdas de seis variables para primero, segundo y tercero medio con seguimiento completo a 2 años. |
| Cohortes repetidas pareadas acceso 1 año (extensión 2016–2025) | 33 liceos (74 estratos) | 1.302 liceos de control | Extiende el pareo exacto hasta G = 2025 bajo ventana de 1 año. |
| Controles futuros ampliados hasta 2026 (acceso 2 años) | 18 liceos tratados | 27 controles futuros | Restringe comparadores a establecimientos que cierran después de la ventana del desenlace. |
| Pre-tendencias extendidas hasta G = 2025 (G−6/G−5 y G−7/G−6) | 38 y 37 liceos tratados | — | Comparaciones entre generaciones previas con soporte completo de acceso a 2 años. |
{: .table--compact .table--scroll}

En el panel de regresión y soporte SIES 2007–2026 (22.239.550 registros estudiante-año), las 35 liceo-cohortes tratadas D2 de tercero medio con covariables completas (34 liceos únicos) suman 1.096 estudiantes tratados (prevalencia ponderada 0,052 % sobre 2.099.080); sobre ese grupo, una brecha de −5,45 puntos porcentuales equivale a aproximadamente 60 estudiantes. Por la desigualdad de matrícula entre liceos tratados, el tamaño efectivo de conglomerados —calculado como el tamaño muestral efectivo de Kish (1965) ponderado por matrícula tratada, distinto del estadístico $G^*$ de Carter, Schnepel y Steigerwald (2017)— es **19,53 liceos**:

$$G_{\mathrm{eff}} = \frac{(\sum_s n_s)^2}{\sum_s n_s^2} = 19{,}53$$

El balance basal en G−1 confirma una selección negativa severa previa al cierre (las covariables de tamaño, notas y asistencia se miden en G−1, dentro de la contracción previa de matrícula de −37,5 % documentada en la Parte II, lo que constituye un límite explícito de controles potencialmente contaminados):

| Covariable basal en G−1 (tercero medio, 2016–2025) | Diferencia de medias estandarizada (SMD, D2 frente a controles) |
|---|---:|
| Tamaño de cohorte en tercero medio (log n) | −1,12 (−1,1162) |
| Asistencia media en G−1 | −1,05 (−1,0489) |
| Promedio de notas en G−1 (GPA) | −0,62 (−0,6153) |
| Acceso SIES a 1 año rezagado 5 años (G−5) | −0,55 (−0,5456) |
| Edad media | +0,51 (+0,5138) |
| Modalidad científico-humanista (HC) | −0,35 (−0,3513) |
| Proporción femenina | −0,35 (−0,3509) |
{: .table--compact .table--scroll}

En el diagnóstico exploratorio no ponderado a nivel liceo-cohorte (prevalencia bruta de 0,13 %), tanto la regresión logística como los árboles potenciados (HGB) concentran la mayoría de tratados por debajo de 0,01: en logit no ponderado la mediana tratada es 0,00227 (p05 = 0,00029, p95 = 0,06474, máximo 0,16616) frente a 0,00051 en controles (88,89 % de tratados bajo 0,01); en HGB no ponderado la mediana tratada es 0,00145 (máximo 0,21056) frente a 0,00057 en controles (86,11 % bajo 0,01).

## Extensión con Matrícula Oficial 2026 y estándar de dos años

Al incorporar el directorio y la matrícula escolar oficial 2026 junto con SIES 2026, se confirman 29 establecimientos cerrados en G = 2025 bajo D1 y D2 (sin exclusiones por flujo) y 63 establecimientos provisionalmente inactivos en 2026 sobre el directorio 2025 (46 cierres código 3, 12 recesos código 2 y 5 en otros estados; 58 al cruzar con matrícula activa 2025), que permanecen fuera de la clasificación definitiva hasta completar seguimiento.

Para G = 2025, el acceso estándar a dos años permanece censurado a la derecha hasta SIES 2027. La ganancia entre el primer y el segundo año demuestra por qué la ventana de un año no reemplaza el estándar de dos años:

| Período (estudiantes de tercero medio) | Estudiantes totales | Matrícula SIES año 1 (%) | Matrícula SIES en 2 años (%) | Ganancia del año 2 (pp) | Entrada diferida entre ausentes año 1 (%) | Participación de diferidos en ingresantes 2 años (%) |
|---|---:|---:|---:|---:|---:|---:|
| Era histórica (2009–2015) | 1.599.602 | 45,31 | 64,62 | +19,31 | 35,31 | 29,88 |
| Era moderna (2016–2024) | 1.989.970 | 49,75 | 71,19 | +21,44 | 42,67 | 30,12 |
{: .table--compact .table--scroll}

Principales comprobaciones con los registros hasta 2026:

- **Acceso oportuno a 1 año (cohortes repetidas pareadas 2016–2025):** contraste de **−2,15 puntos porcentuales** (IC 95 % de −5,43 a +1,69; 33 liceos tratados, 1.302 controles, 74 estratos). En coherencia estricta con la política de privacidad combinada detallada al cierre, aquí se omiten las tasas por brazo; además, esta extensión empleó 400 réplicas bootstrap (frente a 9.999 en el diseño primario), lo que limita la precisión fina en las colas del intervalo.
- **Supervivencia de controles (2025–2026):** sobre el conjunto de 3.153 liceos de comparación modernos de 2016–2024, únicamente **11 liceos (0,35 %)** presentaron cierre confirmado en 2025 o inactividad provisional en 2026 (muy por debajo del umbral de alerta del 5 %). Esto acota la contaminación posterior a 2024, sin eliminar el sesgo de supervivencia acumulado entre 2005 y 2024.
- **Controles futuros ampliados hasta 2026:** el acceso moderno a dos años arroja +0,42 puntos (IC 97,5 % de −5,22 a +7,45; 18 liceos tratados y 27 controles futuros) y el acceso al año exacto +0,76 puntos (IC 95 % de −5,30 a +7,25; 23 tratados y 28 controles futuros).
- **Pre-tendencias extendidas hasta G = 2025 (acceso a dos años):** G−6 frente a G−5 marca −0,55 puntos (IC 97,5 % de −2,63 a +1,62; 38 liceos tratados) y G−7 frente a G−6 marca −0,89 puntos (IC 97,5 % de −2,35 a +0,96; 37 liceos tratados).

## Verificación cruzada entre motores (Python, R y Julia) y descomposición horizonte frente a composición

Para verificar estabilidad numérica e inferencial sin exportar microdatos, ejecuté las especificaciones transversales de tercero medio en tres motores independientes: **Python 3.12** (pyfixest 0.70.1, wildboottest 0.3.2 con método de respaldo por puntaje FWL Webb de 1.999 réplicas en modelos principales y 999 en destinos, y scikit-learn 1.10.0), **R 4.6.2** (fixest 0.14.2 con covarianza ponderada por cohorte y FWL Webb WCB de 1.999 réplicas) y **Julia 1.10.12** como tercer motor independiente (FixedEffectModels.jl con FWL Webb WCB restringido de 4.999 réplicas). Conviene recordar que incluso el WCB de Webb pierde desempeño cuando el número de conglomerados tratados es muy bajo (MacKinnon y Webb 2017, 2018).

La especificación transversal ponderada por matrícula ajusta efectos fijos de región por año y dependencia por modalidad (científico-humanista o técnico-profesional), más covariables en G−1 de edad media, proporción femenina, tamaño logarítmico, ruralidad, promedio de notas y asistencia media. Los motores coinciden exactamente hasta la cuarta decimal:

| Estimando moderno (tercero medio D2, controles académicos en G−1) | Python (pp) | R (pp) | Julia (pp) | EE CRV1 (pp) | Dif. máx. (pp) | WCB p (Py / R / Jl) |
|---|---:|---:|---:|---:|---:|---|
| Acceso estándar SIES 2 años · 2016–2024 (29 D2, escuela) | −2,7482 | −2,7482 | −2,7482 | 2,0455 | 0,0000 | 0,2115 / 0,2040 / 0,2184 |
| Acceso 1 año · 2016–2024 muestra común (29 D2, escuela) | −3,8827 | −3,8827 | — | 2,2026 | 0,0000 | 0,0885 / 0,1085 / — |
| Acceso 1 año · 2016–2024 muestra común (29 D2, comuna) | −3,8827 | −3,8827 | — | 2,2150 | 0,0000 | 0,1060 / 0,1105 / — |
| Alerta acceso 1 año · 2016–2025 (35 D2, escuela) | −5,4516 | −5,4516 | −5,4516 | 2,2130 | 0,0000 | 0,0215 / 0,0265 / 0,0218 |
| Alerta acceso 1 año · 2016–2025 (35 D2, comuna) | −5,4516 | −5,4516 | −5,4516 | 2,2127 | 0,0000 | 0,0270 / 0,0235 / 0,0282 |
{: .table--compact .table--scroll}

**Descomposición exacta del salto de −5,4516 a −2,7482 (+2,7034 pp).** Al estimar el acceso a 1 año sobre la misma muestra común 2016–2024 de 29 liceo-cohortes D2 (28 liceos únicos, 24.845 observaciones), el coeficiente pasa a **−3,8827 pp** (EE 2,2026; IC 95 % analítico de −8,20 a +0,44; WCB p = 0,089–0,111) y cruza cero. Así, **58 % (+1,5689 pp)** de la diferencia total entre −5,45 y −2,75 proviene de la **composición de los seis liceo-cohortes de G = 2025** (que no se reportan aparte por regla de privacidad menor a diez liceos tratados), y el **42 % restante (+1,1345 pp)** corresponde al **efecto puro del horizonte** al pasar de uno a dos años sobre exactamente las mismas 29 unidades.

Tres diagnósticos complementarios acotan esta tabla:

1. **Sensibilidad a covariables y confusores no observados.** Omitir notas y asistencia en el acceso a 1 año (modelo base) amplía la brecha de −5,45 a −8,57 puntos (EE = 2,28; WCB p = 0,002): las covariables académicas observables absorben más de un tercio de la diferencia del modelo base. El valor de robustez de Cinelli y Hazlett (2020) con q = 1 es de apenas 4,30 % en la alerta de 1 año 2016–2025 (agrupado por escuela; calculado directamente desde el estadístico t = −2,4634 y gl = 3.143 del modelo) y de 3,11 % en la muestra común 2016–2024.
2. **Era previa a la Gratuidad (2009–2015).** La misma regresión transversal de acceso a 2 años con controles académicos arroja −1,64 puntos (EE = 2,22; WCB p = 0,482; 81 liceo-cohortes tratadas).
3. **Destinos a 1 año (2016–2025, 35 liceo-cohortes D2, 3.144 conglomerados escolares).** El contraste en instituciones acreditadas es −5,67 pp (EE = 2,20; IC 95 % −9,98 a −1,35; WCB p = 0,012; p ajustado de Holm sobre los cuatro destinos = 0,048), mientras universidades totales (−3,55 pp; WCB p = 0,151; Holm = 0,453), IP/CFT (−1,93 pp; WCB p = 0,238; Holm = 0,476) y universidades del CRUCH (−1,60 pp; WCB p = 0,328; Holm = 0,476) cruzan cero individualmente. Como universidad (−3,55) más IP/CFT (−1,93) suman −5,48 pp —prácticamente el total (−5,45 pp)—, la señal en acreditadas refleja su cobertura casi total del sistema SIES, no concentración en un nicho específico.

## Contrastes intra-liceo y estudio de eventos D2 (Sun y Abraham 2021)

Al descontar el nivel propio de cada establecimiento mediante diferencias en diferencias G frente a G−5 (acceso a 1 año, 32 liceo-cohortes D2, 2.994 conglomerados escolares), el contraste baja a **−3,026 puntos porcentuales** (EE = 2,393; IC 95 % de −7,72 a +1,67; WCB p = 0,218), mientras el placebo de nivel en G−5 arroja **−1,563 puntos** (exacto −1,5626; EE = 2,318; WCB p = 0,530; se muestran tres decimales para distinguirlo del PLR posterior de −1,557).

Complementariamente, estimé en R (fixest) un estudio de eventos intra-liceo de Sun y Abraham (2021) sobre cierres estrictos D2 (43.765 observaciones liceo-cohorte), usando **e** para el tiempo relativo al cierre (reservando g para el curso basal) y anclaje en **e = −2** porque la cohorte e = −1 cruza el año del cierre:

| Tiempo relativo al cierre (anclaje e = −2) | Coeficiente (pp) | Error estándar (pp) | Valor p |
|---|---:|---:|---:|
| e = −5 | +3,00 | 2,11 | 0,155 |
| e = −4 | −0,87 | 1,59 | 0,586 |
| e = −3 | +4,08 | 1,34 | 0,002 |
| e = −1 | −0,78 | 1,81 | 0,668 |
| e = 0 | −1,29 | 2,44 | 0,597 |
{: .table--compact .table--scroll}

El coeficiente en e = 0 es **−1,29 puntos porcentuales** (IC 95 % de −6,08 a +3,49; p = 0,60), indistinguible de cero. Más importante aún, la **pre-tendencia en e = −3 es estadísticamente significativa (+4,08 pp, p = 0,002)** y la **prueba conjunta de Wald sobre los pre-períodos e = −5 a e = −3 rechaza tendencias paralelas** ($\chi^2(3) = 22{,}61$, p = 0,000049). En el diagnóstico plug-in de magnitudes relativas inspirado en Rambachan y Roth (2023), el salto previo máximo alcanza 4,95 pp (plug-in) y 5,43 pp (+1 EE), con intervalo en Mbar = 0 ya cruzando cero (−6,08 a +3,49 pp). **Advertencia metodológica:** este diagnóstico plug-in no sustituye la inferencia completa ARP/FLCI de HonestDiD para Mbar > 0.

## Diagnóstico de soporte DML / IPW y retiro de estimadores por propensión

Evalué si el panel moderno 2016–2025 (27.766 observaciones liceo-cohorte, 35 liceo-cohortes D2 tratadas, 34 liceos únicos y 27.731 controles) satisface positividad y estabilidad de pesos para Double/Debiased Machine Learning (Chernozhukov et al. 2018) e IPW, usando validación cruzada en 5 pliegues agrupados por escuela y ponderados por matrícula con dos algoritmos de propensión: árboles potenciados por gradiente (HGB, profundidad máxima 3) y regresión logística con regularización L2 (C = 1,0).

La condición de positividad falla en **ambas colas** bajo ambos algoritmos:

1. **Cola inferior en tratados ($e(X) \to 0$, pesos ATE = $1/e(X)$):** tratados con propensión casi nula disparan los pesos inversos ATE hasta 8.239,26 en HGB y 39.363,28 en Logit L2, comprimiendo el tamaño muestral efectivo de Kish de los 35 tratados a 13,98 (HGB) y 1,74 (Logit).
2. **Cola superior en controles ($e(X) \to 1$, pesos ATT = $e(X)/(1 - e(X))$):** la cuasi-separación en celdas de control lleva la propensión máxima hasta 0,999946 en HGB (4 controles sobre 0,99 y 32 sobre 0,5) y 0,999893 en Logit L2 (2 controles sobre 0,99 y 17 sobre 0,5), disparando el peso ATT a 18.654,12 (HGB) y 9.320,62 (Logit). Como resultado, el tamaño muestral efectivo de Kish de los ~27.700 controles colapsa a **1,37** (HGB) y **1,34** (Logit) establecimientos.

| Métrica de soporte (2016–2025, 27.766 obs., prevalencia ponderada 0,0522 %) | HGB (profundidad 3) | Logit L2 (C = 1,0) |
|---|---:|---:|
| Propensión en tratados — mínimo | 0,000121 | 0,000025 |
| Propensión en tratados — mediana | 0,000510 | 0,002563 |
| Propensión en tratados — máximo | 0,243050 | 0,195314 |
| Peso crudo máximo tratados ATE ($1/e$) | 8.239,26 | 39.363,28 |
| Tamaño muestral efectivo de Kish — ATE tratados (escuelas) | 13,98 | 1,74 |
| Propensión en controles — mediana | 0,000291 | 0,000213 |
| Propensión en controles — máximo | 0,999946 | 0,999893 |
| Controles con propensión > 0,50 / > 0,99 | 32 / 4 | 17 / 2 |
| Peso crudo máximo controles ATT ($e/(1-e)$) | 18.654,12 | 9.320,62 |
| Tamaño muestral efectivo de Kish — ATT controles (escuelas) | 1,37 | 1,34 |
{: .table--compact .table--scroll}

**Conciliación de medianas de propensión.** La mediana tratada de HGB (0,000510) es cerca de cinco veces menor que la de Logit ponderado por estudiantes (0,002563) y la del Logit exploratorio no ponderado (0,00227) porque los árboles poco profundos de HGB (profundidad máxima 3) contraen las hojas de un evento tan raro hacia la tasa base ponderada por matrícula (0,000522).

**Alcance del retiro y diagnóstico PLR de Robinson.** Ante este colapso en ambas colas, quedan retirados los estimadores por ponderación de propensión (IPW/AIPW) y de heterogeneidad (CATE/BLP/GATE) con datos hasta SIES 2026; aquí no se aplicó recorte de soporte (Crump et al. 2009) ni pesos de solapamiento (Li, Morgan y Zaslavsky 2018), que alterarían la población objetivo en un panel con apenas 34 liceos únicos tratados. En paralelo, la **regresión lineal parcial ponderada (PLR de Robinson)** —un estimador DML cuyo estimando pondera por la varianza condicional del tratamiento $\mathrm{Var}(D \mid X)$ y no depende del tamaño efectivo de IPW— sí es computable como diagnóstico sobre la misma muestra y arroja **−1,557 pp** (EE = 1,614; p = 0,335), un recorte del 71 % frente al contraste lineal de 1 año (−5,452 pp) que confirma fuerte sensibilidad a la forma funcional.

## Reproducibilidad y privacidad combinada

El protocolo fija decisiones para una reconstrucción auditable de registros administrativos ya estudiados; no constituye un prerregistro independiente. Se conservan código, hashes de archivos, cobertura, recibos de ejecución y el expediente consolidado multi-motor. La convergencia entre Python, R y Julia verifica consistencia computacional, pero no valida supuestos causales ni cobertura perfecta de las fuentes.

La revisión de privacidad combinada descartó exportar agregados privados completos. La proyección pública conserva cuatro tasas y conteos exactos de estudiantes únicamente para el acceso primario agregado de dos años en ambas eras (más totales agregados de cobertura). En los demás resultados conserva contrastes, intervalos, estados y conteos de escuelas, omitiendo tasas por brazo, identificadores individuales, rutas privadas y desagregaciones con menos de diez observaciones o liceos tratados (motivo por el cual la cohorte G = 2025 de tercero medio, con seis liceo-cohortes D2, no se reporta de forma aislada). Las cifras de la edición original permanecen archivadas y no deben mezclarse con esta revisión.

## Referencias

- Carter, Andrew V., Kevin T. Schnepel y Douglas G. Steigerwald. 2017. ["Asymptotic Behavior of a t-Test Robust to Cluster Heterogeneity."](https://doi.org/10.1162/REST_a_00639) *The Review of Economics and Statistics* 99 (4): 698–709. [Scholar](https://scholar.google.com/scholar_lookup?title=Asymptotic+Behavior+of+a+t-Test+Robust+to+Cluster+Heterogeneity&doi=10.1162%2FREST_a_00639)
- Chernozhukov, Victor, Denis Chetverikov, Mert Demirer, Esther Duflo, Christian Hansen, Whitney Newey y James Robins. 2018. ["Double/Debiased Machine Learning for Treatment and Structural Parameters."](https://doi.org/10.1111/ectj.12097) *The Econometrics Journal* 21 (1): C1–C68. [Scholar](https://scholar.google.com/scholar_lookup?title=Double%2Fdebiased+machine+learning+for+treatment+and+structural+parameters&doi=10.1111%2Fectj.12097)
- Cinelli, Carlos y Chad Hazlett. 2020. ["Making Sense of Sensitivity: Extending Omitted Variable Bias."](https://doi.org/10.1111/rssb.12348) *Journal of the Royal Statistical Society: Series B (Statistical Methodology)* 82 (1): 39–67. [Scholar](https://scholar.google.com/scholar_lookup?title=Making+Sense+of+Sensitivity%3A+Extending+Omitted+Variable+Bias&doi=10.1111%2Frssb.12348)
- Crump, Richard K., V. Joseph Hotz, Guido W. Imbens y Oscar A. Mitnik. 2009. ["Dealing with Limited Overlap in Estimation of Average Treatment Effects."](https://doi.org/10.1093/biomet/asn055) *Biometrika* 96 (1): 187–199. [Scholar](https://scholar.google.com/scholar_lookup?title=Dealing+with+limited+overlap+in+estimation+of+average+treatment+effects&doi=10.1093%2Fbiomet%2Fasn055)
- Gelman, Andrew y Hal Stern. 2006. ["The Difference Between ‘Significant’ and ‘Not Significant’ is not Itself Statistically Significant."](https://doi.org/10.1198/000313006X152649) *The American Statistician* 60 (4): 328–331. [Scholar](https://scholar.google.com/scholar_lookup?title=The+Difference+Between+%E2%80%9CSignificant%E2%80%9D+and+%E2%80%9CNot+Significant%E2%80%9D+is+not+Itself+Statistically+Significant&doi=10.1198%2F000313006X152649)
- Holm, Sture. 1979. "A Simple Sequentially Rejective Multiple Test Procedure." *Scandinavian Journal of Statistics* 6 (2): 65–70. <https://www.jstor.org/stable/4615733>.
- Kish, Leslie. 1965. [*Survey Sampling*](https://www.wiley.com/en-us/Survey+Sampling-p-9780471109495). Nueva York: John Wiley & Sons.
- Li, Fan, Kari Lock Morgan y Alan M. Zaslavsky. 2018. ["Balancing Covariates via Propensity Score Weighting."](https://arxiv.org/pdf/1404.1785) *Journal of the American Statistical Association* 113 (521): 390–400. [DOI](https://doi.org/10.1080/01621459.2016.1260466) · [Scholar](https://scholar.google.com/scholar_lookup?title=Balancing+Covariates+via+Propensity+Score+Weighting&doi=10.1080%2F01621459.2016.1260466)
- MacKinnon, James G. y Matthew D. Webb. 2017. ["Wild Bootstrap Inference for Wildly Different Cluster Sizes."](https://doi.org/10.1002/jae.2508) *Journal of Applied Econometrics* 32 (2): 233–254. [Scholar](https://scholar.google.com/scholar_lookup?title=Wild+Bootstrap+Inference+for+Wildly+Different+Cluster+Sizes&doi=10.1002%2Fjae.2508)
- MacKinnon, James G. y Matthew D. Webb. 2018. ["The Wild Bootstrap for Few (Treated) Clusters."](https://doi.org/10.1111/ectj.12107) *The Econometrics Journal* 21 (2): 114–135. [Scholar](https://scholar.google.com/scholar_lookup?title=The+wild+bootstrap+for+few+%28treated%29+clusters&doi=10.1111%2Fectj.12107)
- Ministerio de Educación de Chile. s. f. "Matrícula por estudiante." Portal de Datos Abiertos. <https://datosabiertos.mineduc.cl/matricula-por-estudiante-2/>. Los cortes y transformaciones locales de esta revisión constan en su protocolo; el portal no certifica por sí solo esos archivos.
- Rambachan, Ashesh y Jonathan Roth. 2023. ["A More Credible Approach to Parallel Trends."](https://doi.org/10.1093/restud/rdad018) *The Review of Economic Studies* 90 (5): 2555–2591. [Scholar](https://scholar.google.com/scholar_lookup?title=A+More+Credible+Approach+to+Parallel+Trends&doi=10.1093%2Frestud%2Frdad018)
- Roth, Jonathan, Pedro H. C. Sant’Anna, Alyssa Bilinski y John Poe. 2023. ["What’s Trending in Difference-in-Differences? A Synthesis of the Recent Econometrics Literature."](https://arxiv.org/pdf/2201.01194) *Journal of Econometrics* 235 (2): 2218–2244. [DOI](https://doi.org/10.1016/j.jeconom.2023.03.008) · [Scholar](https://scholar.google.com/scholar_lookup?title=What%E2%80%99s+trending+in+difference-in-differences%3F+A+synthesis+of+the+recent+econometrics+literature&doi=10.1016%2Fj.jeconom.2023.03.008)
- Sant’Anna, Pedro H. C. y Jun Zhao. 2020. ["Doubly Robust Difference-in-Differences Estimators."](https://doi.org/10.1016/j.jeconom.2020.06.003) *Journal of Econometrics* 219 (1): 101–122. Referencia del método evaluado por factibilidad; no se estimó aquí su efecto. [Scholar](https://scholar.google.com/scholar_lookup?title=Doubly+robust+difference-in-differences+estimators&doi=10.1016%2Fj.jeconom.2020.06.003)
- Servicio de Información de Educación Superior (SIES). s. f. "Bases de datos de estudiantes matriculadas y matriculados en Educación Superior en Chile" y "Base de datos de estudiantes tituladas y titulados en Educación Superior en Chile". Mi Futuro, Ministerio de Educación de Chile. <https://www.mifuturo.cl/bases-de-datos-de-matriculados/>; <https://www.mifuturo.cl/bases-de-datos-titulados/>. Los cortes locales de matrícula y titulación usados aquí están documentados por separado.
- Sun, Liyang y Sarah Abraham. 2021. ["Estimating Dynamic Treatment Effects in Event Studies with Heterogeneous Treatment Effects."](https://doi.org/10.1016/j.jeconom.2020.09.006) *Journal of Econometrics* 225 (2): 175–199. [Scholar](https://scholar.google.com/scholar_lookup?title=Estimating+dynamic+treatment+effects+in+event+studies+with+heterogeneous+treatment+effects&doi=10.1016%2Fj.jeconom.2020.09.006)
