---
layout: single
classes: [thesis-recreation-post, thesis-extension-post, post3-evidence]
title: "Replicar mi tesis en 3 cucharadas (parte I): qué sobrevivió y qué corrigió la evidencia"
subtitle: "Volví a medir mi tesis de 2014 sobre entrada y salida de colegios. La historia general resistió, varias cifras no, y los archivos de cálculo permitieron entender por qué."
date: 2026-08-29 09:30:00 -0400
last_modified_at: 2026-12-13 10:00:00 -0300
categories: [datos, educacion, politica-publica]
tags: [replicabilidad, educacion, mercado-escolar, voucher, mineduc, analisis-de-duracion, vulnerabilidad, auditoria]
description: "Recreé los resultados de mi tesis de 2014 sobre establecimientos educacionales en Chile y audité sus 34 afirmaciones con fuentes primarias: 18 respaldadas, 15 errores o matices de 2014 corregidos, 1 escala compartida corregida, 0 errores abiertos y 0 inconclusos."
excerpt: "La tesis no salió intacta, pero tampoco se derrumbó. Los archivos productores permitieron cerrar los 34 juicios con tercera fuente verificada, sin errores abiertos ni cabos sueltos."
author: clabra
lang: es
ref: replica-tesis-establecimientos-educacionales
permalink: /datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/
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
  teaser: /assets/images/heroes-v2/replica-tesis-establecimientos-educacionales/teaser-1280x720.webp
  og_image: /assets/images/heroes-v2/replica-tesis-establecimientos-educacionales/og-1200x630.webp
  og_image_alt: Tesis archivada y modelos escolares reconstruidos como metáfora de una réplica que corrige su original.
  overlay_image: /assets/images/heroes-v2/replica-tesis-establecimientos-educacionales/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/replica-tesis-establecimientos-educacionales/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser_mobile: /assets/images/heroes-v2/replica-tesis-establecimientos-educacionales/teaser-mobile-640x360.webp
visual_id: replica-tesis-establecimientos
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

{% include thesis-series-nav.html current=1 %}

{% include thesis-takeaway.html
  lang="es"
  gloss_hint=true
  lead="Al auditar mi tesis de 2014 sobre escuelas chilenas (1992–2012), la historia central resistió: el sector municipal se contrajo, el particular subvencionado creció y salieron colegios más vulnerables. Los 34 juicios quedaron cerrados con fuentes primarias: 18 respaldados, 15 errores o matices de 2014 corregidos, 1 escala compartida corregida, 0 errores abiertos hoy y 0 inconclusos."
  c1="qué sobrevivió de 1992–2012: 2.168 entradas, 2.069 salidas, mayor vulnerabilidad en quienes salen en Santiago y 18 juicios respaldados."
  c2="qué corrigió la evidencia: transcripciones, truncamiento a tres decimales, varianzas cruzadas, escala del índice de concentración, matices en figuras y caída previa de alumnos por docente."
  c3="qué pasa a la extensión: alerta útil para priorizar con calibración pendiente, frontera no causal y definición operativa de cierres."
  status="Réplica crítica y evidencia asociacional (1992–2012)"
  limit="Ningún hallazgo de esta entrega identifica efectos causales ni es una réplica independiente: la tesis y su auditoría son de mi autoría."
  annex_url="/datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/anexo-metodologico/"
  annex_label="Anexo metodológico I"
%}

La historia central de mi tesis de magíster de 2014 sobre entrada y salida de establecimientos educacionales en Chile (1992–2012) resiste un examen reproducible, pero varias de sus cifras publicadas estaban equivocadas.[^tesis] En las décadas cubiertas por esta serie cambiaron las reglas del sistema escolar —municipalización, financiamiento compartido, Subvención Escolar Preferencial (SEP), Ley de Inclusión, Nueva Educación Pública y Servicios Locales de Educación Pública (SLEP)—.[^regimenes] Antes de extender el análisis hasta 2026 (con foco 2015–2026 en la parte II y trazabilidad longitudinal desde 2005 en las partes III y IV), esta entrega audita qué resultados de 2014 se sostienen con exactitud. En la taxonomía de Clemens, el ejercicio combina **verificación y reproducción** sobre los mismos datos y especificaciones con **pruebas de robustez** cuando un modelo requiere reespecificación.[^clemens2015]
{: .text-justify}

El balance canónico abarca **34 juicios** sobre los **26 objetos visuales** de la tesis (8 cuadros y 18 figuras), contrastados mediante **50 hipótesis técnicas** frente a los archivos primarios originales: **18 juicios quedaron respaldados** con tercera fuente independiente verificada, **15 contenían errores o matices exclusivos de 2014** (entre transcripciones, truncamiento editorial a tres decimales, definiciones y prosa parcialmente sostenida en figuras, todos medidos y corregidos en la reconstrucción), **1 fue un calce heredado** por adoptar la misma escala errónea de concentración (corregido), **0 presentan errores abiertos hoy** y **0 quedan inconclusos**. Una revisión posterior depuró y cerró los últimos casos frente a planillas y gráficos originales (detalle en el anexo I). Esta auditoría no es una réplica independiente: revisa mi propio trabajo con mayor trazabilidad y con el sesgo inevitable de auditarse a uno mismo.
{: .text-justify}

