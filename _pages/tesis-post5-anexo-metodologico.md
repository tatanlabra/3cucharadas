---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Anexo de la parte V: protocolo IVCO, sensibilidades y trazabilidad territorial"
description: "Definición formal del índice IVCO, guarda anti-PIE/SEP, pruebas de sensibilidad Jaccard, cruce con Mapa de Cuidados (corte 2023–2024), fuentes 2015–2026 y resumen por las 16 regiones de Chile."
permalink: /datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/anexo-metodologico/
ref: tesis-post5-anexo-metodologico
lang: es
author: clabra
author_profile: true
math: true
toc: true
toc_sticky: true
table_contract: explicit-v1
last_modified_at: 2026-12-18 19:00:00 -0300
published: true
scientific_status: DESCRIPTIVE_ONLY
readiness: READY_FOR_PUBLICATION
---

<!-- SCIENTIFIC_STATUS: DESCRIPTIVE_ONLY; READINESS: READY_FOR_PUBLICATION. -->

{% include thesis-series-nav.html current=5 %}

El [artículo principal]({{ '/datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/' | relative_url }}) presenta el diagnóstico de caída sostenida de matrícula escolar, el listado corto regional, las rutas indicativas de co-uso o reconversión hacia infraestructura de cuidados y su anclaje en la Ley SNAC (N.º 21.805). Este anexo documenta el universo, la fórmula del Índice de Vaciamiento y Capacidad Ociosa (IVCO —cuya sigla técnica conserva "Vaciamiento" por consistencia con el protocolo del estudio—), las reglas anti-falsos positivos, las cinco pruebas de sensibilidad (S1–S5), la bandera de resguardo comunitario, la auditoría de distancias y los límites de medición.

## 1. Fuentes oficiales integradas y alcance epistémico

El diagnóstico integra fuentes administrativas públicas fechadas a diciembre de 2026 sin utilizar microdatos personales ni identificadores de personas en ningún artefacto público:

| Fuente | Cobertura | Uso específico en el diagnóstico |
|---|---|---|
| MINEDUC Matrícula, Directorio, Cursos y Docentes | 2015–2026 (incluye corte oficial 2026) | Trayectoria de matrícula regular, cursos activos, horas de aula (`HH_A`), dotación docente (`DC_TOT`), dependencia y coordenadas |
| MINEDUC Sistema de Admisión Escolar (SAE 2025) | Proceso 2025 / admisión 2026 | Vacantes ofertadas, postulaciones en primera preferencia y vacantes sin llenar en escuelas receptoras gratuitas |
| MINEDUC Educación Parvularia | 2025 | Matrícula comunal en Sala Cuna y Nivel Medio (0–3 años) para contrastar cobertura territorial |
| INE Censo de Población y Vivienda | 2024 (18.480.432 personas) | Población comunal por área urbana/rural en tramos 0–3, 6–17, 65+ y 80+, discapacidad y dificultad de cuidado |
| MDSF Encuesta CASEN | 2024 (218.367 personas) | Prevalencia de dependencia funcional en 65+ y brecha sin apoyo externo por región y área urbana/rural |
| IDE Chile / Bienes Nacionales — Mapa de Cuidados (WFS) | Corte 2023–2024 (11 capas georreferenciadas) | Oferta existente de cuidados (ELEAM, CEDIAM, Referenciales, CCCP, PRLAC 90, Chile Cuida 140, SENADIS, Programa 4 a 7, HEPI) para priorizar brechas operativas |
{: .table--compact .table--scroll}

**Límites declarados.** Primero, este ejercicio es un tamizaje descriptivo de prioridad para evaluación técnica en terreno; no recomienda el cierre de ningún establecimiento ni estima efectos causales. Las rutas 1 y 3 describen escenarios que, de adoptarse, implicarían cerrar el establecimiento; aquí solo señalan dónde existe una receptora gratuita con holgura verificada en registros, siempre sujeta a inspección en terreno y decisión comunitaria. Segundo, MINEDUC no publica superficie construida, estado estructural ni planos de los establecimientos: los "cupos proxy" son la diferencia entre la media Top-3 histórica de matrícula y la matrícula de 2026, un indicador indirecto no validado contra planta física que cuenta estudiantes que ya no están, no espacio disponible. Tercero, la regla de reporte exclusivamente agregado (nacional y regional) para establecimientos particulares subvencionados rige para las **escuelas en situación crítica** (el Estado no es propietario de esos inmuebles), pero no excluye nombrar recintos particulares subvencionados gratuitos verificados como posibles escuelas receptoras del entorno en el listado corto; la sensibilidad `S5` (§4) cuantifica el efecto de exigir receptoras estrictamente públicas. Cuarto, la encuesta CASEN 2024 disponible localmente entrega factores de expansión a escala región por área urbana/rural, por lo que la demanda comunal fina se apoya en el universo censal 2024 (sin error muestral). Quinto, las capas WFS del Mapa de Cuidados reflejan el corte 2023–2024 (anterior a la expansión 2025 anunciada a 215 comunas PRLAC) y los 729 ELEAM combinan recintos privados autorizados, subsidiados y públicos de SENAMA sin informar cupos libres ni aranceles.

## 2. Universo elegible, picos robustos y fórmula del IVCO

