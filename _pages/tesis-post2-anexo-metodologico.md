---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Anexo de la parte II: EDA 2015–2026, verificación computacional y notas econométricas"
description: "Anexo metodológico de la parte II: homologación de las 21 comunas de Ñuble (346 comunas balanceadas 2015–2026), verificación computacional cruzada Python/R/Julia, estudio de eventos escalonado con referencia t−2 y t−1, Bayes empírico, logit condicional de destinos, Fisher/WCB y Synthetic DiD."
permalink: /datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/anexo-metodologico/
ref: tesis-post2-anexo-metodologico
lang: es
author: clabra
author_profile: true
math: true
toc: true
toc_sticky: true
table_contract: explicit-v1
last_modified_at: 2026-12-13 20:15:00 -0300
published: true
scientific_status: DESCRIPTIVE_ONLY
readiness: READY_FOR_PUBLICATION
---

{% include thesis-series-nav.html current=2 %}

El [artículo principal]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/' | relative_url }}) sintetiza la evidencia sobre recambio escolar y sus límites territoriales en tres cucharadas. Este anexo documenta la auditoría exploratoria de datos (EDA 2015–2026), la verificación computacional cruzada en Python, R y Julia, la tabla completa de horizontes del estudio de eventos comunal bajo referencias en *t*−2 y *t*−1, el diagnóstico plug-in de magnitudes relativas, la regla de cierres inferidos RCID v1, la contracción de Bayes empírico, el logit condicional de destinos y los diagnósticos sobre SLEP y SAE. Ninguna estimación aquí identifica efectos causales del recambio escolar.

## 1. Auditoría de estructura de datos, ventanas temporales y EDA (2015–2026)

Al extender los directorios oficiales y la matrícula estudiantil hasta **2026** (panel de 12 años, 2015–2026), la auditoría exploratoria previa a cualquier estimación estableció cinco bases de control:

- **Integridad de llaves:** cero llaves escuela-año duplicadas tras consolidar los directorios 2015–2026 y la matrícula oficial por estudiante.
- **Homologación determinista de la Región de Ñuble (21 comunas):** al crearse la Región de Ñuble, las 21 comunas registradas con códigos 8401–8421 entre 2015 y 2018 migraron a 16101–16305 desde 2019, fragmentando el panel comunal en 367 códigos (325 balanceados y 42 medios paneles). Mediante enlace 1-a-1 por Rol Base de Datos (RBD) entre 2018 y 2019 se homologaron las 21 comunas, logrando un **panel 100 % balanceado de 346 comunas durante los 12 años** (4.152 comuna-años).
- **Desglose 2025–2026 sin confusión de denominadores:** entre 2025 y 2026, la matrícula nacional completa cae en **74.816 estudiantes** (de 3.541.840 a 3.467.024; **74.762** en el panel con directorio activo). De forma independiente, la cohorte **2025→2026** confirma **29 cierres** que cumplen simultáneamente D1 y D2 (cero absorciones en bloque filtradas), mientras que en el corte preliminar de directorio 2026 figuran **63 salidas provisionales** de escuelas activas en 2025 (46 con código 3 de cierre, 12 en código 2 de receso y 5 en otros estados no activos o ausentes; **58** al exigir simultáneamente matrícula estudiantil activa en 2025 y presencia en directorio 2026), conjunto separado que solo podrá clasificarse bajo D1/D2 en 2027. En 2016–2025, **122 de las 346 comunas** registran al menos un cierre inferido D2.
- **Vaciamiento pre-cierre en unidades consistentes:** en el año previo al cierre (*G*−1), las escuelas que cierran bajo D2 presentan una diferencia media estandarizada (SMD) de **−0,9763** en logaritmo de matrícula respecto de escuelas activas nunca cerradas. En el estudio intraescuela con efectos fijos de establecimiento y año respecto de *t* = −4, la matrícula en *t* = −1 cae **−0,4695 en escala logarítmica** acumulado en tres años (exacto: $$\exp(-0{,}4695) - 1 = -37{,}5\ \%$$, EE = 0,0465), de los cuales **−0,3284 log** (exacto: $$\exp(-0{,}3284) - 1 = -28{,}0\ \%$$, EE = 0,0484) ocurren solo en el último año activo (*t* = −2 a *t* = −1). En los gráficos de la serie se expresa en escala log × 100 (−47,0 acumulado y −32,8 en el último año).
- **Mapa de ventanas temporales:** (a) cierres base D1/D2 en 2016–2025 (y extensión confirmada 2025→2026 + preliminar 2026); (b) panel comunal balanceado en 2015–2026; (c) aperturas operativas en 2013–2025 (dejando censurados por la derecha a los cierres 2024–2025 en la ventana *t* a *t*+2); (d) traslados individuales para el logit condicional en 2016–2024; (e) caso documentado de El Salvador en 2004–2014 (previo a la ventana principal 2016–2025).