Cuatro definiciones acotan la lectura desde el inicio. “Entrada” y “salida” designan aparecer o desaparecer del directorio administrativo por Rol Base de Datos (RBD), no necesariamente un cierre efectivo; “incumbentes” son los colegios que permanecen activos; “IVE” es el Índice de Vulnerabilidad Escolar agregado por colegio; y “SIMCE” es la prueba nacional estandarizada de aprendizaje. La ecuación de Mundlak, la calibración del modelo de riesgo, el inventario verificable de los 34 juicios y la definición de cierres inferidos viven en el [anexo metodológico I]({{ '/datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/anexo-metodologico/' | relative_url }}).
{: .text-justify}

## Cucharada 1: qué sobrevivió

Entre 1992 y 2012 el sistema escolar chileno no solo sumó o restó colegios: experimentó una **reasignación estructural entre dependencias** desde el sector municipal hacia el particular subvencionado. La reconstrucción contabiliza 2.168 entradas y 2.069 salidas: 346 entradas y 1.135 salidas en municipales; 1.468 y 597 en particulares subvencionados; y 354 y 337 en particulares pagados.
{: .text-justify}

<figure class="align-center">
  <a class="image-popup" href="{{ '/assets/images/replica-tesis-establecimientos/cara-a-cara-movilidad.webp' | relative_url }}" title="Figura 1 — Movilidad por dependencia" aria-label="Abrir la Figura 1 ampliada">
    <img src="{{ '/assets/images/replica-tesis-establecimientos/cara-a-cara-movilidad.webp' | relative_url }}" alt="A la izquierda, la figura de movilidad total por dependencia administrativa publicada en 2014. A la derecha, la réplica de 2026: municipal 346 entradas y 1.135 salidas, particular subvencionado 1.468 y 597, particular pagado 354 y 337." loading="lazy" decoding="async">
  </a>
  <figcaption><strong>Figura 1</strong> — Movilidad por dependencia. La reconstrucción totaliza 2.168 entradas y 2.069 salidas; la planilla de 2014, 2.160 y 2.065. El patrón —salida municipal y entrada subvencionada— sobrevive. Fuente: Labra Olivares (2014), tesis de magíster (izquierda), y recreación propia sobre el directorio 1992–2012 (derecha).</figcaption>
</figure>

Los números de la Figura 1 de la tesis operan sobre dos universos que el manuscrito original declara por separado. El panorama inicial trabaja con el directorio sin filtro (2.704 entradas y 2.637 salidas): frente a su hoja productora y al gráfico incrustado del documento, cinco de las seis participaciones sectoriales de 2014 redondean exactas (65 %, 19 % y 17 % en entradas; 50 % y 33 % en salidas) y solo particulares pagados en salidas se desvía menos de un punto (16,19 % escrito como 17 %). Páginas después, una nota explícita introduce el universo filtrado territorial (2.160 entradas y 2.065 salidas), que la reconstrucción reproduce en 2.168 y 2.069 con una distancia acumulada de **3,05 puntos porcentuales** sumada sobre las seis participaciones sectoriales. Distinguir ambos universos evita confundir un cambio de muestra declarado con un error del texto original.
{: .text-justify}

La segunda conclusión que resiste es distributiva. En el Gran Santiago (**Cuadro 2** de la tesis), los colegios que salen del registro atendían una matrícula más vulnerable que los incumbentes: 87,4 % frente a 78,3 % en municipales, 72,2 % frente a 62,8 % en particulares subvencionados y 74,9 % frente a 68,4 % en el total. Las 42 celdas reconstruidas coinciden dentro del redondeo publicado, pero el tamaño muestral impreso (8.089) no coincide con el universo que las reproduce (8.407 en las dependencias visibles y 8.573 en el margen total): sobrevive la magnitud, no la identidad exacta de la muestra.
{: .text-justify}

Este patrón describe selección (qué escuelas salen), no el efecto del cierre. Con datos de 2002 a 2012, Paredes y Fresard vinculan menor matrícula con mayor probabilidad de salida y siguen el destino de los alumnos;[^paredes2018] Núñez, Solís y Soto documentan cómo el cierre de escuelas rurales afecta la cohesión comunitaria.[^nunez2014] Un directorio de colegios de 1992–2012 no observa trayectorias estudiantiles ni vida local.
{: .text-justify}

También sobreviven resultados acotados: 10 de los 11 coeficientes de la parte fija publicados en el Cuadro 7 de la tesis (todos salvo el rezago del SIMCE de matemáticas, de 12 términos con la constante en la salida productora), los cinco años pico de salida municipal de la Figura 6 de la tesis (1994, 1998, 2003, 2006 y 2011, con 290 salidas en 2006 y 2011 en la planilla y 253 en el panel al agrupar por año efectivo de cierre), las seis barras de crecimiento de la subvención y el panel derecho de la Figura 5 de la tesis (coincidencia exacta 6/6 y 40/40), la brecha SIMCE de los particulares subvencionados que cierran (−4,3 % respecto de la media comunal), las tasas medias anuales de movilidad bruta sobre el stock rezagado (6,3 % en particular pagado, 4,5 % en particular subvencionado y 1,6 % en municipal) y las siete comunas que superan 5 % anual medio de movilidad (sobre 346 comunas en el texto y 345 en la receta).
{: .text-justify}

{: .table-caption}
**Tabla 1.** Balance de la auditoría y hallazgos verificados