El universo elegible abarca establecimientos activos en 2026 (`ESTADO_ESTAB = 1`) con matrícula regular positiva (enseñanza básica y/o media diurna, excluyendo recintos exclusivamente de adultos o exclusivamente de educación especial), al menos cinco años de historial observado entre 2015 y 2025, y una referencia histórica de matrícula de al menos 40 estudiantes. Para evitar distorsiones por un año atípico aislado, la referencia histórica de matrícula, cursos y horas de aula se calcula como la **media de los tres años más altos** del período 2015–2025 (*pico Top-3*), y la relación estudiantes por docente de referencia se evalúa en el año del pico de matrícula.

**Fronteras del universo frente a la Parte II.** Sobre las **4.512 escuelas públicas regulares activas** en 2026, el filtro de elegibilidad excluye **1.170 establecimientos (25,9 %)**: **1.169** registran una media Top-3 inferior a 40 estudiantes (**1.160 rurales** y **9 urbanas**, cinco de ellas también con menos de cinco años de historial) y **1** supera los 40 estudiantes pero suma menos de cinco años observados. Por diseño, el IVCO deja fuera microescuelas rurales históricamente pequeñas —que se acercan al perfil de baja matrícula observado antes del cierre en la Parte II— porque en recintos de pocos estudiantes variaciones pequeñas producen saltos porcentuales extremos. Asimismo, el filtro `ESTADO_ESTAB = 1` excluye los **29 cierres de 2025** y las **63 salidas provisionales de 2026** (46 cerradas, 12 en receso y 5 por otros cambios de estado o ausencias) documentadas en la Parte II: esos 92 registros de salida merecen una auditoría paralela de titularidad, ocupación efectiva y correspondencia RBD–inmueble antes de intervenir establecimientos con estudiantes activos.

Sobre las **3.342 escuelas públicas elegibles** (Corporación Municipal, Municipal DAEM y SLEP) y las **2.917 particulares subvencionadas elegibles**, el IVCO combina cuatro componentes en una escala de 0 a 100:

$$\text{IVCO} = 100 \times \left(0{,}35\,C_1 + 0{,}25\,C_2 + 0{,}25\,C_3 + 0{,}15\,C_4\right)$$

- **$$C_1$$ (peso 35 %):** contracción relativa de matrícula regular 2026 frente a la media Top-3, truncada en $$[0, 1]$$: $$C_1 = \text{clip}\!\left((P_{\text{mat}} - M_{2026}) / P_{\text{mat}},\ 0,\ 1\right)$$.
- **$$C_2$$ (peso 25 %):** contracción relativa de cursos regulares activos 2026 frente a la media Top-3, truncada en $$[0, 1]$$: $$C_2 = \text{clip}\!\left((P_{\text{cursos}} - K_{2026}) / P_{\text{cursos}},\ 0,\ 1\right)$$.
- **$$C_3$$ (peso 25 %):** señal docente dual con guarda anti-PIE/SEP (`AFP-01`): $$C_3 = 0{,}60\,C_{3,\text{hh}} + 0{,}40\,\mathbb{I}_{\text{AFP-01}}\,C_{3,\text{md}}$$, donde $$C_{3,\text{hh}} = \text{clip}\!\left((P_{\text{hh}} - HH_{2026}) / P_{\text{hh}},\ 0,\ 1\right)$$, $$C_{3,\text{md}} = \text{clip}\!\left((R_{\text{pico}} - R_{2026}) / R_{\text{pico}},\ 0,\ 1\right)$$, y $$\mathbb{I}_{\text{AFP-01}} = 1$$ **solo cuando simultáneamente $$\Delta M \le -15\text{ \%}$$ y $$\Delta DC_{\text{tot}} \le 0\text{ \%}$$**. Si la dotación aumentó —por PIE, SEP, Ley 20.903 u otra razón no observada—, $$\mathbb{I}_{\text{AFP-01}} = 0$$ y sigue operando $$C_{3,\text{hh}}$$. Valores faltantes o denominadores nulos se fijan en 0.
- **$$C_4$$ (peso 15 %):** persistencia de caída reciente ($$C_{4,\text{pend}} = \text{clip}(-\beta_{2021\text{–}2026} / 0{,}15,\ 0,\ 1)$$, con $$\beta$$ la pendiente lineal relativa anualizada) combinada con baja demanda SAE 2025 ($$C_{4,\text{sae}} = \text{clip}(1 - \min(\text{post}_{p1}/\text{vacantes},\ 1),\ 0,\ 1)$$): $$C_4 = 0{,}50\,C_{4,\text{pend}} + 0{,}50\,C_{4,\text{sae}}$$; si `vacantes` es nulo o 0 (`sae_missing_flag`), $$C_4 = C_{4,\text{pend}}$$.

Para la sensibilidad `S4`, el puntaje se pondera por escala mediante:

$$\text{IVCO}_{S4} = \text{IVCO}\times\left(0{,}70 + 0{,}30\,\text{clip}\!\left(\ln(1+\text{cupos})/\ln(1+q_{95}),\ 0,\ 1{,}2\right)\right)$$

### Calibración empírica del umbral y guarda anti-falsos positivos

Al no existir una etiqueta externa de "metros cuadrados vacíos", el umbral se calibró sobre los cuantiles empíricos de la red pública elegible ($$N = 3.342$$: $$p_{50} = 12{,}76$$, $$p_{75} = 22{,}33$$, $$p_{85} = 28{,}24$$, $$p_{90} = 32{,}70$$, $$p_{95} = 39{,}69$$):