### Regla RCID v1 y límite de sensibilidad de umbrales

La regla RCID v1 nivel D2 descarta absorciones en bloque exigiendo al menos 10 estudiantes en la cohorte basal y 10 asignados al año siguiente, ≥ 70 % de los traslados concentrados en un único receptor estable en *t* y *t*+1, e IHH de destinos ≥ 0,50 (5.000 en escala 0–10.000). Como documenta la Tabla A5 del [anexo metodológico I]({{ '/datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/anexo-metodologico/' | relative_url }}), cuando el 70 % converge en un único receptor, el IHH ya alcanza al menos 0,49 ($$0{,}7^2$$), por lo que el requisito IHH ≥ 0,50 opera como filtro de confirmación en casos de borde. En esta entrega no se ha ejecutado todavía una grilla completa de sensibilidad sobre dichos umbrales (por ejemplo, 60/70/80 % × 0,40/0,50/0,60), lo que se declara como límite abierto para todos los conteos D2 (296, 266, 122 comunas y 101 cierres en el logit).

## 2. Verificación computacional cruzada y estudio de eventos comunal (2015–2026)

Sobre el panel balanceado de **346 comunas (2015–2026)** se contrastó la evolución de la matrícula comunal (logaritmo de matrícula) y de las escuelas activas tras el primer cierre D2 comunal. La **verificación computacional cruzada** en `Python 3.12` (`pyfixest 0.70.1`), `R 4.6.2` (`fixest 0.14.2` y `didimputation 0.5.1`) y `Julia 1.10.12` (`FixedEffectModels.jl`) compara exclusivamente las regresiones TWFE de referencia y converge con diferencia máxima **< 0,00005** en puntos y errores estándar agrupados. Los valores *p* de *wild cluster bootstrap* (WCB) restringido de Webb de seis puntos se calcularon con semilla 20261212 y *B* = 1.999 réplicas en Python y R, y *B* = 4.999 réplicas en Julia.

Los estimadores modernos de adopción escalonada en R —Sun y Abraham (2021), imputación de Borusyak, Jaravel y Spiess (2024) y DiD descriptivo grupo-tiempo con controles nunca tratados y bootstrap comunal de 500 réplicas— se comparan en la Tabla A1. Por construcción algebraica, Sun–Abraham con controles nunca tratados y el DiD descriptivo grupo-tiempo arrojan **exactamente el mismo estimador puntual (−0,0184)** en todos los horizontes y en el agregado bajo referencia en *t*−1, difiriendo solo en sus errores estándar (analíticos agrupados vs. bootstrap comunal).

{: .table-caption}
**Tabla A1.** Verificación computacional cruzada y estimadores escalonados en el panel comunal (346 comunas, 2015–2026)