| Nivel | Resultado | Evidencia | Veredicto |
|---|---|---|---|
| Balance global (34 juicios) | 18 respaldados; 15 errores o matices exclusivos de 2014 (todos medidos y corregidos); 1 calce heredado (corregido); 0 errores abiertos hoy; 0 inconclusos | Tercera fuente independiente (planillas, gráficos incrustados, salidas de Stata y reejecuciones) en los 34 juicios. | La historia general resiste; cero cabos sueltos ni errores abiertos. |
| Cobertura y revisión posterior | 34/34 juicios verificados con tercera fuente (23 productores, 9 reejecuciones y 2 estándares externos) | Contraste completo de planillas, gráficos XML, salidas de Stata y paneles; incluye el cierre del truncamiento a 3 decimales (Cuadros 5, 7 y 8) y de las Figuras 4, 5, 10, 13, 17 y 18 de la tesis. | Cobertura total sin forzar coincidencias. |
| Rezago SIMCE (Cuadro 7 de la tesis) | Publicado: 0,003; salida productora y dos motores: 0,001 | 0,000533 redondea a 0,001; los otros 10 coeficientes de la parte fija coinciden. | Error de transcripción en 2014. |
| Varianzas (Cuadro 6 de la tesis) | Publicado: 3,82 y 2,791 | Eran log-desviaciones estándar sin exponenciar y cruzadas (reales: 265,6 y ≈ 2.080). | Error de interpretación en 2014. |
| IHH comunal (Figura 11 de la tesis) | Santiago publicado: 1.534; filtro > 2,5 marcaba 318/337 comunas | Escala canónica 0–10.000: Santiago 153,4 en planilla (≈ 152 reconstruido); 66 comunas > 2.500 y 113 > 1.800. | Error de escala (×10) en 2014. |
| Ciudades menores (Figura 7 de la tesis) | Publicado: cerca de 80 % en < 15.000 hab. | Partición real capital/no capital: 78,3 %; umbral literal < 15.000 hab.: 11 %. | La prosa describía otra partición. |
| Brecha SIMCE y movilidad | Brecha subvencionada: −4,3 % vs. media comunal; tasas medias: 6,3 %, 4,5 % y 1,6 % | Hojas productoras recuperan el porcentaje y los 80/80 puntos de movilidad sobre stock rezagado. | Calce correcto; lectura no causal. |
| Descomposición entre/dentro (Cuadro 7) | SIMCE rezagado y ln(matrícula): entre colegios 0,012131 (*t* = 16,27); dentro −0,000048 (*t* = −0,53; IC 95 % −0,00023 a +0,00013) | Dispositivo de Mundlak (CRE) en MCO combinados con EE por conglomerado (RBD) sobre 14.704 obs. y 2.640 colegios. | Asociación concentrada entre colegios; nulo interno con cotas de sensibilidad. |
| Sombra de la muerte (Cuadro 3) | Brecha media −5,90 (municipal) y −6,23 (subvencionado); caída adicional −0,216 y −0,148 alumnos/docente por año | Descomposición descriptiva retrospectiva (sin EE en pendientes adicionales) sobre 59.808 obs. (2004–2011). | Selección y contracción gradual previa; no causal. |
| Alerta prospectiva (Cuadro 10) | Entrenamiento 2007–2008, prueba 2009–2011 sobre salidas brutas: AUC = 0,8517; Brier = 0,008196 vs. 0,008324 nulo | Decil superior captura 43,7 % de 151 salidas (69,5 % en quintil), pero VPP ≈ 3,7 % (lift 4,4) y riesgo predicho 0,60 % vs. 0,84 % observado. | Ordena bien; muchas falsas alarmas y subestima nivel. |
{: .table--compact .table--scroll}

El inventario por objeto visual confirma el cierre completo: los 26 cuadros y figuras cuentan con verificación primaria mediante tercera fuente independiente, sin divergencias inexplicadas, sin errores abiertos en la reconstrucción y sin juicios inconclusos.
{: .text-justify}

## Cucharada 2: qué corrigió la evidencia

Una discrepancia entre la tesis de 2014 y su reconstrucción no identifica por sí sola al culpable: puede provenir de transcripción, código, muestra o cambio de estimando. Herndon, Ash y Pollin solo pudieron aislar errores de código y exclusiones tras obtener la planilla original de Reinhart y Rogoff;[^herndon2013] Christensen y Miguel muestran que abrir datos y código somete la credibilidad a examen,[^christensen2018] y Hamermesh advierte que la réplica pura es más celebrada que practicada.[^hamermesh2007] Por eso la auditoría incorporó los archivos productores de 2014 (salidas de Stata, planillas y gráficos) como tercera fuente aislada, impidiendo que una corrección técnica reescribiera el registro histórico.
{: .text-justify}

<figure class="recreation-pipeline-figure">
  <a href="{{ '/assets/images/replica-tesis-establecimientos/pipeline-recreacion-es.svg' | relative_url }}" target="_blank" rel="noopener">
    <picture>
      <source media="(max-width: 47.99em)" srcset="{{ '/assets/images/replica-tesis-establecimientos/pipeline-recreacion-es-mobile.svg' | relative_url }}">
      <img src="{{ '/assets/images/replica-tesis-establecimientos/pipeline-recreacion-es.svg' | relative_url }}" alt="Tres clases de insumos —piezas y datos, estadística descriptiva y econometría asociacional— atraviesan una cadena compartida de custodia, ejecución, comparación y atribución antes de clasificar el resultado y declarar la frontera causal." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption><strong>Figura 2</strong> — Cadena de recreación y control. Si una comprobación falla, la afirmación se detiene; una coincidencia aparente no reemplaza la evidencia ausente. Fuente: elaboración propia.</figcaption>
</figure>

Esta cadena fija una regla operativa para el análisis de políticas públicas: **reejecutable no significa recreable; recreable no significa coincidente; coincidente no significa correcto; correcto no significa causal**.
{: .text-justify}