1. **Nivel 1 — Caída crítica de matrícula ($$\text{IVCO} \ge 30{,}0$$, aprox. $$p_{87}$$ de la red pública elegible: 12,7 % de las escuelas alcanza ese valor):** requiere caída de matrícula $$\ge 25\text{ \%}$$, al menos 25 cupos proxy, pendiente 2021–2026 no positiva, al menos dos caídas interanuales entre 2022 y 2026, y contracción efectiva de cursos ($$\ge 1$$) o de horas/docentes ($$\le -10\text{ \%}$$) —o bien una caída de matrícula $$\ge 40\text{ \%}$$ aunque cursos, horas y dotación se mantengan (rótulo "planta fija": 14 de los 331 críticos)—.
2. **Nivel 2 — Casos borde / vigilancia temprana ($$\text{IVCO} \ge 20{,}0$$ sin cumplir todas las condiciones del nivel 1):** requiere caída $$\ge 20\text{ \%}$$, al menos 20 cupos menos, pendiente $$\le 0$$ y al menos dos caídas en 2022–2026. De las 424 escuelas públicas elegibles con $$\text{IVCO} \ge 30{,}0$$, 331 clasifican en nivel 1, 36 pasan a casos borde (de un total de 465 casos borde públicos) y **57 quedan sin alerta** por no cumplir las condiciones operativas del nivel 2 (**47** acumulan menos de 20 cupos proxy, **18** presentan pendiente 2021–2026 positiva, **4** registran menos de dos caídas en 2022–2026 y **2** caen menos de 20 %; criterios no excluyentes). En el listado corto los casos borde solo completan hasta 5 filas en regiones con menos de 5 críticos, siempre etiquetados explícitamente como caso borde.

La guarda **AFP-01** anuló el término de relación estudiantes por docente en **839 establecimientos públicos** (y **1.432** sumando particulares subvencionados) cuya relación estudiantes por docente (*student-teacher ratio*, distinta de *estudiantes por curso* o *class size*) bajó 15 % o más pero que perdieron menos de 15 % de su matrícula o expandieron su planta docente. La guarda no los retira del universo: 768 quedan sin alerta, 60 como casos borde y 11 como críticos por las demás señales. La proporción de estudiantes PIE no distingue a ambos grupos (mediana de 32,3 % en las públicas resguardadas y de 35,0 % en las públicas críticas); la lectura "contratación de apoyo" es compatible con el patrón, pero el tamizaje no observa la fuente de financiamiento de cada contratación.

## 3. Reglas de precedencia de las rutas territoriales

Las categorías asignadas al listado corto público son mutuamente excluyentes y exhaustivas, aplicadas en orden estricto de precedencia sobre un universo depurado de escuelas receptoras gratuitas (se excluyen recintos en situación crítica, escuelas sobredemandadas en SAE con `postulaciones 1.ª preferencia > vacantes`, microescuelas fuera del universo consolidado y particulares subvencionados con copago o sin información de gratuidad). Cada candidata debe cubrir **todos los niveles** enseñados por la escuela de origen (cobertura de subconjunto para Básica y Media) y la holgura estimada se **descuenta secuencialmente** por orden de IVCO descendente para evitar doble conteo o ciclos mutuos:

1. **Protección Rural / Co-uso comunitario (`AFP-02`):** todo establecimiento rural sin una escuela receptora gratuita válida con holgura remanente verificada ($$\ge 1{,}2\times$$ la matrícula actual) dentro de 5,0 km por red vial real **entre hasta las ocho candidatas gratuitas más cercanas de la misma región** (o sin enlace vial terrestre, como recintos insulares con `use_ferry = 0`) queda protegido contra cualquier traslado. Confirmar aislamiento definitivo en terreno exige ampliar la búsqueda más allá de ocho candidatas y verificar cruces limítrofes interregionales.
2. **Ruta 3 · Evaluar reconversión (sujeta a receptora y consulta):** existe receptora gratuita verificada con holgura remanente dentro del radio vial operativo (2,5 km urbano / 5,0 km rural en Valhalla), hay contracción severa ($$\le 50$$ estudiantes o caída $$\ge 55\text{ \%}$$) y presión territorial alta de cuidados a nivel comunal o regional (CASEN) (razón Censo 2024 `65+ / 6–17` $$\ge \max(0{,}95;\ \text{mediana } 0{,}922)$$, o dependencia CASEN 65+ $$\ge 17{,}41\text{ \%}$$ con `pob_80_mas >= 800`, o cobertura parvularia 0–3 —Sala Cuna y Nivel Medio— bajo la mediana nacional de **47,19 %** con `pob_0_3 >= 300`). Esta ruta y la Ruta 1 describen escenarios que, de adoptarse, implicarían cerrar el establecimiento; la condición de receptora con holgura es un filtro de factibilidad en registros, nunca un traslado resuelto. Toda eventual reconversión queda sujeta a consulta comunitaria y a auditoría normativa y de planta física en terreno (DS N.º 20/2021 del MINSAL vigente desde octubre de 2025, OGUC y Ley 20.422; Yu, Ishii y Qu 2026).
3. **Ruta 1 — Traslado voluntario a RBD receptor cercano:** existe receptora verificada con holgura remanente $$\ge 1{,}2\times$$ dentro del radio operativo, matrícula $$\le 80$$ o caída $$\ge 45\text{ \%}$$, y no clasifica en Ruta 3.
4. **Ruta 2 — Co-uso compartido (escuela-complejo):** conserva más de 80 estudiantes o carece de receptora única con holgura remanente suficiente dentro del radio vial, pero perdió al menos dos cursos (o al menos uno en recintos de cinco cursos o menos). Inspirado en el modelo coreano de *School Complex Facilities* (Jeong y Yoo 2026), sujeto a verificación de accesos diferenciados en terreno.
5. **Evaluación técnica en terreno sin ruta preasignada:** categoría residual para recintos que no cumplen las condiciones cerradas de las cuatro categorías previas.