| Estimador | Variable | Python | R | Julia | Incertidumbre y diagnóstico |
|---|---|---:|---:|---:|---|
| TWFE diagnóstico (referencia base) | log(matrícula) | −0,0201 | −0,0201 | −0,0201 | EE = 0,0105; WCB Webb (semilla 20261212): *p* = 0,046 (Py, *B*=1.999) / 0,054 (R, *B*=1.999) / 0,0524 (Jl, *B*=4.999). |
| TWFE diagnóstico (referencia base) | Escuelas activas | −2,581 | −2,581 | −2,581 | EE = 0,3124; WCB Webb *p* ≤ 0,0005 en los tres motores (reflejo mecánico de salida de oferta). |
| Sun y Abraham (2021, ref. *t*−1; cohortes 2016–2025, 122 tratadas) | log(matrícula) | — | −0,0184 | — | ATT agregado: EE = 0,0102 (*p* = 0,072); promedio *e* = 0..4 = −0,0103 (*p* = 0,120). Wald pre *e* = −4..−2: *p* = 0,041. |
| DiD descriptivo grupo-tiempo (ref. *t*−1, nunca tratados) | log(matrícula) | — | −0,0184 | — | Idéntico por construcción en punto a Sun–Abraham ref. *t*−1; EE bootstrap comunal (*B*=500) = 0,0101; *e* = −2 de +0,0059. |
| Imputación DiD (Borusyak, Jaravel y Spiess 2024) | log(matrícula) | — | −0,0200 | — | EE = 0,0108; IC 95 % [−0,0411; +0,0012] (cruza cero). |
| Sun y Abraham (2021, ref. *t*−2; cohortes 2017–2025, 83 tratadas) | log(matrícula) | — | −0,0313 | — | ATT agregado: EE = 0,0114 (*p* = 0,0064); promedio *e* = 0..4 = −0,0221 (*p* = 0,0165). Wald pre *e* = −4, −3: *p* = 0,744 (todos ≤ −3: *p* = 0,647). |
{: .table--compact .table--scroll}

### Horizontes completos del estudio de eventos comunal (*e* = −4..+8)

Porque el panel A documenta tres años de vaciamiento previo al cierre, la especificación principal con referencia en *t*−2 excluye la cohorte 2016 (39 comunas cuyo *e* = −2 en 2014 no se observa en el panel 2015–2026) y alinea el anclaje con el adoptado en la parte III. La Tabla A2 publica todos los horizontes de *e* = −4 a *e* = +8 con su número de cohortes identificadoras.

{: .table-caption}
**Tabla A2.** Horizontes del estudio de eventos comunal Sun–Abraham (escala log × 100; 2015–2026)

| Horizonte (*e*) | Ref. *t*−2: est. | Ref. *t*−2: EE | Ref. *t*−2: IC 95 % | Cohortes (ref. *t*−2) | Ref. *t*−1: est. | Ref. *t*−1: EE | Ref. *t*−1: IC 95 % | Cohortes (ref. *t*−1) |
|---:|---:|---:|---|---:|---:|---:|---|---:|
| −4 | +0,34 | 0,67 | [−0,97; +1,64] | 7 | +0,43 | 0,94 | [−1,42; +2,27] | 7 |
| −3 | −0,04 | 0,36 | [−0,74; +0,67] | 8 | +0,43 | 0,58 | [−0,71; +1,57] | 8 |
| −2 | 0,00 | 0,00 | Referencia | 9 | +0,59 | 0,29 | [+0,02; +1,15] | 9 |
| −1 | −0,59 | 0,29 | [−1,15; −0,02] | 9 | 0,00 | 0,00 | Referencia | 10 |
| 0 | −1,79 | 0,52 | [−2,81; −0,76] | 9 | −0,97 | 0,28 | [−1,53; −0,42] | 10 |
| +1 | −1,64 | 0,73 | [−3,07; −0,21] | 9 | −0,81 | 0,45 | [−1,69; +0,07] | 10 |
| +2 | −1,90 | 0,98 | [−3,83; +0,03] | 8 | −1,08 | 0,68 | [−2,41; +0,26] | 9 |
| +3 | −2,48 | 1,19 | [−4,81; −0,15] | 7 | −0,88 | 0,94 | [−2,73; +0,97] | 8 |
| +4 | −3,26 | 1,44 | [−6,07; −0,44] | 6 | −1,40 | 1,14 | [−3,64; +0,84] | 7 |
| +5 | −4,36 | 1,57 | [−7,45; −1,28] | 5 | −2,56 | 1,27 | [−5,05; −0,08] | 6 |
| +6 | −3,83 | 1,79 | [−7,35; −0,31] | 4 | −2,63 | 1,46 | [−5,50; +0,23] | 5 |
| +7 | −5,62 | 1,86 | [−9,26; −1,97] | 3 | −3,27 | 1,62 | [−6,44; −0,10] | 4 |
| +8 | −6,40 | 2,07 | [−10,45; −2,35] | 2 | −3,75 | 1,77 | [−7,22; −0,29] | 3 |
{: .table--compact .table--scroll}