### Errores documentados de 2014 y reespecificaciones

Los fallos más claros fueron de transcripción, truncamiento editorial y lectura de salidas. En el Cuadro 7 de la tesis, el rezago del SIMCE de matemáticas apareció como 0,003, pero la salida original de Stata imprimía 0,001 y la reestimación arroja 0,000533 (redondea a 0,001); en el mismo cuadro la varianza del intercepto se transcribió como 0,001 cuando el productor daba 0,0018 (redondeo a 0,002, pero truncamiento a tres decimales igual a 0,001). Ese mismo patrón editorial de truncar a tres decimales en vez de redondear explica los Cuadros 5 y 8 de la tesis: en el Cuadro 5 (*N* = 30.484), 19 de 20 coeficientes y 18 de 20 errores estándar calzan exactamente bajo truncamiento hacia cero (las tres celdas restantes coinciden por redondeo estándar a distancia máxima de 0,000102; el patrón es fuertemente sistemático, con *p* = 1,91 × 10⁻⁶ en una prueba binomial descriptiva bajo independencia), y en el Cuadro 8 (*N* = 3.414), los 12 términos y sus 12 errores estándar —incluidos los de varianzas por método delta— coinciden exactamente entre la salida municipal de 2014 y Stata 17 una vez aplicado el truncamiento. En el Cuadro 6 de la tesis, dos filas rotuladas como varianzas eran logaritmos de desviaciones estándar sin exponenciar y con las etiquetas cruzadas: 3,82 y 2,791 correspondían en realidad a varianzas de 265,6 (entre comunas) y 2.079,7 (residual, aproximadamente 2.080 dada la precisión impresa).[^fn3]
{: .text-justify}

En el Gran Santiago (Cuadro 7: 14.704 observaciones en 2.640 colegios), la varianza de la pendiente aleatoria en el borde numérico (2,1 × 10⁻¹⁵) indicaba ausencia de heterogeneidad detectable; la falla metodológica de fondo era el supuesto de exogeneidad de los efectos aleatorios junto con tres covariables transversales de 2006 invariantes en el tiempo. Al reestimar el logaritmo de la matrícula con la {% include gloss-term.html term="descomposición de Mundlak" def="Separa una relación en dos partes: las diferencias estables entre colegios y los cambios dentro de un mismo colegio a lo largo del tiempo, añadiendo el promedio histórico de cada variable (efectos aleatorios correlacionados, CRE)." example="Permite distinguir si las escuelas con mejor puntaje histórico siempre tuvieron más matrícula o si un cambio anual de puntaje se asocia con más alumnos al año siguiente." %} en MCO combinados y errores estándar por conglomerado de RBD,[^mundlak1978][^chamberlain1982] **la asociación positiva del SIMCE rezagado se concentra entre colegios** (0,012131; *t* = 16,27), mientras **dentro de un mismo colegio no se detecta asociación con la matrícula siguiente** (−0,000048; *t* = −0,53; IC al 95 % de −0,00023 a +0,00013). Esta lectura no es causal y requiere tres cautelas explícitas: los años sin aplicación SIMCE se interpolaron antes de rezagar, la variación anual escolar contiene ruido que atenúa el coeficiente interno hacia cero y la versión dinámica con matrícula rezagada arroja un valor interno positivo (0,000174; *t* = 2,44, expuesto al sesgo de Nickell). El [anexo metodológico I]({{ '/datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/anexo-metodologico/' | relative_url }}) presenta ambas especificaciones como cotas.
{: .text-justify}

El error de mayor impacto para política pública estuvo en el {% include gloss-term.html term="Índice de Herfindahl–Hirschman (IHH)" def="Mide cuán concentrada está la matrícula de una comuna en pocos colegios. Se calcula sumando las participaciones al cuadrado y va de 0 (muy repartido) a 10.000 (un solo colegio)." example="Con dos colegios iguales el IHH es 5.000; con diez colegios iguales baja a 1.000." %}, usando la comuna como aproximación operativa del mercado local y tomando como referencia los umbrales de alta concentración de las guías de fusiones del Departamento de Justicia y la Comisión Federal de Comercio de EE. UU. (DOJ/FTC: 2.500 en 2010 y 1.800 desde 2023).[^dojftc] La planilla original guardó el índice por cien y aplicó la fórmula mayor que 2,5 —equivalente a 250 en la escala canónica, diez veces más permisivo—, clasificando como altamente concentradas a 330 de 346 comunas en la hoja original y a 318 de 337 en el panel reconstruido, cuando sobre la escala correcta son **66 comunas** con el umbral de 2.500 y **113** con el de 1.800. Santiago figuró en 1.534, mientras el valor corregido de la planilla es 153,4 y el del panel reconstruido ronda 152. Multiplicar el índice por una constante no altera el signo ni el valor *p*: la pendiente negativa no distinguible de cero al 5 % (*p* = 0,084 en 337 comunas) proviene de regresar la movilidad anual contra la variable del *do-file* en una relación bivariada, a diferencia del signo positivo que reportaba el modelo jerárquico comunal de 2014 (Cuadro 8).
{: .text-justify}