> **Nota sobre secreto estadístico del Censo 2024.** En los microdatos públicos de personas (`personas_censo2024.parquet`), el INE suprime la edad en **51 comunas pequeñas/rurales** (`151.199` habitantes = `0,82 %` de los `18.480.432` residentes de Chile), por lo que los totales etarios nacionales citados (`2.560.690` de 65+, `2.911.505` de 6–17 y `668.159` de 0–3) corresponden a las **295 comunas** con edad publicada (`99,18 %` de la población). Cuatro escuelas rurales del listado corto (*Empedrado*, *Ninhue*, *Lago Verde* y *Cisnes*) pertenecen a comunas suprimidas (`n=150` en la Figura 3 Panel B); el visor muestra esta condición explícitamente y ofrece como contexto complementario la razón `60+ / 6–17` de la capa agregada `zona_localidad` sin mezclar escalas.

## 4. Pruebas de sensibilidad (S1–S5), resguardo comunitario y auditoría vial

Para verificar si el listado corto depende de ponderaciones arbitrarias, se ejecutaron primero cuatro perturbaciones independientes sobre el Top 5 regional ($$N = 74$$ RBDs en las 15 regiones con casos, dado que Tarapacá registra 0 críticos y 0 casos borde):

| Perturbación | Descripción | Jaccard global Top 5 | Jaccard regional promedio | Correlación Spearman | Coincidencia |
|---|---|---:|---:|---:|---:|
| S1 · Pesos iguales | 25 % para cada componente del IVCO | 0,741 | 0,768 | 0,993 | 63 / 74 |
| S2 · Ventana 2018–2026 | Pico Top-3 restringido a 2018–2025 | 0,701 | 0,724 | 0,891 | 61 / 74 |
| S3 · Docente sin relación estudiantes/docente | Solo contracción de horas de aula y dotación total | 0,701 | 0,730 | 0,964 | 61 / 74 |
| S4 · Escala absoluta | Ponderación adicional por $$\ln(1 + \text{cupos ociosos})$$ | 0,741 | 0,768 | 0,988 | 63 / 74 |
{: .table--compact .table--scroll}

El índice de *Jaccard* divide las coincidencias por el total de escuelas que aparecen en alguna de las dos listas (por ejemplo, $$63 / (74 + 74 - 63) = 0{,}741$$). En las cuatro perturbaciones el Jaccard global se mantiene entre **0,701 y 0,741** (sobre el umbral preespecificado de 0,60) y la correlación de rangos de Spearman, calculada sobre todo el universo elegible, oscila entre **0,891 y 0,993** (0,8905 a 0,9927). La estabilidad es agregada: el Jaccard regional mínimo es 0,429 en las cuatro perturbaciones, es decir, en la región menos estable coinciden tres de cinco escuelas.

**Auditoría de distancia vial (Valhalla 3.9.3) y asignación secuencial de holgura.** Sobre los 154 establecimientos públicos del listado corto se ejecutó ruteo vial real (`sources_to_targets` en modos vehicular y peatonal, `use_ferry = 0`) contra hasta las ocho escuelas receptoras gratuitas válidas más cercanas de la misma región (cobertura completa de niveles, no críticas y no sobredemandadas en SAE), descontando la matrícula asignada en orden de IVCO descendente para garantizar factibilidad simultánea (cero ciclos mutuos, cero receptoras sobreasignadas). El motor ruteó por red terrestre **149 establecimientos**; los **5 restantes** corresponden a recintos insulares o de referencia muy distante fuera del límite de matriz (`> 68–138 km`, ya en Ruta 2 o `AFP-02`). Evaluar ocho candidatos cambió la receptora óptima en **40 casos** respecto de la línea recta y la asignación secuencial reasignó **5 escuelas** tras agotarse la holgura de la primera opción. La razón empírica de circuidad vial medida (148 pares con distancia geodésica ≥ 100 m y razón válida en [0,8; 10,0]: 118 urbanos y 30 rurales) tiene mediana de **1,39×** global (**1,40×** urbana, **1,36×** rural; percentil 90 de **1,87×**). Al reclasificar con red vial real (`<= 2,5 km` urbano / `<= 5,0 km` rural) y holgura descontada, **22 de los 154 recintos (14,3 % del listado corto; 28,6 % de las 77 rutas geodésicas de traslado o reconversión)** cambiaron de categoría —frente a 16 (10,4 %) estimados por el factor uniforme 1,30×/1,45×—: **8 escuelas rurales** pasaron a Protección Rural (incluidas *García Hurtado* en Cañete, de 4,47 a 6,61 km; *Santa Margarita* en Galvarino, de 4,42 a 5,72 km; y *Berta Hidalgo* en Salamanca, de 3,26 a 5,13 km), **13 urbanas** pasaron a Ruta 2 de Co-uso (incluidas *Liceo N.º 4 Isaura Dinator* en Santiago, al exigir cobertura Básica+Media, y *Colegio Miraflores* en Viña del Mar, de 2,39 a 4,41 km) y **1 urbana** a Evaluación técnica. Con ello la distribución final es **67** en Ruta 2 (22.523 cupos), **29** en Ruta 3 (5.554), **26** en Ruta 1 (4.070), **25** en Protección Rural (985) y **7** en Evaluación técnica (1.007). Dos matices operativos acompañan esta clasificación: primero, **13 de las 154 escuelas** quedan dentro de una banda de **$$\pm 10\text{ \%}$$** del umbral vial (bandera `near_distance_threshold` en el CSV público); segundo, entre las **55 escuelas** en rutas con traslado (26 de Ruta 1 y 29 de Ruta 3), la receptora verificada es pública en **30** casos (19 SLEP, 9 Municipal DAEM, 2 Corp. Municipal), **particular subvencionada gratuita en 24 (43,6 %)** y de **administración delegada en 1 (1,8 %)** (columna `nearest_receiver_depe` en el CSV y campo `rec_depe` en el visor). En el CSV abierto se preservan además `rural_isolated_protected` (25, base Valhalla), `rural_isolated_protected_geodesic` (17, trazabilidad geodésica previa) y `modalidad_a_evaluar` (hipótesis a revisar en terreno).