### Diagnóstico plug-in de magnitudes relativas y orden de magnitud mecánico condicional

Para evaluar la sensibilidad frente a desviaciones de tendencias paralelas, se aplicó un **diagnóstico plug-in de magnitudes relativas (inspirado en Rambachan y Roth 2023)**, aclarando explícitamente que **no sustituye la inferencia ARP/FLCI completa de HonestDiD** para $$\bar{M} > 0$$. El estimando evaluado es el **promedio equiponderado de los horizontes *e* = 0..3** (distinto del ATT global que incorpora horizontes largos con pocas cohortes):

- **Bajo referencia *t*−1** (estimando *e* = 0..3 = −0,0093 log, EE = 0,0055): incluso en $$\bar{M} = 0$$ (tendencias paralelas exactas, el caso menos exigente), el intervalo es **[−0,0202; +0,0015]** y ya cruza cero; en $$\bar{M} = 1$$ el intervalo plug-in se amplía a **[−0,0348; +0,0161]** (y [−0,0543; +0,0356] con cota de +1 EE).
- **Bajo referencia *t*−2** (estimando *e* = 0..3 = −0,0195 log, EE = 0,0081): el intervalo excluye cero en $$\bar{M} = 0$$ ([−0,0355; −0,0036]), pero cruza cero en $$\bar{M} = 0{,}5$$ (plug-in [−0,0420; +0,0030]) y en $$\bar{M} = 1$$ (plug-in [−0,0485; +0,0095]; +1 EE [−0,0706; +0,0316]).

**Orden de magnitud mecánico condicional del cierre:** combinando una mediana de 23 alumnos en *t*−2 (y 1 en *t*−1), 26,6 % de traslados fuera de comuna y ~2,4 cierres D2 por comuna tratada (296/122), la pérdida mecánica esperada ronda ~15 alumnos por comuna (~0,15 % en una comuna de 10.000 alumnos o ~0,75 % en una de 2.000). No constituye una cota superior estricta, pero ilustra por qué caídas comunales de −1,79 % a −6,40 % en el estudio de eventos con referencia *t*−2 (cuando solo quedan 2 a 4 cohortes tempranas) son difíciles de conciliar con el efecto aislado del primer cierre y apuntan a declive demográfico diferencial y dosis acumulada de cierres sucesivos.

## 3. Contracción de Bayes empírico para recuperar soporte (Morris 1983)

Exigir coincidencia exacta simultánea en seis variables (año, comuna, segmento, dependencia, ruralidad y tramo de tamaño) descarta **76 de 97 cierres con SIMCE** y **38 de 46 con admisión** cuando no existe un colegio idéntico en la misma comuna. Nótese que esos 76 cierres descartados del pareo son distintos de los 76 cierres con trayectoria SIMCE de tres años completos (11,1 % de los 684 cierres desde actividad).

Para evitar esa pérdida muestral se relajó el bloqueo exacto al nivel de **región, año, segmento, dependencia y ruralidad** (retirando el tramo de tamaño —justamente la variable con SMD = −0,9763— y usando respaldo nacional por segmento y dependencia cuando la celda regional carece de controles) y se aplicó contracción de Bayes empírico (Morris 1983, heredero del estimador de James y Stein 1961): cada escuela cerrada y cada control se contraen hacia la media ponderada por precisión del grupo de comparación usando la precisión mediana de los controles como hiperparámetro de contracción, y los intervalos al 95 % se obtienen por bootstrap percentil sobre los cierres recuperados (4.999 réplicas, semilla 20261106).

- **SIMCE (95 de 97 cierres):** brecha cruda ponderada **−0,0751 DE** frente a brecha contraída **+0,0061 DE** (IC 95 % [−0,1467; +0,1715]; MDE aproximado ~0,23 DE).
- **Admisión (44 de 46 cierres):** brecha cruda ponderada **−0,0987 DE** frente a brecha contraída **−0,0420 DE** (IC 95 % [−0,1352; +0,0616]).