<figure class="align-center">
  <a class="image-popup" href="{{ '/assets/images/replica-tesis-establecimientos/cara-a-cara-ihh.webp' | relative_url }}" title="Figura 3 — Concentración y movilidad" aria-label="Abrir la Figura 3 ampliada">
    <img src="{{ '/assets/images/replica-tesis-establecimientos/cara-a-cara-ihh.webp' | relative_url }}" alt="A la izquierda, la figura publicada en 2014 con un índice de concentración entre 0 y 100. A la derecha, la recreación sobre la escala canónica de 0 a 10.000, con pendiente negativa y p igual a 0,084." loading="lazy" decoding="async">
  </a>
  <figcaption><strong>Figura 3</strong> — Concentración y movilidad. En la regresión bivariada sobre la variable del do-file (337 comunas), la pendiente es negativa pero no significativa al 5 % (p = 0,084). El filtro erróneo de la planilla marcaba 318 de 337 comunas; en escala canónica son 66 sobre 2.500 y 113 sobre 1.800. Fuente: Labra Olivares (2014), izquierda, y recreación propia, derecha.</figcaption>
</figure>

Otros cuatro errores exclusivos de 2014 correspondieron a definiciones y ensamblaje de tablas: la prosa de la Figura 7 de la tesis atribuía cerca de 80 % de la movilidad de seis regiones a ciudades menores de 15.000 habitantes, cuando el gráfico separaba capitales regionales del resto (78,3 %) y el umbral literal de población daba 11 %; el Cuadro 1 de copago mezcló medias de 5.022 observaciones con un tamaño muestral impreso de 5.465; en la Figura 10 de la tesis el texto mezcló el conteo de entradas particulares subvencionadas en básica y básica-párvulos (901 de 1.365 = 66,01 % en la planilla; 873 de 1.305 = 66,90 % reconstruido) con la cuota del total de entradas subvencionadas (1.450 de 2.160 = 67,13 %; 1.413 de 2.082 = 67,87 % reconstruido); y dos de cuatro comunas presentadas con movilidad de 1 % superaban en realidad 3 %.
{: .text-justify}

Por último, al contrastar cuantitativamente las figuras de la tesis que el texto comentaba solo en prosa o en gráficos de coeficientes, cuatro afirmaciones resultaron parcialmente sostenidas:
{: .text-justify}

- **Movilidad neta y ciclo macroeconómico (Figura 4 de la tesis, 80/80 puntos exactos):** la sensibilidad de colegios particulares pagados al crecimiento rezagado del PIB (*r* = +0,706; *p* = 0,0005) y las sendas opuestas municipal/subvencionado en 1998, 2003 y 2006 se sostienen, pero no se encontró evidencia de absorción municipal con esta medida (*r* = −0,018; *p* = 0,94; IC al 95 % amplio de −0,46 a +0,43 sobre 20 años, y movilidad neta municipal negativa en 18 de los 20 años).
- **Estabilidad de brechas SIMCE (Figura 13 de la tesis, 10/10 puntos exactos):** el signo negativo se sostiene en los seis pares nivel por asignatura (*p* ≤ 0,0017), pero en 8.º básico la brecha se amplía significativamente de −0,25 % en 2000 (no significativa) a −8,06 % en 2011 (diferencia de −7,81 puntos porcentuales; *z* = −5,08; *p* < 0,0001) y los municipales de 2.º medio cruzan cero.
- **Sensibilidad entre modelos (Figura 17 de la tesis):** la señal de cierre es estable en cinco modelos (−4,04 a −5,38 puntos; *p* ≤ 0,019), pero el cuarto modelo (Lenguaje en la Región Metropolitana) corrió con un solo clúster regional y sin errores estándar, y el segundo MCO no eliminó controles ni agrupó por colegio.
- **Imputación por mediana (Figura 18 de la tesis):** la señal de cierre resiste la imputación (−5,09 frente a −5,21 y −5,11 puntos; *p* < 0,001), pero la cobertura real sube de 71,9 % a 81,3 % (80,4 % sobre la base de verificación del código), nunca al 90 % citado.

Todos los 34 juicios quedan documentados caso por caso en la Tabla A4 del anexo I.
{: .text-justify}

Al mismo tiempo, el panel cuantifica una {% include gloss-term.html term="sombra de la muerte" def="Deterioro observable de un establecimiento varios años antes de su salida definitiva del registro, concepto introducido en economía industrial por Griliches y Regev (1995)." example="Un colegio que pierde matrícula más rápido que docentes muestra menos alumnos por profesor años antes de cerrar, sin que ello pruebe la causa del cierre." %} —concepto introducido por Griliches y Regev—[^griliches1995] que en 2014 no estaba descompuesta. Entre los establecimientos con siete años previos observables antes de salir (condicionamiento retrospectivo que excluye salidas tempranas), la razón alumnos por docente desciende de 17,95 a 12,22, frente a 20,31 entre los incumbentes. Entre 2004 y 2011 (59.808 observaciones municipales y subvencionadas), quienes salen ya operaban con 5,90 alumnos por docente menos en municipales y 6,23 menos en subvencionados, sumando una contracción adicional descriptiva —sin errores estándar— de 0,216 y 0,148 alumnos por docente al año, caída en parte mecánica cuando la matrícula baja antes que la planta docente.
{: .text-justify}

<figure class="align-center">
  <a class="image-popup" href="{{ '/assets/images/replica-tesis-establecimientos/sombra-de-la-muerte.webp' | relative_url }}" title="Figura 4 — La sombra de la muerte" aria-label="Abrir la Figura 4 ampliada">
    <img src="{{ '/assets/images/replica-tesis-establecimientos/sombra-de-la-muerte.webp' | relative_url }}" alt="Serie con intervalos de confianza de la razón alumnos por docente de establecimientos que salen: cae de 17,95 a 12,22 durante los siete años previos, frente a 20,31 entre incumbentes." loading="lazy" decoding="async">
  </a>
  <figcaption><strong>Figura 4</strong> — La “sombra de la muerte”: menos alumnos por docente durante los siete años anteriores a la salida. Patrón descriptivo retrospectivo condicionado a siete años previos, no estimación causal. Fuente: elaboración propia sobre los datos de la tesis (1992–2012).</figcaption>