**Sensibilidad `S5` (solo receptoras estrictamente públicas) y bandera de resguardo comunitario.** Sin alterar la clasificación primaria preespecificada (`67/29/26/25/7`), se auditan dos filtros complementarios sobre las **55 escuelas** ubicadas en rutas con traslado (26 en Ruta 1 y 29 en Ruta 3):

1. **Sensibilidad `S5` (exigir receptora estrictamente pública —SLEP, Municipal DAEM o Corp. Municipal—):** **30 de 55 (54,5 %)** conservan una receptora estrictamente pública (18 en Ruta 1 y 12 en Ruta 3), mientras que **25 (45,5 %)** —**24** con receptora particular subvencionada gratuita (43,6 %) y **1** de administración delegada (1,8 %)— pasarían a Ruta 2 de co-uso o a evaluación técnica en terreno si una política pública descartara trasladar matrícula hacia sostenedores privados o delegados.
2. **Bandera de resguardo comunitario (`resguardo_comunitario_flag`):** se activa en escuelas que alojan el **Programa 4 a 7** de SERNAMEG, registran **PIE $$\ge 40\text{ \%}$$** en 2026 o clasifican como **Crítico (planta fija)** (matrícula $$\le -40\text{ \%}$$ sin reducción de cursos ni horas docentes). En el listado completo de 154 escuelas, **64** activan al menos un resguardo (16 con Programa 4 a 7, 51 con PIE $$\ge 40\text{ \%}$$ y 4 planta fija; 90 sin resguardo). Entre las **55** escuelas en rutas con traslado, **30 (54,5 %)** activan resguardo —por ejemplo, *Esc. República de Francia* en Arica reúne los tres criterios (Programa 4 a 7, 48,8 % PIE y planta fija)—, por lo que requieren revisión prioritaria antes de cualquier traslado; al combinar ambas exigencias (`S5` estrictamente pública **y** sin bandera de resguardo), quedan **17 de 55** establecimientos (**12** en Ruta 1 y **5** en Ruta 3).

| Subconjunto de rutas con traslado | Total | Receptora pública (`S5`) | No pública → co-uso/eval. (`S5`) | Programa 4 a 7 | PIE ≥ 40 % | Planta fija | Con resguardo (unión) | Pública y sin resguardo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ruta 1 · Traslado voluntario | 26 | 18 (11 SLEP, 6 DAEM, 1 Corp.) | 8 (8 part. subv.) | 4 | 7 | 2 | 9 | 12 |
| Ruta 3 · Evaluar reconversión | 29 | 12 (8 SLEP, 3 DAEM, 1 Corp.) | 17 (16 part. subv., 1 adm. del.) | 3 | 20 | 1 | 21 | 5 |
| **Total rutas con traslado** | **55** | **30 (54,5 %)** | **25 (45,5 %)** | **7** | **27** | **3** | **30 (54,5 %)** | **17 (30,9 %)** |
{: .table--compact .table--scroll}

## 5. Oferta de cuidados del Mapa de Cuidados (corte 2023–2024)

Para contrastar la demanda demográfica (donde la mediana entre territorios región–área CASEN 2024 de dependencia funcional en 65+ años es **17,4 %**, `17,41 %` en `post5_hollowing_national_summary_v1.json`) con la oferta registrada, se integraron 11 capas OGC WFS oficiales del **Mapa de Cuidados** (IDE Chile / Ministerio de Bienes Nacionales / GeoServer CEPAL, corte 2023–2024, verificadas por hash SHA-256 en caché local) aplicando normalización canónica de comunas (`AISÉN→AYSÉN`, remoción de sufijos de sector entre paréntesis en CCCP) y un **control de plausibilidad espacial (`<= 20 km` a escuelas de la comuna declarada)**: **729** ELEAM (corrigiendo el rótulo comunal de *ELEAM Sanatorio Santa Elisa (Mariquina)* de La Unión a Mariquina; la capa no separa recintos privados pagados de plazas públicas, por lo que "sin ELEAM" actúa como piso conservador de déficit), **127** centros diurnos CEDIAM + referenciales con coordenadas validadas (de 130 registros comunales; 3 pines mal geocodificados —Quintero en Valparaíso, Pozo Almonte en Chaitén y San Ignacio— se excluyeron de distancias y mapa manteniendo el conteo comunal), **43** Condominios de Viviendas Tuteladas, **37** Centros Domiciliarios, **90** comunas base PRLAC, **140** comunas priorizadas *Chile Cuida*, **45** registros de avances de Centros Comunitarios de Cuidados y Protección (**34** con coordenadas validadas espacialmente: **26** en inicio de obras, **7** calificados y **1** en evaluación; 7 sin coordenadas válidas y 4 pines fuera de comuna en Illapel, Chanco, Padre Las Casas y Melipeuco excluidos de distancias y mapa; distancia geodésica mediana a cualquier CCCP validado: **26,9 km** sobre las 154 escuelas, con 131 a más de 5 km), **31** residencias SENADIS, **327** escuelas con **Programa 4 a 7** (SERNAMEG, con llave RBD) y **39** espacios HEPI. Todas las distancias a estos dispositivos se miden **en línea recta (geodésica)** para distinguirlas del ruteo vial Valhalla entre escuelas. De manera complementaria, la base MINEDUC Parvularia 2025 (Sala Cuna + Nivel Medio, usando códigos numéricos oficiales de `DEPENDENCIA`) muestra que en las 80 comunas del listado corto los sostenedores estrictamente públicos y delegados (JUNJI, Integra, VTF, Municipal y SLEP; códigos 1, 4, 5 y 6) concentran una mediana de **82,6 %** de la matrícula 0–3 (media **82,0 %**, mínimo **44,5 %**), mientras que al incluir particulares subvencionados (excluyendo solo particular pagado, código 3) la oferta gratuita alcanza una mediana de **100,0 %** (media **99,1 %**).