Dos cautelas son esenciales. Primero, **el soporte se recupera al relajar el pareo a nivel regional (sin tramo de tamaño); la contracción solo pondera por precisión**, dando más peso a escuelas grandes y explicando el cambio de signo en SIMCE. Segundo, los intervalos bootstrap percentiles estándar sobre estimadores contraídos pueden subestimar el sesgo de contracción; una extensión metodológica futura debiera emplear intervalos de confianza de Bayes empírico robustos (EBCI, Armstrong, Kolesár y Plagborg-Møller 2022) y controlar explícitamente por tamaño escolar.

## 4. Logit condicional de destinos de reubicación escolar (McFadden 1974)

Observar que se abre un colegio a menos de 10 km no demuestra adónde se trasladan los alumnos desplazados. En el modelo de elección discreta condicional de McFadden (1974), cada estudiante desplazado $$i$$ enfrenta el conjunto $$C_i$$ de escuelas activas dentro de 15 km y se reubica en una alternativa $$j \in C_i$$ según distancia geodésica, borde comunal, dependencia, puntaje SIMCE y tamaño.

**Selección de la muestra (266 → 101 cierres):** de los 266 cierres limpios D2 con *t*+1 observado, la muestra analítica exige simultáneamente pertenecer a cohortes 2016–2024 con traslados individuales observados en *t* = 0, contar con coordenadas geográficas válidas y puntaje SIMCE observado tanto en la escuela cerrada como en las alternativas, y disponer de al menos dos escuelas candidatas dentro de 15 km con al menos un traslado efectivo dentro de ese radio. Cumplen estas condiciones **101 cierres** y **9.093 traslados individuales**.

Al estimar por máxima verosimilitud condicional con errores estándar agrupados por evento de cierre (101 conglomerados):
- Cada kilómetro adicional reduce en un tercio la razón de probabilidades relativa de destino ($$\hat{\beta}_{\text{dist}} = -0{,}4029$$ por km, EE = 0,0754, OR = 0,668, *z* = −5,34).
- Permanecer en la misma comuna más que la triplica ($$\hat{\beta} = +1{,}2229$$, EE = 0,2333, OR = 3,397, *z* = +5,24), y el **73,4 %** se mantiene dentro de su comuna (distancia mediana **1,83 km**; media 2,89 km).
- Conservar la misma dependencia administrativa más que la duplica ($$\hat{\beta} = +0{,}7715$$, EE = 0,1618, OR = 2,163, *z* = +4,77), y las escuelas más grandes concentran más traslados ($$\hat{\beta} = +0{,}6751$$ por unidad de logaritmo de matrícula, EE = 0,0835, OR = 1,964, *z* = +8,08).
- El puntaje SIMCE del establecimiento receptor no muestra atracción positiva ($$\hat{\beta}_{\text{SIMCE}} = -0{,}2311$$, EE = 0,1355, OR = 0,794, *z* = −1,71, apuntando levemente a menor puntaje sin significancia al 5 %); el cambio medio descriptivo realizado es **−0,035 DE** (media muestral de traslados, sin intervalo formal reportado en esta nota).

El logit condicional supone independencia de alternativas irrelevantes (IIA), un supuesto discutible entre receptoras cercanas. Además, tras la entrada del SAE los destinos mezclan preferencias familiares, vacantes y algoritmo de asignación, y la muestra D2 excluye por construcción las absorciones en bloque: describe patrones observados de reubicación, no preferencias puras.

## 5. Diagnósticos SLEP y SAE: permutación de Fisher, *wild bootstrap* y *Synthetic DiD*

Cuando una política se despliega en muy pocos conglomerados tratados —cuatro regiones tratadas de catorce en la entrada temprana del SAE en 2018—, tanto las aproximaciones asintóticas como el *wild cluster bootstrap* pierden fiabilidad (MacKinnon y Webb 2017). Por eso la prueba principal de inferencia es la **permutación exacta de Fisher** sobre las $$\binom{14}{4} = 1{.}001$$ asignaciones posibles (*p* = 0,7133 en IHH; *p* = 0,6703 en logaritmo del número efectivo de escuelas), mientras que el *wild cluster bootstrap* de seis puntos de Webb (2023) queda como diagnóstico secundario (IC WCB [−0,0160; +0,0267] en IHH y [−0,0580; +0,0292] en escuelas efectivas). Bajo ambos enfoques, la incertidumbre es amplia y los placebos pretratamiento fallan en la ponderación regional alternativa.