</figure>

## Cucharada 3: qué sirve para extender la serie hasta 2026

Antes de sumar más de una década nueva, la auditoría separa qué resultados pasan con base común, qué tan útil es el modelo de alerta temprana y cómo distinguir cierres reales de simples bajas de código. El carrusel compara seis piezas recuperables cara a cara.
{: .text-justify}

{% include evidence-carousel.html %}

Los 34 juicios quedan cerrados con tercera fuente independiente verificada (23 por archivos productores originales, 9 por reejecución trazable y 2 por estándar externo). La revisión posterior completó el contraste de los cuadros y figuras más complejos sin forzar un veredicto favorable donde la evidencia no lo sostiene: la Figura 5 de la tesis quedó respaldada (6/6 barras y 40/40 puntos exactos), mientras que los Cuadros 5 y 8 y las Figuras 4, 10, 13, 17 y 18 de la tesis se resolvieron como errores editoriales, de especificación o de prosa parcial de 2014, conservando intacto el registro de límites de archivo (como que el archivo original de duración guarda probabilidades ajustadas y no los coeficientes).
{: .text-justify}

El modelo predictivo de la tesis (Cuadro 10) usa una {% include gloss-term.html term="tasa de riesgo (cloglog)" def="Modelo de duración en tiempo discreto (complementario log-log) que estima la probabilidad de salir del registro en un año dado, condicionado a haber seguido abierto el año anterior." example="Evita probabilidades negativas o mayores que uno cuando el evento anual es poco frecuente." %} sobre 30.484 observaciones colegio-año en 7.460 RBD y **237 salidas brutas de RBD** (no cierres efectivos confirmados). Al entrenarlo con 2007–2008 (12.495 filas, 86 salidas) con penalización *ridge* fija (parámetro igual a 1) y evaluarlo prospectivamente en 2009–2011 (17.989 filas, 151 salidas) manteniendo la especificación histórica de 2014, el balance entre {% include gloss-term.html term="AUC y valor predictivo positivo (VPP)" def="El AUC mide cuán bien un modelo ordena de mayor a menor riesgo (0,50 es azar y 1,00 orden perfecto). El VPP indica qué fracción de las alertas emitidas corresponde realmente a una salida." example="Con una tasa anual inferior a 1 %, un modelo con AUC de 0,85 igual puede emitir unas 26 falsas alarmas por cada salida acertada en el decil superior (VPP cercano a 3,7 %)." %} es decisivo. El modelo ordena bien el riesgo —AUC = 0,8517; el decil superior captura 43,7 % de las salidas (66 de 151) y el quintil 69,5 %, un factor de concentración (*lift*) de 4,4—, pero en ese decil superior marca unas 1.799 filas para acertar 66 (**VPP ≈ 3,7 %**, cerca de **26 falsas alarmas por acierto**), subestima el nivel (0,60 % predicho frente a 0,84 % observado) y mejora el puntaje de Brier apenas en 1,5 % (0,008196 frente a 0,008324 sin modelo). Además, al predecir salidas brutas de RBD, parte de esa capacidad de ordenamiento puede reflejar recodificaciones administrativas.
{: .text-justify}

Para superar el conteo bruto de 1992–2012 (2.069 salidas de RBD), el enlace longitudinal de estudiantes desde 2004 permitió formular la {% include gloss-term.html term="regla de cierres inferidos (RCID v1)" def="Protocolo de tres filtros anidados que depura salidas administrativas de RBD mediante trayectorias longitudinales de alumnos, descartando anexos, cambios de código y absorciones en bloque." example="Si casi todos los estudiantes de un colegio que desaparece aparecen juntos en un mismo receptor estable, la regla lo clasifica como absorción y no como cierre efectivo." %}, **definida en esta entrega y sujeta a validación empírica en la parte II**. Sobre 2005–2025, el nivel D0 suma 1.981 cierres permanentes con matrícula previa; D1 descuenta continuidades de directorio, anexos y reemplazos de RBD (1.807); y D2 retira además absorciones en bloque (al menos 70 % de los alumnos trasladados a un mismo receptor estable, entre escuelas con 10 o más alumnos basales y asignados, con IHH de destinos de al menos 5.000), dejando **1.678 cierres inferidos** con eventos censurados de 2025 (1.382 en 2005–2015 y 296 en 2016–2025) y **1.648** en versión estricta con año siguiente completo (1.382 y 266, descontando 30 eventos recientes aún censurados). Es una inferencia empírica auditable, no la certeza jurídica de un acta ministerial.
{: .text-justify}

## Cierre: de verificar a extender

La auditoría cierra los resultados de 2014 en tres grupos verificados con tercera fuente: 18 hallazgos respaldados, 15 errores o matices exclusivos de 2014 ya medidos y corregidos, y 1 escala compartida corregida, sin errores abiertos hoy ni juicios inconclusos.
{: .text-justify}

{: .table-caption}
**Tabla 2.** Qué uso público resiste y dónde termina la evidencia