Esta capa **no modifica** la clasificación de las cinco rutas Valhalla preespecificadas (67 Ruta 2, 29 Ruta 3, 26 Ruta 1, 25 Protección Rural y 7 Evaluación técnica), sino que añade una capa de brecha sobre **oferta operativa existente** (`ELEAM` y `CEDIAM`, manteniendo los `34` CCCP proyectados o en obra validados como indicador separado de cartera):

| Ruta indicativa (Valhalla) | Escuelas | Sin ELEAM en comuna | Sin CEDIAM en comuna | > 5 km CEDIAM | > 5 km CCCP (cartera) | En Chile Cuida 140 | Mediana dist. CEDIAM |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ruta 2 · Co-uso compartido | 67 | 10 (14,9 %) | 16 (23,9 %) | 16 (23,9 %) | 53 (79,1 %) | 53 (79,1 %) | 2,61 km |
| Ruta 3 · Evaluar reconversión | 29 | 6 (20,7 %) | 10 (34,5 %) | 13 (44,8 %) | 25 (86,2 %) | 21 (72,4 %) | 4,38 km |
| Ruta 1 · Traslado voluntario | 26 | 3 (11,5 %) | 10 (38,5 %) | 8 (30,8 %) | 23 (88,5 %) | 23 (88,5 %) | 2,94 km |
| Protección Rural (AFP-02) | 25 | 21 (84,0 %) | 14 (56,0 %) | 25 (100,0 %) | 24 (96,0 %) | 14 (56,0 %) | 18,88 km |
| Evaluación técnica residual | 7 | 3 (42,9 %) | 2 (28,6 %) | 3 (42,9 %) | 6 (85,7 %) | 5 (71,4 %) | 4,18 km |
| **Total listado corto** | **154** | **43 (27,9 %)** | **52 (33,8 %)** | **65 (42,2 %)** | **131 (85,1 %)** | **116 (75,3 %)** | **3,60 km** |
{: .table--compact .table--scroll}

La clasificación `care_gap_tier` aplica cuatro reglas booleanas **excluyentes en orden estricto de precedencia** sobre oferta operativa (`com_has_cediam`, `d_cediam_km` y `d_eleam_km`, sin mezclar proyectos CCCP), adaptando la literatura de *desiertos de acceso* (Hillman 2016; Malik et al. 2018) como un **indicador de proximidad física al centro diurno** (no mide cupos por persona dependiente) e incorporando un resguardo anti-MAUP para que escuelas urbanas con un CEDIAM vecino a $$\le 2{,}0\text{ km}$$ cruzando el límite comunal no queden marcadas sin cobertura cercana:

1. **Sin cobertura diurna cercana en Chile Cuida 140 (43 escuelas; 27,9 %):** `((not com_has_cediam AND d_cediam_km > 2,0) OR d_cediam_km > 5,0) AND in_chile_cuida_140`.
2. **Sin cobertura diurna cercana fuera de Chile Cuida 140 (29 escuelas; 18,8 %):** `((not com_has_cediam AND d_cediam_km > 2,0) OR d_cediam_km > 5,0) AND not in_chile_cuida_140`.
3. **Oferta operativa parcial o distante (52 escuelas; 33,8 %):** tiene cobertura diurna dentro de la regla anterior, pero `d_eleam_km > 2,0 OR d_cediam_km > 2,0`.
4. **Oferta operativa cercana (≤ 2 km) (30 escuelas; 19,5 %):** `d_cediam_km <= 2,0 AND d_eleam_km <= 2,0`. Como indicador separado de cartera, solo **9** de estas 30 escuelas (5,8 % del listado corto) coinciden además con un CCCP validado proyectado o en obra dentro de 5 km.

Adicionalmente, el cruce exacto por código RBD con la capa de SERNAMEG identifica **16 escuelas del listado corto que figuraban en el corte 2023–2024 con el Programa 4 a 7** (8 en Ruta 2, 4 en Ruta 1, 3 en Ruta 3 y 1 en Evaluación técnica; entre ellas *Esc. República de Francia* en Arica, *Esc. España* en Valparaíso, *Esc. Ramón Vinay Sepúlveda* en Chillán y *Esc. Pudeto* en Ancud). En cuanto a los universos nacionales citados en el artículo principal: la matrícula nacional total (3.467.024 en 2026 frente a 3.541.840 en 2025, una caída neta de 74.816 estudiantes; 74.762 en escuelas con directorio activo) proviene de las tablas oficiales de matrícula MINEDUC 2025–2026 (todos los establecimientos y modalidades), mientras que los **4.512** establecimientos públicos regulares activos (2.159 en SLEP = 47,9 %; frente a 2.320 de 4.839 al incluir exclusivamente adultos y educación especial) corresponden al universo del Directorio MINEDUC 2026 filtrado en `post5_hollowing_national_summary_v1.json`. El conjunto enriquecido está disponible en el CSV abierto, en [viewer_data.json]({{ '/assets/data/tesis-post5/viewer_data.json' | relative_url }}) y en el resumen público de anclas [post5_audit_anchors.json]({{ '/assets/data/tesis-post5/post5_audit_anchors.json' | relative_url }}).