En los Servicios Locales de Educación Pública (SLEP), ninguna de las 25 combinaciones territorio-horizonte alcanzó soporte sintético convexo puro. Al aplicar diferencias en diferencias sintéticas (*Synthetic DiD*, Arkhangelsky et al. 2021) sobre esas 25 combinaciones, el cambio medio fue **−0,0004** en logaritmo de matrícula pública (con percentiles 2,5 y 97,5 de la distribución empírica entre las 25 combinaciones en **[−0,0526; +0,0966]**, no un intervalo de confianza formal) y **+0,0041** en logaritmo de escuelas activas (percentiles 2,5–97,5 **[−0,0289; +0,0431]**), con un error previo de ajuste centrado (RMSPE = 0,0140) que no mejora el del control sintético (0,0134). La [auditoría de coordenadas RBD]({{ '/datos/educacion/auditoria-coordenadas-rbd/' | relative_url }}) conserva el GeoJSON y el manifiesto del contraste territorial de El Salvador.

---

## Referencias

- Arkhangelsky, Dmitry, Susan Athey, David A. Hirshberg, Guido W. Imbens y Stefan Wager. 2021. "[Synthetic Difference-in-Differences](https://doi.org/10.1257/aer.20190159)". *American Economic Review* 111 (12): 4088–4118.
- Armstrong, Timothy B., Michal Kolesár y Mikkel Plagborg-Møller. 2022. "[Robust Empirical Bayes Confidence Intervals](https://doi.org/10.3982/ECTA18597)". *Econometrica* 90 (6): 2567–2602.
- Borusyak, Kirill, Xavier Jaravel y Jann Spiess. 2024. "[Revisiting Event-Study Designs: Robust and Efficient Estimation](https://doi.org/10.1093/restud/rdae007)". *Review of Economic Studies* 91 (6): 3253–3285.
- James, William, y Charles Stein. 1961. "[Estimation with Quadratic Loss](https://projecteuclid.org/ebooks/berkeley-symposium-on-mathematical-statistics-and-probability/Proceedings-of-the-Fourth-Berkeley-Symposium-on-Mathematical-Statistics-and/chapter/Estimation-with-Quadratic-Loss/bsmsp/1200512173)". En *Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability*, vol. 1, 361–379. Berkeley: University of California Press.
- MacKinnon, James G., y Matthew D. Webb. 2017. "[Wild bootstrap inference for wildly different cluster sizes](https://doi.org/10.1002/jae.2508)". *Journal of Applied Econometrics* 32 (2): 233–254.
- McFadden, Daniel. 1974. "[Conditional logit analysis of qualitative choice behavior](https://eml.berkeley.edu/reprints/mcfadden/zarembka.pdf)". En *Frontiers in Econometrics*, editado por Paul Zarembka, 105–142. Nueva York: Academic Press.
- Morris, Carl N. 1983. "[Parametric empirical Bayes inference: Theory and applications](https://doi.org/10.1080/01621459.1983.10477920)". *Journal of the American Statistical Association* 78 (381): 47–55.
- Rambachan, Ashesh, y Jonathan Roth. 2023. "[A More Credible Approach to Parallel Trends](https://doi.org/10.1093/restud/rdad018)". *Review of Economic Studies* 90 (5): 2555–2591.
- Sun, Liyang, y Sarah Abraham. 2021. "[Estimating dynamic treatment effects in event studies with heterogeneous treatment effects](https://doi.org/10.1016/j.jeconom.2020.09.006)". *Journal of Econometrics* 225 (2): 175–199.
- Webb, Matthew D. 2023. "[Reworking wild bootstrap-based inference for clustered errors](https://doi.org/10.1111/caje.12661)". *Canadian Journal of Economics* 56 (3): 839–858.