| Resultado | Uso público razonable | Lo que no autoriza |
|---|---|---|
| Reasignación entre dependencias, 1992–2012 | Diagnóstico histórico del cambio sectorial | Atribuirlo causalmente a una reforma |
| Vulnerabilidad en el Gran Santiago (Cuadro 2 de la tesis) | Describir la brecha previa de vulnerabilidad entre colegios que salen e incumbentes | Generalizar a todo Chile ni atribuir efectos del cierre |
| SIMCE rezagado y matrícula (Cuadro 7 de la tesis) | Separar diferencias permanentes entre escuelas de cambios internos (CRE) | Interpretar la asociación entre escuelas como respuesta causal de la demanda |
| Razón alumnos/docente y tasa de riesgo *cloglog* | Candidato a priorizar monitoreo preventivo solo tras recalibración y auditoría distributiva; validado solo sobre salidas brutas de 2009–2011 (AUC = 0,8517; VPP ≈ 3,7 % en decil superior) | Usarlos como regla automática de cierre o inferir causalidad |
| IHH corregido | Describir concentración comunal en la escala canónica 0–10.000 | Inferir el efecto de la competencia sobre cierres o movilidad |
{: .table--compact .table--scroll}

### De describir la salida a evaluar la transición

Un panel administrativo describe flujos y señales de riesgo, pero agregar controles o más años **no construye el contrafactual que falta** (qué habría ocurrido sin la reforma o sin el cierre). Las entregas siguientes recorren tres rutas con condiciones explícitas:
{: .text-justify}

{: .table-caption}
**Tabla 3.** Rutas analíticas de la serie y condiciones mínimas

| Ruta | Pregunta y diseño | Condición mínima para interpretarla |
|---|---|---|
| **Alerta descriptiva/predictiva** | Modelar transiciones entre activo, vaciamiento, receso y cierre; evaluar fuera de muestra. | Validación temporal, calibración de probabilidades y auditoría distributiva; orienta monitoreo, no estima efectos. |
| **Reforma escalonada** | Evaluar cambios asociados a SLEP o al Sistema de Admisión Escolar (SAE) mediante diferencias en diferencias y estudio de eventos por cohortes. | Fechas verificadas, tendencias paralelas plausibles, ausencia de anticipación y control de interferencia entre redes. |
| **Consecuencias del cierre** | Seguir trayectorias individuales de progreso escolar, matrícula y educación superior con grupos comparables. | Regla auditable de cierre, soporte común suficiente y control de selección previa antes de hablar de daño causal. |
{: .table--compact .table--scroll}

En un mercado escolar donde unas escuelas cierran y otras abren, la llamada “destrucción creativa” promete renovar la oferta, pero la evidencia chilena advierte costos en repitencia, deserción y cohesión comunitaria.[^grau2018][^nunez2014] El problema público no es impedir todo cierre ni celebrar todo recambio, sino averiguar **quién absorbe el costo de la transición**.
{: .text-justify}

{% assign part_five_post = site.posts | where: 'ref', 'vaciamiento-escolar-reconversion-cuidados' | where: 'lang', 'es' | first %}Desde esta base 1992–2012 auditada, la serie avanza en cuatro entregas: la [parte II]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/' | relative_url }}) analiza el recambio de escuelas y redes territoriales entre 2015 y 2026 y somete a prueba empírica RCID v1; la [parte III]({{ '/datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/' | relative_url }}) sigue las trayectorias escolares de los estudiantes desplazados desde 2005; la [parte IV]({{ '/datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/' | relative_url }}) evalúa su transición a la educación superior; y {% if part_five_post %}la [parte V]({{ part_five_post.url | relative_url }}){% else %}la parte V (próximamente){% endif %} mapea el vaciamiento escolar y la reconversión pública hacia cuidados.
{: .text-justify}

Un RBD puede desaparecer del directorio oficial. **La trayectoria de un estudiante no se reinicia cuando eso ocurre.**
{: .text-justify}

*Nota de revisión (2026-12-13):* edición revisada con el cierre integral de los 34 juicios documentado en el [anexo metodológico I]({{ '/datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/anexo-metodologico/' | relative_url }}); los microdatos individuales del Ministerio de Educación tienen acceso restringido (los resúmenes agregados auditados se publican en este sitio) y el episodio de podcast refleja la edición del 2026-10-17.
{: .text-justify}

---

## Referencias

[^tesis]: Labra Olivares, Cristián A. *Patrones de entrada y salida de establecimientos educacionales en Chile (1992-2012)*, tesis de magíster, Universidad de Chile, 2014. Profesor guía: Daniel Hojman T.

[^fn3]: En la salida de Stata del Cuadro 6, los parámetros impresos corresponden a logaritmos de desviaciones estándar: la varianza entre comunas (intercepto aleatorio) es 265,6 —esto es, $$e^{2 \times 2{,}791}$$— y la varianza residual es 2.079,7 —esto es, $$e^{2 \times 3{,}82}$$—, que quedaron sin exponenciar y cruzadas en la tabla RTF original de 2014. Al derivar 2.079,7 de un logaritmo redondeado a dos decimales (3,82 ± 0,005), la cifra efectiva ronda 2.080.