### 5B. Sensibilidad de rezago (2025–2026): cartera BIP al 30-11-2026, PRLAC (309) y CCCP (76+)

Dado que los servicios WFS oficiales de `mapa-cuidados.mbienes.cl` siguen congelados en su corte 2023–2024 (verificado en diciembre de 2026), se auditó si la inversión pública aprobada o en ejecución posterior reduce la brecha observada. Se descargaron las bases anuales **Iniciativas de Inversión del Banco Integrado de Proyectos (BIP) 2024–2027** publicadas por el MDSF en BIDAT (corte **30-11-2026**; **59.216** filas), conservando iniciativas únicas (`EBI_CODIGO`) con recomendación técnica favorable (`RS`) o presupuesto vigente/devengado > 0 y excluyendo partidas no edilicias (vehículos, buses, paneles solares, biciestacionamientos o sedes de clubes). El cruce exacto por código comunal (`CMN_CLAVE == cut_com`) sobre las **80 comunas** del listado corto identifica **158 iniciativas** en **54 comunas** (**121** de 154 escuelas), publicadas en formato abierto en [post5_bip_care_2024_2027.csv]({{ '/assets/data/tesis-post5/post5_bip_care_2024_2027.csv' | relative_url }}):

| Tipología BIP (2024–2027, corte 30-11-2026) | Nacional (`RS` / fin.) | En 80 comunas (IDIs · com.) | Nueva cap. / amp. / hab. en 80 com. | Cruce sobre comunas con déficit 2023–2024 |
|---|---:|---:|---:|---|
| **ELEAM / Hogares de ancianos** | 5 (3 ejec.) | 3 · 3 com. | 1 · 1 com. (`Linares`) | **2 de 36 comunas sin ELEAM** (`San Ignacio` ejec., `Coyhaique` diseño); **0** recintos nuevos (ambas reposiciones) |
| **CEDIAM / Centros Diurnos AM** | 22 (22 ejec.) | 5 · 5 com. | 3 · 3 com. | **1 de 37 sin CEDIAM** (`Villa Alegre`) y **2 de 50 sin cobertura diurna** (`Villa Alegre`, `Pencahue`) |
| **Centros Comunitarios de Cuidados (CCCP)** | 0 | 0 · 0 com. | 0 · 0 com. | No se financian vía BIP tradicional (cartera MINVU/DS 27 y convenios MDSF) |
| **Viviendas Tuteladas (CVT)** | 34 (26 ejec.) | 16 · 14 com. | 14 · 12 com. | 8 comunas con escuelas sin cobertura diurna; dispositivo habitacional distinto de CEDIAM/ELEAM |
| **Otros Centros Adulto Mayor** | 6 (6 ejec.) | 3 · 3 com. | 3 · 3 com. | `Salamanca`, `Cabildo` y `Pedro Aguirre Cerda`; centros comunitarios distintos de CEDIAM clínico |
| **Jardines Infantiles y Salas Cuna** | 281 (190 ejec.) | 131 · 46 com. (112 esc.) | **52 · 33 com. (77 esc.)** | **13 IDIs en 6 de 22 comunas rurales protegidas** y 60 IDIs en 22 de 50 sin cobertura diurna |
{: .table--compact .table--scroll}

Fuera del BIP, dos despliegues del SNAC avanzaron con fuerza en 2025–2026 pero carecen todavía de padrón georreferenciado abierto en BIDAT o en el WFS: (1) la **Red Local de Apoyos y Cuidados (PRLAC)** pasó de 90/140 comunas a **215** comunas de continuidad en 2025 (alrededor de 37.000 hogares) y proyecta **309** comunas en 2026 (**Resolución N.º 2 de 30-01-2026** de la Subsecretaría de Servicios Sociales, modificatoria de la Res. Ex. N.º 5/2025, Asignación 24-03-351); por tratarse de atención domiciliaria, amplía la contraparte municipal para co-uso escolar pero no cierra la brecha física de recintos; y (2) los **Centros Comunitarios de Cuidados (CCCP)** ejecutados por MINVU/MDSF superaron **76** recintos inaugurados en 2026 rumbo a la meta de **100** (frente a los 34 validados del WFS 2023–2024). En el visor territorial la cartera BIP se agrega por comuna sin alterar las cinco rutas Valhalla ni las reglas del corte WFS 2023–2024.

## 6. Inventario completo de las 16 regiones de Chile

La tabla resume el universo elegible público ($$N_r$$), la magnitud de la caída crítica de matrícula, los casos borde, el corte del percentil regional $$p_{95}$$, el total seleccionado en el listado corto descargable y la comparación agregada con el sector particular subvencionado. Todos los conteos corresponden a **establecimientos educacionales del Directorio abierto MINEDUC (entidades institucionales públicas por RBD, nunca recuentos individuales de estudiantes ni personas)**, por lo que no aplica supresión estadística de privacidad individual sobre celdas de 1 a 9 escuelas. El listado completo de los **154 RBDs públicos** está disponible para descarga directa en formato abierto: [post5_regional_shortlist.csv]({{ '/assets/data/tesis-post5/post5_regional_shortlist.csv' | relative_url }}).