[^grau2018]: Grau, Nicolás; Hojman, Daniel; Labra, Cristián; Mizala, Alejandra. [Destructive Creation: School Turnover and Educational Attainment]({{ '/assets/docs/doc_trabajo_destruccion_labra_mizala_hojman_grau.pdf' | relative_url }}), documento de trabajo SDT 396, Departamento de Economía, Universidad de Chile, 2014; Grau, Nicolás; Hojman, Daniel; Mizala, Alejandra. [School closure and educational attainment: Evidence from a market-based system](http://www.econ.uchile.cl/uploads/publicacion/b5a96b0864935586496a4959e10220c588993d2b.pdf), *Economics of Education Review* 65, 1–17, 2018. [DOI](https://doi.org/10.1016/j.econedurev.2018.05.003) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closure+and+educational+attainment%3A+Evidence+from+a+market-based+system&doi=10.1016%2Fj.econedurev.2018.05.003)

[^paredes2018]: Paredes, Ricardo D.; Fresard, Matías. Voucher y cierre de escuelas en Chile, *Estudios Públicos* 151, 7–27, 2018.

[^nunez2014]: Núñez, Carmen Gloria; Solís, Camila; Soto, Rodrigo. [¿Qué sucede en las comunidades cuando se cierra la escuela rural?](https://revistas.javeriana.edu.co/index.php/revPsycho/article/download/3602/8527), *Universitas Psychologica* 13(2), 615–625, 2014. [DOI](https://doi.org/10.11144/Javeriana.UPSY13-2.qscc) · [Scholar](https://scholar.google.com/scholar_lookup?title=%C2%BFQu%C3%A9+sucede+en+las+comunidades+cuando+se+cierra+la+escuela+rural%3F+Un+An%C3%A1lisis+Psicosocial+de+la+Pol%C3%ADtica+de+Cierre+de+las+Escuelas+Rurales+en+Chile&doi=10.11144%2FJaveriana.UPSY13-2.qscc)

[^regimenes]: Biblioteca del Congreso Nacional de Chile. [Historia del Decreto Ley N.º 3.063](https://www.bcn.cl/historiadelaley/historia-de-la-ley/vista-expandida/8363/); [Ley N.º 19.247](https://www.bcn.cl/leychile/navegar?idNorma=127911); [Ley N.º 20.248](https://www.bcn.cl/leychile/navegar?idNorma=269001); [Ley N.º 20.845](https://www.bcn.cl/leychile/Navegar?idNorma=1078172&idParte=9605200&idVersion=2222-02-02); [Ley N.º 21.040](https://www.bcn.cl/leychile/Navegar?idNorma=1111237&idParte=9853075).

[^christensen2018]: Christensen, Garret; Miguel, Edward. [Transparency, Reproducibility, and the Credibility of Economics Research](https://doi.org/10.1257/jel.20171350), *Journal of Economic Literature* 56(3), 920–980, 2018. [Scholar](https://scholar.google.com/scholar_lookup?title=Transparency%2C+Reproducibility%2C+and+the+Credibility+of+Economics+Research&doi=10.1257%2Fjel.20171350)

[^clemens2015]: Clemens, Michael A. [The Meaning of Failed Replications: A Review and Proposal](https://doi.org/10.1111/joes.12139), *Journal of Economic Surveys* 31(1), 326–342, 2017 (en línea en 2015). [Scholar](https://scholar.google.com/scholar_lookup?title=THE+MEANING+OF+FAILED+REPLICATIONS%3A+A+REVIEW+AND+PROPOSAL&doi=10.1111%2Fjoes.12139)

[^herndon2013]: Herndon, Thomas; Ash, Michael; Pollin, Robert. [Does high public debt consistently stifle economic growth?](https://doi.org/10.1093/cje/bet075), *Cambridge Journal of Economics* 38(2), 257–279, 2014 (en línea en 2013). [Scholar](https://scholar.google.com/scholar_lookup?title=Does+high+public+debt+consistently+stifle+economic+growth%3F+A+critique+of+Reinhart+and+Rogoff&doi=10.1093%2Fcje%2Fbet075)

[^hamermesh2007]: Hamermesh, Daniel S. [Viewpoint: Replication in economics](https://doi.org/10.1111/j.1365-2966.2007.00428.x), *Canadian Journal of Economics* 40(3), 715–733, 2007. [Scholar](https://scholar.google.com/scholar_lookup?title=Viewpoint%3A+Replication+in+economics&doi=10.1111%2Fj.1365-2966.2007.00428.x)

[^mundlak1978]: Mundlak, Yair. [On the Pooling of Time Series and Cross Section Data](https://doi.org/10.2307/1913646), *Econometrica* 46(1), 69–85, 1978. [Scholar](https://scholar.google.com/scholar_lookup?title=On+the+Pooling+of+Time+Series+and+Cross+Section+Data&doi=10.2307%2F1913646)

[^chamberlain1982]: Chamberlain, Gary. [Multivariate Regression Models for Panel Data](https://doi.org/10.1016/0304-4076(82)90094-X), *Journal of Econometrics* 18(1), 5–46, 1982. [Scholar](https://scholar.google.com/scholar_lookup?title=Multivariate+regression+models+for+panel+data&doi=10.1016%2F0304-4076%2882%2990094-X)

[^dojftc]: U.S. Department of Justice; Federal Trade Commission. *Horizontal Merger Guidelines*, 2010 (umbral de alta concentración en IHH = 2.500), y *Merger Guidelines*, 2023 (umbral actualizado en IHH = 1.800).

[^griliches1995]: Griliches, Zvi; Regev, Haim. [Firm productivity in Israeli industry 1979–1988](https://doi.org/10.1016/0304-4076(94)01601-U), *Journal of Econometrics* 65(1), 175–203, 1995. [Scholar](https://scholar.google.com/scholar_lookup?title=Firm+productivity+in+Israeli+industry+1979%E2%80%931988&doi=10.1016%2F0304-4076%2894%2901601-U)