| Región | Públicos elegibles ($$N_r$$) | Críticos públicos | % críticos | Cupos proxy públicos | Casos borde | Corte $$p_{95}$$ | Seleccionados CSV | Part. subv. críticos (agregado) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Arica y Parinacota | 37 | 1 | 2,7 % | 98 | 3 | 21,8 | 4 | 0 (0,0 %) |
| Tarapacá | 42 | 0 | 0,0 % | 0 | 0 | 26,9 | 0 | 3 (4,8 %) |
| Antofagasta | 91 | 1 | 1,1 % | 380 | 4 | 22,6 | 5 | 0 (0,0 %) |
| Atacama | 79 | 6 | 7,6 % | 1.473 | 16 | 34,0 | 5 | 1 (4,2 %) |
| Coquimbo | 199 | 13 | 6,5 % | 1.675 | 33 | 35,2 | 7 | 2 (1,6 %) |
| Valparaíso | 377 | 27 | 7,2 % | 5.209 | 46 | 33,5 | 18 | 14 (4,1 %) |
| Metropolitana | 647 | 78 | 12,1 % | 21.344 | 88 | 40,3 | 33 | 70 (6,8 %) |
| O'Higgins | 288 | 14 | 4,9 % | 3.287 | 28 | 32,4 | 10 | 5 (3,7 %) |
| Maule | 352 | 25 | 7,1 % | 3.589 | 35 | 34,6 | 15 | 1 (0,7 %) |
| Ñuble | 167 | 12 | 7,2 % | 1.252 | 20 | 41,2 | 5 | 4 (5,6 %) |
| Biobío | 356 | 69 | 19,4 % | 13.235 | 71 | 49,4 | 17 | 19 (7,9 %) |
| La Araucanía | 241 | 20 | 8,3 % | 1.705 | 32 | 38,4 | 10 | 35 (9,9 %) |
| Los Ríos | 114 | 12 | 10,5 % | 2.098 | 17 | 38,9 | 5 | 8 (7,8 %) |
| Los Lagos | 279 | 44 | 15,8 % | 5.983 | 53 | 44,5 | 10 | 10 (5,8 %) |
| Aysén | 38 | 5 | 13,2 % | 613 | 10 | 41,7 | 5 | 2 (9,5 %) |
| Magallanes | 35 | 4 | 11,4 % | 847 | 9 | 40,3 | 5 | 0 (0,0 %) |
| **Total nacional** | **3.342** | **331** | **9,9 %** | **62.789** | **465** | — | **154** | **174 (6,0 %)** |
{: .table--compact .table--scroll}

*Nota de redondeo:* los cupos proxy se calculan por establecimiento como `media Top-3 − matrícula 2026` (con decimales) y se redondean a entero al presentar cada agregado o fila; por ello la suma de los enteros regionales es 62.788 frente al total nacional sin redondeo intermedio de 62.789, y en el listado corto de 154 escuelas el total sin redondeo intermedio es **34.138** frente a **34.139** al sumar los enteros por ruta, **34.137** al sumar los enteros regionales y **34.140** al sumar los enteros escuela por escuela en la tabla del visor.

## 7. Evidencia comparada y marco normativo: separación epistémica de fuentes

- **Artículos en revistas académicas (DOI verificado en Crossref):** Andrews, Duncombe y Yinger (2002); Elacqua et al. (2012); Engberg et al. (2012); Brummet (2014); Hillman (2016); Schiltz y De Witte (2017); Beuchert et al. (2018); Epple, Jha y Sieg (2018); Grau, Hojman y Mizala (2018); Jeong y Yoo (2026); Yu, Ishii y Qu (2026).
- **Capítulos de libro académicos (DOI verificado en Crossref):** Hara (2015); Duncombe y Yinger (2020).
- **Normativa chilena vigente (BCN LeyChile):** Ley N.º 21.805 (promulgada 2-feb-2026, publicada D.O. 16-feb-2026; crea el SNAC, la Secretaría de Apoyos y Cuidados y el Comité Interministerial con asiento de MINEDUC); Ley N.º 21.040 (crea el Sistema de Educación Pública, restringe cambios de destino hasta el traspaso en sus disposiciones transitorias 11.ª y 12.ª y regula luego el patrimonio y fines públicos de los SLEP bajo fiscalización de Contraloría); Decreto Supremo N.º 20/2021 del MINSAL (publicado 30-sep-2022, vigente desde 1-oct-2025, que derogó el DS N.º 14/2010 y regula establecimientos de larga estadía para personas mayores, ELEAM, distinguiendo nuevas instalaciones del régimen transitorio), junto con OGUC (DS N.º 50) y Ley N.º 20.422 de accesibilidad universal.
- **Informes oficiales, multilaterales y de centros de estudios:** Encuesta oficial del Ministerio de Educación de Japón (MEXT, corte 1 de mayo de 2024, publicada en marzo de 2025: 8.850 escuelas cerradas FY2004–2023, 7.612 edificios en pie, 5.661 reutilizados = 74,4 %, 1.503 sin uso definido = 19,7 %); Banco Interamericano de Desarrollo (Aranco 2020); Center for American Progress (Malik et al. 2018).
- **Prensa verificada (no revisada por pares):** *The Korea Times* (23 de febrero de 2025), citando datos acumulados del Ministerio de Educación de Corea del Sur sobre más de 4.000 escuelas cerradas (4.008; más de 91 % primarias).
