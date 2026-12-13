---
layout: single
classes:
  - post-editorial-hero-v2
title: "Fronteras en 3 cucharadas: ¿cómo se ve Chile al borrar comunas y regiones?"
subtitle: "El valor público del SIVUST (disponible en BIDAT) y qué pasa al cuestionar la mirada comunal: 19 series oficiales, particiones de Voronoi, efecto escala MAUP y agenda aplicada en 7 dimensiones sobre 6.862 Unidades Vecinales"
date: 2026-12-13 10:00:00 -0300
last_modified_at: 2026-12-13 10:15:00 -0300
categories: [datos, politica-publica, territorio]
tags: [chile, datos-publicos, sivust, igvust, bidat, division-territorial, maup, voronoi, censo-2024]
description: "Difundo las 19 series oficiales del SIVUST (disponibles públicamente en BIDAT), examino hasta dónde comunas y regiones cortan los clústeres de vulnerabilidad y propongo usos concretos en 7 dimensiones para política pública, investigación e inversión."
excerpt: "Con las 19 series del SIVUST disponibles públicamente en BIDAT, Chile suma una fuente poco común de datos subcomunales mensuales. Al abrir sus 6.862 unidades vecinales, aparecen quiebres tanto en los límites como dentro de cada comuna, junto con usos concretos en 7 dimensiones."
author: clabra
author_profile: true
comments: true
published: true
data_provenance: official
lang: es
ref: fronteras-chile
permalink: /fronteras-chile/
toc: true
toc_sticky: true
math: false
visual_id: fronteras-chile
visual_ref: fronteras-chile
entorno: "Python (scipy, shapely, geopandas, networkx, scikit-learn, pyogrio), R (r-geo: sf, arrow), DuckDB, QGIS 4.4 (cli-anything-qgis + PyQGIS), Blender 5.3.1 (Cycles), ECharts y cartografía INE/BIDAT/SII/SUBDERE/OSM; análisis descriptivo reproducible con réplica cruzada"
repo: null
en_abstract: >
  On 10 December 2026, Chile's Ministry of Social Development and Family released all 19
  official SIVUST series (18 indicators: 16 sub-municipal and 2 communal, plus composite IGVUST)
  and 57 quintile columns across 6,862 Neighborhood Units via the BIDAT portal, a notable
  monthly release compared with multi-year benchmarks like England's IoD/IMD (Lower-layer Super
  Output Areas), US ADI and CDC SVI, or Australia's SEIFA. Opening all 19 series shows a mixed territorial picture:
  communal borders do concentrate multivariate breaks above the 20% border base rate (2.62x in
  18D; 1.86x in UV-16) and outperform random zonings at K=346, yet 47.5% (62.7% in UV-16) of
  breaks occur inside communes, isolating UV-native indicators cuts the controlled scalar jump by
  82.7%, and the 7D structure supports concrete public-policy, research, and local
  investment uses.
ai_disclosure:
  level: some_ai
  components:
    text: assisted
    hero: human
  detail: "Asistencia multiagente de IA (Gemini, Codex, Claude y réplicas independientes en Python y R) en código, econometría espacial, cartografía QGIS 4.4, escena 3D determinista en Blender 5.3.1 (sin píxeles generados por IA) y auditoría crítica; diseño metodológico, verificación factual e interpretación bajo responsabilidad del autor."
header:
  overlay_image: /assets/images/heroes-v2/fronteras-chile/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/fronteras-chile/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.14) 74%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser: /assets/images/heroes-v2/fronteras-chile/teaser-1280x720.webp
  teaser_mobile: /assets/images/heroes-v2/fronteras-chile/teaser-mobile-640x360.webp
  og_image: /assets/images/heroes-v2/fronteras-chile/og-1200x630.webp
  og_image_alt: "Relieve tridimensional determinista del núcleo urbano del Gran Santiago renderizado en Blender 5.3.1 Cycles sobre un fondo azul noche: 1.063 Unidades Vecinales extruidas según su vulnerabilidad IGVUST oficial noviembre 2026 bajo muros translúcidos celestes que trazan los límites comunales vigentes de la División Político-Administrativa (DPA)."
distribution:
  social: true
  republish: []
---

<style>
  :root {
    --fc-surface: #fffaf0;
    --fc-surface-sub: #f4efe4;
    --fc-ink: #26354c;
    --fc-muted: #526176;
    --fc-border: rgba(38, 53, 76, 0.16);
    --fc-teal: #176b7b;
    --fc-accent: #1d4e89;
    --fc-bubble-bg: #f1f7f8;
  }
  html[data-theme="dark"],
  html[data-theme="academic-night"],
  body.dark-theme {
    --fc-surface: #20242c;
    --fc-surface-sub: #161920;
    --fc-ink: #f2f5f8;
    --fc-muted: #b5beca;
    --fc-border: rgba(242, 245, 248, 0.14);
    --fc-teal: #64d8e9;
    --fc-accent: #7cc4fa;
    --fc-bubble-bg: #1b242c;
  }
  .page__content > p,
  .page__content > ul > li,
  .page__content > ol > li {
    text-align: justify;
    hyphens: auto;
  }
  .page__content .fc-spoiler {
    margin: 1.25rem 0 1.45rem;
    padding: 1rem 1.15rem;
    border-radius: 10px;
    background: var(--fc-surface);
    border: 1px solid var(--fc-border);
    border-left: 4px solid var(--fc-teal);
    text-align: left;
  }
  .page__content .fc-spoiler p {
    margin: 0 0 0.65rem;
    text-align: left;
  }
  .page__content .fc-spoiler ol {
    margin: 0.45rem 0 0;
    padding-left: 1.25rem;
  }
  .page__content .fc-spoiler li {
    margin-bottom: 0.4rem;
    text-align: left;
  }
  .page__content .fc-spoiler li:last-child {
    margin-bottom: 0;
  }
  .page__content .fc-spoiler-title {
    margin: 0 0 0.5rem;
    font-size: 0.9rem;
    font-weight: 700;
    letter-spacing: 0.02em;
    text-transform: uppercase;
    color: var(--fc-teal);
  }
  .page__content .fc-table-caption {
    margin: 1.25rem 0 0.4rem;
    font-size: 0.9rem;
    line-height: 1.45;
    color: var(--fc-muted);
    text-align: left;
  }
  .page__content .fc-gloss {
    display: inline;
  }
  .page__content .fc-term {
    appearance: none;
    -webkit-appearance: none;
    background: none;
    border: 0;
    border-bottom: 1.5px dotted var(--fc-teal);
    padding: 0 0.06rem;
    margin: 0;
    font: inherit;
    font-weight: 600;
    color: inherit;
    cursor: pointer;
    display: inline;
    line-height: inherit;
    border-radius: 2px;
    transition: background-color 120ms ease, color 120ms ease;
  }
  .page__content .fc-term::after {
    content: " ⓘ";
    font-size: 0.72em;
    font-weight: 600;
    color: var(--fc-teal);
    vertical-align: super;
    opacity: 0.9;
  }
  .page__content .fc-term:hover,
  .page__content .fc-term:focus-visible,
  .page__content .fc-gloss.is-open .fc-term {
    background: var(--fc-bubble-bg);
    color: var(--fc-teal);
    outline: 2px solid transparent;
  }
  .page__content .fc-term:focus-visible {
    outline: 2px solid var(--fc-teal);
    outline-offset: 2px;
  }
  .page__content .fc-bubble {
    display: none;
  }
  .page__content .fc-gloss.is-open .fc-bubble {
    display: block;
    margin: 0.5rem 0 0.7rem;
    padding: 0.65rem 0.9rem;
    border-radius: 8px;
    background: var(--fc-bubble-bg);
    border: 1px solid var(--fc-border);
    border-left: 3.5px solid var(--fc-teal);
    color: var(--fc-ink);
    font-size: 0.89rem;
    font-weight: 400;
    line-height: 1.5;
    text-align: left;
    hyphens: none;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.07);
  }
  .page__content .fc-gloss-hint {
    margin: 0.4rem 0 1.1rem;
    font-size: 0.84rem;
    color: var(--fc-muted);
    text-align: left;
  }
  .page__content figure.fronteras-figure {
    width: 100%;
    box-sizing: border-box;
    margin: 1.4rem 0 1.65rem;
    padding: 0.75rem;
    border-radius: 10px;
    background: var(--fc-surface);
    border: 1px solid var(--fc-border);
    transition: border-color 140ms ease;
  }
  .page__content figure.fronteras-figure:hover {
    border-color: var(--fc-teal);
  }
  .page__content figure.fronteras-figure figcaption {
    margin-top: 0.65rem;
    font-size: 0.88rem;
    line-height: 1.45;
    color: var(--fc-muted);
    text-align: left;
  }
  .page__content figure.fronteras-figure .figure-source,
  .page__content figure.fronteras-figure .figure-data {
    display: inline-block;
    margin-right: 0.5rem;
    font-size: 0.82rem;
  }
  .page__content .fc-explorer-callout {
    margin: 1.35rem 0 1.5rem;
    padding: 0.95rem 1.1rem;
    border-radius: 10px;
    background: var(--fc-surface-sub);
    border: 1px solid var(--fc-border);
    border-left: 4px solid var(--fc-accent);
    text-align: left;
  }
  .page__content .fc-explorer-callout p {
    margin: 0;
    text-align: left;
  }
  @media print {
    .page__content .fc-term {
      border-bottom: 0;
      font-weight: inherit;
    }
    .page__content .fc-term::after,
    .page__content .fc-bubble,
    .page__content .fc-gloss-hint {
      display: none !important;
    }
  }
</style>

<!-- CLAIM: FC-01 -->
El 10 de diciembre de 2026 se publicó un insumo poco común en los datos públicos de Chile: la Subsecretaría de Evaluación Social del Ministerio de Desarrollo Social y Familia (MDSF) liberó la base completa del **Sistema de Indicadores de Vulnerabilidad Socioterritorial (SIVUST)**, corte noviembre de 2026, disponible en el portal [Banco Integrado de Datos (BIDAT)](https://bidat.gob.cl/) ([Bases de datos: Noviembre 2026](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/bases-de-datos-noviembre-2026)). Cualquier municipalidad, gobierno regional, periodista, investigador o vecino puede descargar gratis, en Excel, CSV y con diccionario oficial en PDF, las **19 series territoriales**: 18 indicadores en 7 dimensiones más el Índice Global de Vulnerabilidad Socioterritorial (IGVUST), expresados de 0 a 100 en la documentación oficial (donde un valor mayor marca más vulnerabilidad relativa). El paquete entrega además <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de 57 columnas de quintiles">57 columnas de quintiles</button><span class="fc-bubble" role="note">Clasificaciones publicadas para las 19 series en tres escalas: nacional, regional y comunal (19 × 3 = 57), ordenadas con el quintil 1 como mayor vulnerabilidad y el quintil 5 como menor vulnerabilidad. Por empates o pocas UV los tramos pueden quedar desiguales o vacíos, y el código 0 indica ausencia de variación dentro de la comuna (como en FCM y AVPP).</span></span> para las 6.862 <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de Unidades Vecinales (UV)">Unidades Vecinales (UV)</button><span class="fc-bubble" role="note">Subdivisión territorial oficial dentro de cada comuna (por ejemplo, barrios en zonas urbanas o sectores y localidades en zonas rurales). El SIVUST de noviembre 2026 cubre 6.862 UV con población asignada en el RSH.</span></span> con población asignada en el <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de Registro Social de Hogares (RSH)">Registro Social de Hogares (RSH)</button><span class="fc-bubble" role="note">Registro administrativo autoinscrito del MDSF: suma 17.102.717 personas en las tablas comunales y regionales de noviembre 2026, de las cuales 16.126.873 tienen asignación a una UV (cerca del 87 % del Censo 2024; 975.844 personas quedan sin UV asignada y los estratos de mayores ingresos están menos representados que en un censo universal).</span></span> (16.126.873 personas en UV, dentro de un total comunal de 17.102.717; Antártica no registra población RSH).

Para poner el SIVUST en perspectiva, sirve compararlo con otros referentes internacionales de medición a pequeña escala (no como equivalentes metodológicos idénticos, sino como contraste de granularidad y frecuencia). En Inglaterra, el referente clásico son los *English Indices of Deprivation* (IoD, cuyo índice compuesto es el IMD), pioneros en medir privación múltiple en 7 dominios sobre 33.755 <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de LSOA">LSOA</button><span class="fc-bubble" role="note">Lower-layer Super Output Area: unidad estadística pequeña de Inglaterra que agrupa en promedio a cerca de 1.670 habitantes (Censo 2021) para medir privación múltiple a escala sublocal.</span></span> de unos 1.670 habitantes promedio (Noble et al. 2006; MHCLG 2025). Pese a su profundidad (55 indicadores en la edición 2025), el IoD inglés se actualiza cada **4 a 6 años** (2015, 2019 y octubre de 2025). En Estados Unidos, el *Area Deprivation Index* (ADI) del *Neighborhood Atlas* (Kind y Buckingham 2018; 17 indicadores por *census block group* o grupo de manzanas censales) y el *Social Vulnerability Index* (SVI) de los Centros para el Control y la Prevención de Enfermedades (CDC/ATSDR 2024; 16 variables en su edición vigente, 15 en el diseño original de Flanagan et al. 2011, por *census tract* o sector censal) descansan en promedios móviles de cinco años de la *American Community Survey*, con entregas bienales en el SVI.

En Oceanía y América Latina la brecha de frecuencia es aún mayor. Los *Socio-Economic Indexes for Areas* (SEIFA) de la Oficina Australiana de Estadística (ABS 2023) llegan a áreas estadísticas muy finas (SA1, de 200 a 800 personas), pero solo **cada cinco años** junto al censo (agregando hacia municipios mediante promedios ponderados). En Sudamérica, iniciativas como el *Índice Brasileiro de Privação* (IBP / BrazDep; Allik et al. 2020) nacieron con tres variables del Censo 2010 y recién incorporaron datos del Censo 2022 en 2026. Hay una diferencia de origen: IoD, ADI, SVI y SEIFA se basan en población censal universal, mientras el SIVUST se apoya en el RSH (registro autoinscrito que cubre cerca de 87 % del Censo 2024 en UV). Aun con esa diferencia, el SIVUST destaca por reunir **granularidad subcomunal** (6.862 UV), **18 indicadores abiertos más 57 columnas de quintiles** y **entregas mensuales** que integran registros administrativos de distinta periodicidad.

Escribí esta primera entrega para **difundir el SIVUST** y animar a más equipos técnicos, investigadores y personas interesadas a descargar y usar sus tablas desde BIDAT. Al mismo tiempo, examino una pregunta de fondo: **¿hasta qué punto las fronteras de una comuna o una región cortan realmente los clústeres de vulnerabilidad?** Al abrir las 19 series aparece un mapa más complejo de lo que sugiere cualquier ranking municipal, y sensible a cómo se agrupe el territorio: el clásico <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de MAUP">MAUP</button><span class="fc-bubble" role="note">Problema de la Unidad Espacial Modificable: fenómeno por el cual un promedio, correlación o ranking cambia según cómo se dibujen las fronteras o el tamaño de las zonas. Ejemplo: con exactamente las mismas casas, agruparlas por comuna o por una grilla de hexágonos puede cambiar quién lidera el ranking sin que cambie la vida de ninguna familia.</span></span> (Fotheringham y Wong 1991; Horner y Murray 2002; Wong 2009).

<p class="fc-gloss-hint"><em>Nota de lectura:</em> al tocar o hacer clic en cualquier término subrayado con <strong>ⓘ</strong> se abre su definición en lenguaje simple (con un ejemplo cotidiano en los conceptos más técnicos).</p>

<div class="fc-spoiler">
  <div class="fc-spoiler-title">Qué va a descubrir en estas 3 cucharadas (y por dónde partir)</div>
  <p><strong>Chile ya cuenta con datos abiertos mensuales de vulnerabilidad para 6.862 Unidades Vecinales en BIDAT. Al dejar atrás el ranking municipal único, las fronteras muestran dos caras: en algunas calles marcan quiebres profundos, pero casi la mitad de las mayores brechas vive dentro de cada comuna.</strong></p>
  <ol>
    <li><strong><a href="#cucharada-1">Cucharada 1 (Abrir el índice de 18 piezas):</a></strong> ¿Por qué el puntaje global exagera el salto al cruzar de comuna? Dos datos que solo se miden a nivel municipal (FCM y AVPP) explican casi 30 % de la variación del índice. Al retirarlos, el salto promedio en la frontera cae 82,7 %, pero las 16 carencias barriales siguen mostrando contrastes reales tanto al cruzar límites (1,86 veces el azar) como dentro de cada comuna (62,7 % de los mayores quiebres).</li>
    <li><strong><a href="#cucharada-2">Cucharada 2 (Borrar comunas y regiones del mapa):</a></strong> ¿Qué pasa al enfrentar el mapa oficial contra recortes geométricos ciegos y mapas armados con datos? Las comunas sí ordenan el país mejor que el azar y coinciden con fracturas calle a calle como La Florida frente a La Pintana o La Serena frente a Coquimbo; en cambio, las 16 regiones no se distinguen de bloques aleatorios en el puntaje global y cambiar de escala mueve hasta 35 puntos los pesos del propio índice.</li>
    <li><strong><a href="#cucharada-3">Cucharada 3 (Cómo aprovechar estos datos hoy):</a></strong> Si el camino no es redibujar comunas por ley, ¿qué gana el país con esta base? Una guía directa para pasar del promedio comunal a decisiones locales en 7 dimensiones: evaluación de políticas, geografía aplicada, gestión urbana e inversión pública y privada con pertinencia territorial.</li>
  </ol>
</div>

Todos los resultados son **estrictamente descriptivos** (no estiman efectos causales ni proponen redibujar el mapa municipal), en línea con la literatura chilena sobre mercados laborales (Casado-Díaz, Martínez-Bernabéu y Rowe 2017), territorios urbano-rurales (Berdegué et al. 2015) y segregación residencial (Sabatini, Cáceres y Cerda 2001).

## Cucharada 1: por qué abrir los 18 indicadores cambia lo que muestra cada frontera {#cucharada-1}

El SIVUST ([Resolución Exenta N.º 41 de 2026](https://www.bcn.cl/leychile/navegar?idNorma=1225980), corte noviembre de 2026) resume **18 indicadores** en **7 dimensiones** (Ingresos, Trabajo y Pensiones, Salud y Dependencia, Educación, Vivienda, Accesibilidad y Seguridad) mediante un <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de Análisis Factorial Exploratorio (AFE)">Análisis Factorial Exploratorio (AFE)</button><span class="fc-bubble" role="note">Técnica estadística que resume varios indicadores en un puntaje único dando más peso a los que más covarían con el factor común. Ejemplo: si menores ingresos, menos empleo registrado y falta de pensión coinciden casi siempre en las mismas UV, el AFE les asigna mayor peso en la nota final.</span></span> de un factor. Su construcción es completamente pública y auditable: el MDSF documenta sus ponderadores y libera las 18 series por separado en BIDAT.

Un detalle del diseño oficial pesa mucho al leer mapas territoriales. Por disponibilidad estadística y presupuestaria, dos indicadores se calculan a escala comunal y se asignan idénticos a todas las UV de cada comuna: la <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de participación del Fondo Común Municipal (FCM)">participación del Fondo Común Municipal (FCM)</button><span class="fc-bubble" role="note">Indicador de dependencia fiscal (incluido en la dimensión Ingresos) que mide qué proporción del ingreso municipal total proviene del FCM; por ser un dato presupuestario del municipio, se mide a escala comunal y no por UV.</span></span>, incluida en Ingresos (9,0 % de peso nominal), y los <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de Años Potenciales de Vida Perdidos (AVPP)">Años Potenciales de Vida Perdidos (AVPP)</button><span class="fc-bubble" role="note">Indicador de mortalidad prematura (incluido en la dimensión Salud y Dependencia) que se calcula a escala comunal porque en UV pequeñas las defunciones anuales son demasiado escasas para estimar tasas estables.</span></span>, incluidos en Salud y Dependencia (4,6 %) (Informe Metodológico del SIVUST, p. 86, Nota 54). Como no varían dentro de una comuna, el 100 % de su variación ocurre justo al cruzar un borde municipal.

<figure class="fronteras-figure" id="fig1-blackbox">
  <a class="image-popup post3-theme-link" href="/assets/images/fronteras-chile/sivust19-blackbox-weights-es.svg" data-light-href="/assets/images/fronteras-chile/sivust19-blackbox-weights-es.svg" data-dark-href="/assets/images/fronteras-chile/sivust19-blackbox-weights-es-dark.svg" title="Figura 1: Anatomía del IGVUST en 19 series oficiales" aria-label="Abrir la Figura 1 ampliada">
    <img class="post3-theme-image" src="/assets/images/fronteras-chile/sivust19-blackbox-weights-es.svg" data-light-src="/assets/images/fronteras-chile/sivust19-blackbox-weights-es.svg" data-dark-src="/assets/images/fronteras-chile/sivust19-blackbox-weights-es-dark.svg" width="1260" height="680" loading="eager" decoding="async" alt="Gráfico de dos paneles sobre la anatomía del IGVUST: a la izquierda, peso nominal AFE versus aporte al puntaje medio y aporte a la varianza de Shorrocks en las 7 dimensiones; a la derecha, caída del salto fronterizo comunal al pasar de 18 indicadores completos a los 16 indicadores subcomunales sin FCM ni AVPP.">
  </a>
  <figcaption><strong>Figura 1.</strong> Peso nominal AFE frente al aporte real al puntaje y a la varianza de Shorrocks por dimensión (izquierda), junto al salto fronterizo comunal controlado sobre 18.717 bordes contiguos con y sin FCM y AVPP (derecha). Clic en la imagen para ampliar. <span class="figure-source">Datos: SIVUST nov. 2026 vía BIDAT (6.862 UV válidas).</span> <span class="figure-data"><a href="/assets/data/fronteras-chile/fig1_blackbox_7d.csv" download>Descargar datos (CSV)</a></span></figcaption>
</figure>

<!-- CLAIM: FC-02 -->
Al aplicar la <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de descomposición de Shorrocks">descomposición de Shorrocks</button><span class="fc-bubble" role="note">Método exacto para repartir el 100 % de la varianza de un índice entre sus componentes, considerando peso, dispersión y correlación lineal compartida. Ejemplo: si una prueba vale solo 15 % de la nota, pero todos sacan notas parecidas en el resto, ese 15 % explica casi toda la diferencia entre estudiantes.</span></span> sin ponderación poblacional sobre las 6.862 UV válidas (Shorrocks 1982; Figura 1 y Tabla 1), aparece cuánto aporta cada pieza a las diferencias del índice. En conjunto, FCM (en Ingresos) y AVPP (en Salud y Dependencia) concentran 20,3 % del puntaje medio y **28,7 % de toda la varianza del IGVUST**, más del doble de su peso nominal. Por su parte, dimensiones típicamente urbanas como Seguridad (-5,4 %), Educación (-3,8 %) y Vivienda (-1,3 %) registran aportes negativos: amortiguan parte de la brecha global porque suelen subir en UV urbanas cuyo puntaje general (dominado por ingresos, empleo y acceso rural) es más bajo.

<p class="fc-table-caption"><strong>Tabla 1.</strong> Peso nominal oficial (AFE), aporte al puntaje medio y participación en la varianza de Shorrocks en las 7 dimensiones del SIVUST sobre 6.862 UV válidas (FCM se aloja en Ingresos y AVPP en Salud y Dependencia).</p>

| Dimensión SIVUST | Peso nominal AFE | Aporte al puntaje | Varianza (Shorrocks) |
|---|---:|---:|---:|
| Ingresos | 19,5 % | 40,6 % | 46,0 % |
| Trabajo y Pensiones | 29,1 % | 33,1 % | 41,6 % |
| Accesibilidad | 11,3 % | 3,7 % | 16,9 % |
| Salud y Dependencia | 14,4 % | 10,9 % | 6,0 % |
| Vivienda | 6,5 % | 1,5 % | -1,3 % |
| Educación | 12,1 % | 7,4 % | -3,8 % |
| Seguridad | 7,2 % | 2,7 % | -5,4 % |
{: .table--compact .table--scroll}

<!-- CLAIM: FC-03 -->
Para cuantificar qué ocurre al cruzar un límite municipal, comparé el **contraste absoluto** de puntajes en las 18.717 parejas de UV contiguas del país (que comparten borde terrestre), controlando por distancia entre centroides, diferencia de urbanidad, logaritmo de la población RSH y macrozona. Con los 18 indicadores completos (IGVUST-18), cruzar un límite comunal añade **0,74 puntos** en escala 0 a 100 sobre el contraste típico dentro de una comuna (intervalo al 95 % entre 0,50 y 0,97). Al aislar los **16 indicadores medidos a escala de UV (IGVUST-UV16)** para observar solo las carencias subcomunales (como complemento del índice completo), ese salto escalar baja a **0,13 puntos** (intervalo al 95 % de -0,07 a 0,32, *p* = 0,195): una reducción puntual de **82,7 %** respecto de los 0,74 puntos del índice completo, frente a 12,41 puntos en FCM y AVPP solos.

<!-- CLAIM: FC-04 -->
Sin embargo, el puntaje escalar UV-16 muestra solo una parte del cuadro. Al evaluar el **salto multivariado** acumulado sobre los mismos 16 indicadores subcomunales (sin que signos opuestos se anulen), cruzar una comuna sigue añadiendo **+0,64 puntos** (intervalo entre 0,37 y 0,92, *p* < 0,0001), y 6 de las 7 dimensiones muestran saltos significativos. En parte, el salto nulo en el promedio UV-16 aparece porque indicadores de signo contrario (en particular Accesibilidad) se compensan al promediarlos.

Al abrir los 18 indicadores uno por uno con el <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de ajuste Benjamini-Hochberg (q)">ajuste Benjamini-Hochberg (q)</button><span class="fc-bubble" role="note">Corrección estadística (Benjamini y Hochberg 1995) que controla la tasa esperada de falsos descubrimientos (valor q) cuando se prueban muchos indicadores a la vez.</span></span> (Figura 2), cada dimensión muestra su propia permeabilidad. Los mayores saltos pertenecen mecánicamente a Participación del Fondo Común Municipal (17,29 puntos) y Años Potenciales de Vida Perdidos (AVPP, 5,94). Entre los 16 indicadores subcomunales, 12 superan el umbral ajustado (*q* < 0,05): 10 positivos y 2 negativos en accesibilidad, Distancia a salud primaria (-1,49 puntos) y Distancia a educación básica (-1,42), inversión que aparece tras controlar linealmente por distancia y urbanidad (en bruto ambos saltos son positivos: +4,3 y +4,1 puntos). Los 4 restantes no muestran saltos significativos (*q* ≥ 0,05): Rezago escolar (0,15), Carencia en agua potable (-0,39), No matriculados (0,42) y Allegamiento (0,43). En fronteras regionales, 9 de 18 contrastes son significativos (7 positivos y 2 negativos: Carencia en agua potable con -2,79 y Delitos con -3,16).

<figure class="fronteras-figure" id="fig2-permeability" data-fronteras-chart="fig2-permeability" data-chart-data="/assets/data/fronteras-chile/sivust19_interactive.json">
  <div class="fc-mount"></div>
  <div data-fronteras-fallback>
    <a class="image-popup post3-theme-link" href="/assets/images/fronteras-chile/sivust19-border-permeability-es.svg" data-light-href="/assets/images/fronteras-chile/sivust19-border-permeability-es.svg" data-dark-href="/assets/images/fronteras-chile/sivust19-border-permeability-es-dark.svg" title="Figura 2: Permeabilidad fronteriza de los 18 indicadores del SIVUST" aria-label="Abrir la Figura 2 ampliada">
      <img class="post3-theme-image" src="/assets/images/fronteras-chile/sivust19-border-permeability-es.svg" data-light-src="/assets/images/fronteras-chile/sivust19-border-permeability-es.svg" data-dark-src="/assets/images/fronteras-chile/sivust19-border-permeability-es-dark.svg" width="1240" height="740" loading="lazy" decoding="async" alt="Gráfico forest plot del salto fronterizo comunal controlado para los 18 indicadores del SIVUST ordenados de menor a mayor, diferenciando los 2 indicadores comunales de los 10 indicadores RSH a escala UV y los 6 de entorno físico, con intervalos de confianza al 95 % y significancia ajustada.">
    </a>
  </div>
  <figcaption><strong>Figura 2.</strong> Permeabilidad interactiva de los 18 indicadores sobre 18.717 bordes contiguos (permite alternar frontera comunal y regional, filtrar indicadores e inspeccionar intervalos al 95 %). <span class="figure-data"><a href="/assets/data/fronteras-chile/fig2_permeability_18ind.csv" download>Descargar datos (CSV)</a></span></figcaption>
</figure>

<!-- CLAIM: FC-05 -->
El mismo equilibrio aparece al buscar los mayores quiebres del país mediante <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de Wombling">Wombling</button><span class="fc-bubble" role="note">Técnica espacial que detecta quiebres abruptos buscando los mayores saltos entre UV vecinas, sin usar los límites políticos como guía. Ejemplo: en vez de asumir que el cambio ocurre en el borde municipal, marca qué bordes compartidos entre UV contiguas presentan los saltos más bruscos.</span></span> multidimensional (Womble 1951; el 10 % de bordes con mayor suma ponderada de diferencias absolutas). Aquí importa mirar la **tasa base**: el **80,0 %** de todos los bordes contiguos (14.967 de 18.717) está dentro de comunas y solo el **20,0 %** cruza un límite comunal. En consecuencia, los bordes comunales **sí concentran quiebres extremos muy por sobre el azar** (**2,62 veces** lo esperado en 18D y **1,86 veces** incluso en UV-16). Al mismo tiempo, en volumen absoluto, **47,5 %** de esos quiebres en 18D (890 de 1.872) y **62,7 %** en UV-16 ocurren **dentro de la misma comuna**, es decir, son brechas internas invisibles para cualquier promedio municipal.

<details class="fronteras-audit" markdown="1">
<summary>Detalle técnico: reconstrucción del índice, estructura factorial, quintiles oficiales, sensibilidad RSH y flujos diarios</summary>

- **Reconstrucción exacta del IGVUST y estructura del AFE:** tras topar extremos al percentil 99 (winsorizar sin eliminar UV) en cuatro variables de colas largas (agua potable, delitos y distancias a salud y educación), la suma ponderada con los pesos oficiales del MDSF reproduce el IGVUST publicado con error máximo menor a 10⁻¹². En las 6.862 UV válidas, un único factor explica 23,4 % de la varianza común (raíz del error cuadrático medio fuera de diagonal de 0,088) y 5 indicadores urbanos cargan con signo negativo (-0,13 a -0,54) antes de normalizar en valor absoluto, lo que explica algebraicamente las participaciones negativas de Shorrocks en Seguridad, Educación y Vivienda.
- **Errores estándar y fronteras placebo:** la regresión no ponderada sobre las 18.717 parejas vecinas (borde compartido mayor a un metro; marco conceptual de discontinuidades geográficas en Keele y Titiunik 2015) usa el máximo entre agrupamiento diádico en dos vías por comuna y remuestreo comunal simétrico. Trazar fronteras ficticias por el meridiano central de cada comuna multi-UV da saltos puntuales placebo de -0,09 puntos (18 indicadores) y -0,10 (UV-16).
- **Quintiles oficiales y regla p2:** en los datos de noviembre 2026, el 100,0 % de las 6.862 UV válidas registra código cero en el quintil comunal de FCM y AVPP (convención del diccionario cuando no existe variación intracomunal). Al aislar UV-16, 39,8 % de las UV cambia de quintil nacional; además, 69,5 % difiere entre quintil nacional y comunal (31,1 % en dos o más quintiles). Como las bases descargables no incluyen banderas por UV imputada bajo la regla p2 (que imputa UV bajo el percentil 2 nacional de población RSH con vecinas de la misma comuna), probé sensibilidad por tamaño: restringiendo a RSH ≥ 250 (14.827 bordes; 79,2 % del total) y RSH ≥ 1.000 (7.817 bordes; 41,8 % del total), el salto comunal de UV-16 pasa de 0,13 a 0,15 y 0,20 puntos, mientras el salto regional de UV-16 en RSH ≥ 1.000 se vuelve negativo (-1,36 puntos, *p* = 0,011).
- **Flujos cotidianos (Censo 2024 y Ministerio de Educación, MINEDUC 2025):** en el Censo 2024 (7.791.748 vínculos laborales válidos), 46,19 % de quienes trabajan fuera de su vivienda cruza una frontera comunal a diario; en matrícula escolar MINEDUC 2025 (3.541.117 estudiantes), 26,41 % estudia fuera de su comuna.

</details>

## Cucharada 2: borrar la DPA y ver qué pasa cuando cambian las fronteras y la escala {#cucharada-2}

La Cucharada 1 dejó un equilibrio incómodo: las fronteras comunales concentran quiebres por sobre el azar, pero dejan dentro de cada comuna la mayor parte de los saltos bruscos en indicadores barriales (UV-16). La pregunta siguiente es directa: **¿qué tan bien ordenan las comunas y regiones la geografía real de la vulnerabilidad?**

Como no existe una nota absoluta para responderlo, el sentido de este ejercicio es **poner a competir la División Político-Administrativa (DPA) vigente contra dos varas de referencia** sobre las 6.862 UV válidas (no para proponer una reforma legal de límites, sino para calibrar cuánto captura la DPA):

- **Una vara mínima (mapas ciegos, sin datos sociales):** cinco variantes de <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de diagramas de Voronoi">diagramas de Voronoi</button><span class="fc-bubble" role="note">Partición geométrica ciega que agrupa cada UV con su centro más cercano sin mirar comunas ni datos sociales. Ejemplo: dividir una ciudad asignando cada vivienda a la estación de metro o plaza más próxima.</span></span> que agrupan UV solo por cercanía o equilibrio poblacional (desde las 346 cabeceras comunales; Voronoi Centroidal de Lloyd sin usar la DPA o CVT, Xin et al. 2016; <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de Laguerre-Voronoi">Laguerre-Voronoi</button><span class="fc-bubble" role="note">Variante de Voronoi que ajusta el alcance de cada centro para equilibrar la población de las zonas. Ejemplo: repartir sectores entre colegios cercanos para que ninguno quede sobrecargado y otro medio vacío.</span></span> balanceado por población RSH, Aurenhammer 1987; Voronoi multiplicativo por empleo; y tres pilotos sobre red vial real de OpenStreetMap, Okabe et al. 2008), junto a **100 mapas contiguos aleatorios de tamaño equivalente**. Si una frontera administrativa no supera a una regla geométrica ciega o al azar, aporta poco como unidad estadística.
- **Una vara de techo (mapas armados con los propios datos):** algoritmos heurísticos de regionalización espacial (<span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de SKATER, Ward y Louvain">SKATER, Ward y Louvain</button><span class="fc-bubble" role="note">Tres algoritmos heurísticos de regionalización espacial que agrupan UV vecinas parecidas sin obedecer fronteras municipales. SKATER corta un árbol de conexiones similares; Ward fusiona pares de zonas vecinas que menos aumentan la mezcla interna; y Louvain (Blondel et al. 2008) detecta comunidades densas según un parámetro de resolución (aquí γ = 1,0, resultando en 101 zonas).</span></span>; Assunção et al. 2006) que agrupan UV vecinas parecidas mirando las 18 o 16 variables sin respetar comunas ni regiones. Como optimizan sobre los mismos datos que luego evalúo, funcionan como **referentes dentro de muestra** para ver cuánta homogeneidad territorial queda sobre la mesa, no como competencia ciega ni garantía de óptimo global.

La Figura 3 permite leer este experimento de un golpe de vista. El **Panel 1** muestra el mapa comunal actual pintado en tonos de azul según su IGVUST oficial (azul más oscuro marca mayor vulnerabilidad relativa). Los **Paneles 2 y 3** dibujan dos recortes alternativos (Laguerre-Voronoi ciego y SKATER-18D por datos) pintando cada zona nueva con un color propio y dejando encima, en línea punteada, los bordes comunales vigentes: cuando un mismo color cruza una línea punteada, el método fusiona barrios de comunas vecinas; cuando varios colores aparecen dentro de una línea punteada, subdivide una comuna internamente heterogénea.

<figure class="fronteras-figure" id="fig3-qgis-lenses">
  <a class="image-popup post3-theme-link" href="/assets/images/fronteras-chile/chile-without-dpa-voronoi-es.svg" data-light-href="/assets/images/fronteras-chile/chile-without-dpa-voronoi-es.svg" data-dark-href="/assets/images/fronteras-chile/chile-without-dpa-voronoi-es-dark.svg" title="Figura 3: Tres recortes territoriales en QGIS (DPA, Laguerre-Voronoi y SKATER-18D)" aria-label="Abrir la Figura 3 ampliada">
    <img class="post3-theme-image" src="/assets/images/fronteras-chile/chile-without-dpa-voronoi-es.svg" data-light-src="/assets/images/fronteras-chile/chile-without-dpa-voronoi-es.svg" data-dark-src="/assets/images/fronteras-chile/chile-without-dpa-voronoi-es-dark.svg" width="1280" height="860" loading="lazy" decoding="async" alt="Mosaico cartográfico QGIS de 2 por 3 paneles sobre el núcleo urbano del Gran Santiago y el corredor Gran Concepción–Chillán: Panel 1 muestra la DPA vigente en coropleta azul secuencial de IGVUST oficial 0 a 100; Paneles 2 y 3 muestran Laguerre-Voronoi RSH y SKATER-18D en color categórico por zona con los límites comunales DPA en línea punteada y el límite regional Ñuble–Biobío en rojo.">
  </a>
  <figcaption><strong>Figura 3.</strong> El mismo territorio bajo tres recortes en QGIS 4.4 (núcleo urbano del Gran Santiago arriba; corredor Gran Concepción–Chillán abajo). El Panel 1 muestra el IGVUST oficial (0–100) en tonos de azul como referencia; los Paneles 2 y 3 pintan cada zona nueva con un tono distinto (vecinas nunca comparten color) superponiendo en punteado los límites comunales DPA y en rojo el límite regional Ñuble–Biobío. Clic para ampliar.</figcaption>
</figure>

Para comparar estos mapas con reglas parejas (ponderando por población RSH en UV), la Tabla 2 resume tres preguntas simples: **cuánto resumen las zonas las diferencias entre UV** mediante la <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de varianza explicada (η²)">varianza explicada (η²)</button><span class="fc-bubble" role="note">Porcentaje de las diferencias entre UV que se explica solo sabiendo a qué zona pertenecen (de 0 % a 100 %). Ejemplo: si η² es 42 %, menos de la mitad de la desigualdad entre UV se explica por la comuna; el 58 % restante ocurre dentro de las propias comunas.</span></span> del puntaje global y la <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de cohesión multidimensional">cohesión multidimensional</button><span class="fc-bubble" role="note">Extiende η² a los 18 o 16 indicadores a la vez: mide qué porcentaje de la varianza total de todas las series juntas queda explicado por los promedios de cada zona, ponderando por peso SIVUST y población RSH.</span></span> en las 18 o 16 series juntas; **qué tan balanceadas y continuas quedan en el mapa** (desigualdad poblacional mediante coeficiente de variación, CV, donde menor es más parejo, y porcentaje de zonas espacialmente conexas, porque una partición quebrada en islas sería inmanejable); y **cuánto se parecen a la DPA** (comunas o regiones) mediante <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Ver explicación de AMI y VI">AMI y VI</button><span class="fc-bubble" role="note">Métricas que miden cuánto se parecen dos mapas de zonas: la Información Mutua Ajustada (AMI, de 0 a 1) marca coincidencia por sobre el azar, y la Variación de la Información (VI, en bits) mide cuánta información se pierde al pasar de un mapa a otro (0 bits = mapas idénticos).</span></span> (Romano et al. 2016), además del acuerdo entre agrupar por las 18 variables o solo por el puntaje 1D. Como referencia de conteo: la DPA tiene 345 comunas activas (Antártica registra 0 personas RSH frente a 346 cabeceras), el Voronoi multiplicativo conserva 338 celdas al absorber 8 cabeceras pequeñas y Louvain-18D produce 101 zonas emergentes (γ = 1,0), por lo que no se compara directo con particiones de 346 zonas.

<p class="fc-table-caption"><strong>Tabla 2.</strong> Desempeño de la DPA vigente frente a particiones geométricas ciegas (Voronoi) y referentes optimizados dentro de muestra (SKATER, Ward y Louvain) sobre 6.862 UV válidas, ponderado por población RSH en UV.</p>

| Partición (6.862 UV; K zonas) | η² IGVUST-18 | η² UV-16 | Cohesión 18D / UV-16 | Desigualdad (CV) | Zonas conexas | Parecido DPA (AMI / VI bits) | 18D vs. 1D (AMI) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **DPA vigente: Comunas (345)** | **67,8 %** | 41,8 % | 66,3 % / 53,3 % | 1,43 | 95,4 % | 1,000 / 0,00 | n/a |
| Voronoi cabeceras (346) | 61,1 % | 40,3 % | 61,4 % / 52,7 % | 1,33 | 81,8 % | 0,846 / 1,41 | n/a |
| **Laguerre-Voronoi RSH (346)** | 62,0 % | **46,2 %** | 63,7 % / 58,9 % | **0,25** | 63,3 % | 0,670 / 3,01 | n/a |
| Voronoi CVT Lloyd (346) | 59,3 % | 41,6 % | 59,2 % / 52,1 % | 1,56 | 83,8 % | 0,804 / 1,82 | n/a |
| Voronoi multiplicativo (338) | 58,2 % | 37,1 % | 58,9 % / 49,6 % | 1,49 | 81,7 % | 0,844 / 1,45 | n/a |
| *SKATER-18D (346, en muestra)* | 81,7 % | 68,4 % | **83,7 %** / 79,0 % | 1,16 | 96,8 % | 0,757 / 2,36 | 0,728 |
| *SKATER-UV16 (346)* | 78,4 % | 70,6 % | 79,3 % / **80,2 %** | 1,46 | 96,8 % | 0,682 / 3,11 | 0,705 |
| *Ward espacial 18D (346)* | 75,5 % | 58,4 % | 78,5 % / 72,3 % | 1,38 | 96,2 % | 0,777 / 2,11 | 0,709 |
| *Louvain-18D emergente (101)* | 42,3 % | 22,3 % | 42,7 % / 34,5 % | 1,42 | 100,0 % | 0,755 / 2,59 | 0,835 |
| **DPA vigente: Regiones (16)** | 14,8 % | 8,6 % | 19,5 % / 20,5 % | 1,38 | 62,5 % | 1,000 / 0,00 | n/a |
| Laguerre-Voronoi RSH (16) | 25,3 % | 10,9 % | 27,5 % / 23,9 % | **0,26** | 43,8 % | 0,748 / 1,84 | n/a |
| *SKATER-18D (16)* | 36,2 % | 18,8 % | 41,2 % / 35,9 % | 0,86 | 81,2 % | 0,615 / 2,55 | 0,610 |
{: .table--compact .table--scroll}

Al leer juntas la Tabla 2, la comparación contra 100 mapas contiguos aleatorios de tamaño equivalente y el cambio de escala en el modelo factorial (Figura 4), emergen tres resultados fáciles de interpretar en términos prácticos:

<!-- CLAIM: FC-06 -->
1. **Las comunas sí ordenan mejor que el azar, pero pierden su holgura al mirar solo carencias barriales:** con el índice completo, saber la comuna explica **67,8 %** de las diferencias entre UV, pero al retirar FCM y AVPP esa cifra cae **26,0 puntos** hasta **41,8 %**. En lenguaje llano: casi seis de cada diez puntos de desigualdad barrial (UV-16) ocurren **dentro** de las comunas, no entre ellas. Aun así, las comunas superan con claridad a los 100 mapas contiguos aleatorios de tamaño equivalente (41,8 % frente al percentil 95 nulo de 32,3 %; 67,8 % frente a 48,4 % en 18D). El mapa ciego CVT Lloyd prácticamente las empata (41,6 %), y Laguerre-Voronoi RSH las supera (46,2 % con población muy pareja, CV 0,25) porque coloca más celdas donde vive la gente, pero a costa de partir **36,7 %** de sus zonas en piezas inconexas (63,3 % conexas frente a 95,4 % de las comunas).
<!-- CLAIM: FC-07 -->
2. **Las 16 regiones no se distinguen del azar contiguo en el puntaje global:** al comparar las 16 regiones contra 100 formas aleatorias de cortar el país en 16 bloques contiguos de tamaño equivalente, el índice global queda justo en la mitad de la distribución (**percentil 55** en UV-16 y **percentil 50** en IGVUST-18). Eso significa que el promedio regional resume tan poca variación del puntaje como un corte aleatorio. Cuando se miran las 16 variables a la vez (cohesión multidimensional de 20,5 %), las regiones sí superan a mapas aleatorios de igual tamaño (percentil 100), pero si se libera la restricción de tamaño poblacional tampoco pasan el umbral del percentil 95 (percentil 83 en 16D y 59 en 18D).
3. **Cambiar la escala mueve los propios pesos del índice (efecto MAUP):** si el mismo modelo factorial del SIVUST se estimara sobre promedios comunales en vez de las 6.862 UV, sus ponderadores se desplazarían **27,0 puntos acumulados** (el mayor giro individual ocurre en Distancia a salud primaria: 4,3 puntos), y **35,0 puntos** al agregar en 140 hexágonos de 50 kilómetros. Algo parecido ocurre al regionalizar: agrupar con las 18 variables en SKATER-18D diverge de agrupar solo por el puntaje 1D (AMI = 0,728) y reasigna a **48,3 %** de la población RSH a otra zona. En síntesis, el tamaño de la lupa cambia la foto que entrega el índice.

<figure class="fronteras-figure" id="fig4-maup-efa">
  <a class="image-popup post3-theme-link" href="/assets/images/fronteras-chile/sivust19-maup-efa-drift-es.svg" data-light-href="/assets/images/fronteras-chile/sivust19-maup-efa-drift-es.svg" data-dark-href="/assets/images/fronteras-chile/sivust19-maup-efa-drift-es-dark.svg" title="Figura 4: Efecto zonificación MAUP y deriva factorial AFE" aria-label="Abrir la Figura 4 ampliada">
    <img class="post3-theme-image" src="/assets/images/fronteras-chile/sivust19-maup-efa-drift-es.svg" data-light-src="/assets/images/fronteras-chile/sivust19-maup-efa-drift-es.svg" data-dark-src="/assets/images/fronteras-chile/sivust19-maup-efa-drift-es-dark.svg" width="1260" height="680" loading="lazy" decoding="async" alt="Gráfico de dos paneles del MAUP en los 18 indicadores: a la izquierda, comparación de varianza explicada a 346 zonas con 18 versus 16 indicadores frente a 100 zonificaciones contiguas aleatorias de tamaño equivalente; a la derecha, suma acumulada de cambios en los ponderadores AFE y error de correlaciones desde escala UV hasta hexágonos de 50 kilómetros y región.">
  </a>
  <figcaption><strong>Figura 4.</strong> Varianza explicada a 346 zonas con 18 frente a 16 indicadores contra 100 particiones contiguas aleatorias de tamaño equivalente (izquierda) y deriva de los pesos factoriales AFE al agregar desde UV hacia comunas y hexágonos (derecha; el punto regional de 16 unidades es solo ilustrativo por tener menos observaciones que variables). Clic para ampliar. <span class="figure-data"><a href="/assets/data/fronteras-chile/fig4_maup_efa_drift.csv" download>Descargar deriva AFE (CSV)</a></span></figcaption>
</figure>

Los números nacionales muestran que las fronteras comunales mezclan quiebres reales con mucha variación interna, pero **¿cómo se ve un quiebre fuerte al bajar a la escala de dos barrios vecinos?** Para ilustrarlo sin elegir casos a conveniencia, apliqué una regla fija sobre todas las parejas de UV urbanas contiguas de comunas distintas (al menos 1.500 habitantes RSH por lado y centroides a menos de 3,5 kilómetros) y extraje el mayor salto en IGVUST-18 dentro del Gran Santiago y el mayor fuera de la Región Metropolitana (RM) (Figura 5):

<!-- CLAIM: FC-08 -->
- **Gran Santiago (La Florida frente a La Pintana):** las UV 131105551 (La Florida, 5.081 habitantes RSH, quintil 5) y 131125582 (La Pintana, 24.574 habitantes, quintil 1) comparten borde municipal con sus centroides a apenas **0,85 kilómetros**. Cruzar esa línea sube el IGVUST-18 en **+13,6 puntos** (de 24,9 a 38,5, saltando **5.481 puestos** en el ranking nacional), donde Ingresos (+21,4, con +38,8 en FCM) y Salud (+7,0) suman la brecha comunal. Lejos de ser solo un efecto fiscal, al retirar FCM y AVPP el salto UV-16 sigue en **+10,8 puntos** (23,4 a 34,2), impulsado por indicadores propios de cada UV: Seguridad (+76,6 puntos), hacinamiento (+13,7), Trabajo y Pensiones (+8,9) y Calificación Socioeconómica (CSE, +6,5).
- **Conurbación La Serena–Coquimbo (fuera de la RM):** las UV 4101535 (La Serena, 9.445 habitantes RSH, quintil 5) y 4102449 (Coquimbo, 50.997 habitantes, quintil 1) se tocan en el borde intercomunal con centroides a **2,36 kilómetros**. El salto alcanza **+10,2 puntos** en IGVUST-18 (24,8 a 34,9; **4.680 puestos** de diferencia; Ingresos +18,5 con +23,1 en FCM) y **+9,3 puntos** en UV-16 (24,5 a 33,8): más del 90 % del quiebre persiste sin FCM ni AVPP, liderado en la capa UV-16 por Seguridad (+63,9), CSE (+14,6), hacinamiento (+8,8) y Trabajo (+5,7).

<figure class="fronteras-figure" id="fig5-uv-border-cases">
  <a class="image-popup post3-theme-link" href="/assets/images/fronteras-chile/sivust19-uv-border-cases-es.svg" data-light-href="/assets/images/fronteras-chile/sivust19-uv-border-cases-es.svg" data-dark-href="/assets/images/fronteras-chile/sivust19-uv-border-cases-es-dark.svg" title="Figura 5: Dos quiebres bruscos entre Unidades Vecinales contiguas de comunas distintas" aria-label="Abrir la Figura 5 ampliada">
    <img class="post3-theme-image" src="/assets/images/fronteras-chile/sivust19-uv-border-cases-es.svg" data-light-src="/assets/images/fronteras-chile/sivust19-uv-border-cases-es.svg" data-dark-src="/assets/images/fronteras-chile/sivust19-uv-border-cases-es-dark.svg" width="1280" height="860" loading="lazy" decoding="async" alt="Figura de dos casos de quiebre entre Unidades Vecinales contiguas de comunas distintas: arriba, Gran Santiago entre La Florida (UV 131105551, Q5) y La Pintana (UV 131125582, Q1) a 0,85 km con salto de +13,6 puntos en IGVUST-18 y +10,8 en UV-16; abajo, La Serena (UV 4101535, Q5) y Coquimbo (UV 4102449, Q1) a 2,36 km con salto de +10,2 puntos en IGVUST-18 y +9,3 en UV-16. A la izquierda se muestra la cartografía local con el borde compartido resaltado y a la derecha el desglose comparativo en IGVUST-18, UV-16 y las 7 dimensiones del SIVUST.">
  </a>
  <figcaption><strong>Figura 5.</strong> Dos ejemplos de quiebre brusco entre Unidades Vecinales contiguas de comunas distintas elegidos bajo regla fija (mayor salto urbano en IGVUST-18 con ≥ 1.500 hab. RSH por lado y centroides ≤ 3,5 km, en el Gran Santiago y fuera de la RM). En ambos pares el quiebre sobrevive al retirar FCM y AVPP y los tres recortes alternativos (SKATER-18D, SKATER-UV16 y Laguerre-Voronoi) también trazan la separación en el mismo borde. Clic para ampliar. <span class="figure-source">Datos: SIVUST nov. 2026 vía BIDAT.</span> <span class="figure-data"><a href="/assets/data/fronteras-chile/fig5_uv_border_cases.csv" download>Descargar casos (CSV)</a></span></figcaption>
</figure>

Lo más instructivo de ambos ejemplos es que **los dos recortes basados en datos (SKATER-18D y SKATER-UV16) separan ambos pares justo en esa frontera comunal**, y la partición geométrica neutra (Laguerre-Voronoi) también coincide en el mismo borde. Aquí la línea administrativa coincide con una fractura urbana tangible que atraviesa seguridad, ingresos, trabajo y vivienda. Aun así, estos casos extremos ilustran cómo luce un borde real, no la regla universal del país: como mostró la Cucharada 1, el 62,7 % de los mayores quiebres en UV-16 sigue ocurriendo dentro de las propias comunas.

Si las comunas combinan quiebres reales con brechas internas y las regiones apenas agrupan el índice global mejor que el azar, la pregunta final no es qué mapa dibujar, sino cómo aprovechar esta granularidad subcomunal en las decisiones de hoy.

<details class="fronteras-audit" markdown="1">
<summary>Detalle técnico: pilotos de red vial OSM, límite muestral del AFE regional y deriva con avalúos SII</summary>

- **Pilotos de Voronoi sobre red vial real (OpenStreetMap, métrica η² en UV-16):** en el corredor Ñuble–Biobío (445 UV), distancia vial (34,7 %) y tiempo de viaje (34,2 %) superan levemente a la DPA (34,0 %), aunque en IGVUST-18 la DPA mantiene ventaja (62,9 % frente a 62,1 % y 61,5 %). En el Gran Santiago (1.133 UV en el piloto metropolitano ampliado), la distancia vial logra 44,5 % frente a 47,0 %; y en el corredor rural Maule–Ñuble (229 UV), tiempo de viaje logra 22,5 % (distancia vial 21,8 %) frente a 25,2 % de la DPA.
- **Límite muestral del AFE regional:** a escala de 16 regiones hay más indicadores (18) que observaciones (16), por lo que la matriz de correlaciones es singular y el modelo factorial no está identificado; por eso las derivas de rango completo se reportan sobre 345 comunas (27,0 puntos) y 140 hexágonos de 50 kilómetros (35,0 puntos).
- **Efecto escala en correlaciones externas:** la correlación de Spearman (*ρ*) entre IGVUST y el avalúo fiscal medio del Servicio de Impuestos Internos (SII) cambia de -0,602 en hexágonos de 2 kilómetros a -0,546 en hexágonos de 50 kilómetros (Pearson: -0,558 a -0,490). En SKATER-18D (346 zonas), 28,0 % de las zonas cruza límites comunales y 6,9 % cruza límites regionales.

</details>

## Cucharada 3: política pública, investigación aplicada e inversión en 7 dimensiones {#cucharada-3}

<!-- CLAIM: FC-09 -->
Con estos datos sobre la mesa, la conclusión práctica es directa: **el mayor aporte del SIVUST está en aprovechar sus 7 dimensiones por Unidad Vecinal, no en redibujar el mapa comunal**. Como advierte la literatura de federalismo fiscal (Oates 1999), reorganizar municipios para separar zonas homogéneas arriesga profundizar brechas fiscales si no cambia la igualación vía FCM, además de exigir ley orgánica constitucional de iniciativa presidencial ([Constitución](https://www.bcn.cl/leychile/navegar?idNorma=242302), arts. 65 y 110; [DFL N.º 1 de 2006, Ley N.º 18.695](https://www.bcn.cl/leychile/navegar?idNorma=251693); [DFL N.º 3-18.715](https://www.bcn.cl/leychile/navegar?idNorma=30236); [Resolución Exenta N.º 3.874 de 2025](https://www.bcn.cl/leychile/navegar?idNorma=1214813) de la Subsecretaría de Desarrollo Regional y Administrativo, SUBDERE).

Al abrir las **7 dimensiones y los 18 indicadores por Unidad Vecinal** (corte noviembre de 2026 con 57 columnas de quintiles en [BIDAT](https://bidat.gob.cl/), sumado a las entregas mensuales del IGVUST desde 2025), cambia la forma de investigar, focalizar e invertir en el territorio. Dejando atrás el ranking único, esta base abre usos concretos para al menos cuatro grupos:

- **Economistas y evaluadores de política pública:** al combinar 6.862 UV con entregas periódicas, el SIVUST permite estudiar con mayor precisión cómo responden distintos territorios a choques laborales, inversiones de transporte o programas sociales (por ejemplo, con diseños de diferencias-en-diferencias o discontinuidades en bordes administrativos). Cruzado con Censo 2024, avalúos del SII, matrícula del MINEDUC o registros administrativos, sirve además para auditar la focalización real de subsidios y medir errores de exclusión e inclusión que un promedio comunal oculta.
- **Geógrafos cuantitativos y analistas espaciales:** contar con 18 indicadores estandarizados publicados a escala de UV (16 propios de UV y 2 comunales asignados) y actualizados entre censos permite realizar estudios de autocorrelación local, fronteras blandas, accesibilidad en redes viales reales y pruebas de sensibilidad al MAUP. También permite comprobar si una priorización territorial se sostiene al pasar de comunas a grillas de igual área o particiones neutras antes de asignar recursos.
- **Urbanistas, municipios y gobiernos regionales:** leer juntas la capa completa (IGVUST), la capa estrictamente subcomunal (UV-16) y las 7 dimensiones evita aplicar la misma receta a territorios con problemas opuestos. Sirve, por ejemplo, para separar UV urbanas tensionadas por delitos, allegamiento o inasistencia escolar de UV rurales marcadas por distancia a salud primaria, escuelas o falta de agua potable. Donde los clústeres cruzan fronteras municipales o regionales, la evidencia respalda convenios intercomunales, gobernanza metropolitana y carteras de inversión regional (Fondo Nacional de Desarrollo Regional, FNDR) por corredores funcionales (en línea con la regionalización territorial de Duque, Anselin y Rey 2012), mucho más rápidos que cualquier reforma legal de límites.
- **Inversión pública y privada con pertinencia local:** decidir dónde instalar un centro de cuidados, un jardín infantil, un centro de salud familiar (CESFAM), un recorrido de transporte, servicios básicos, infraestructura digital o iniciativas privadas y alianzas público-privadas de impacto social cambia bastante cuando se mira la demanda específica de cada UV en vez de la etiqueta comunal completa. Por ejemplo, una comuna de vulnerabilidad media puede reunir al mismo tiempo una UV con alta proporción de personas cuidadoras no remuneradas y otra con rezago en conectividad y acceso a salud.

<div class="fc-explorer-callout">
  <p><strong>Guía rápida para empezar hoy con el SIVUST desde BIDAT (en 15 minutos):</strong></p>
  <ul style="margin:0.45rem 0 0;padding-left:1.2rem;">
    <li><strong>Descarga directa sin programar:</strong> en el paquete oficial <a href="https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/bases-de-datos-noviembre-2026">Bases de datos: Noviembre 2026 en BIDAT</a> hay tablas Excel y CSV para 6.862 UV, 345 comunas y 16 regiones, más el diccionario oficial de variables en PDF. Para mapearlas en QGIS, basta unirlas por el código de UV a las capas cartográficas abiertas del Instituto Nacional de Estadísticas (INE) o del propio portal.</li>
    <li><strong>Diagnóstico comunal en 7 dimensiones:</strong> al filtrar una comuna en la tabla de UV y comparar los 18 indicadores con sus 57 columnas de quintiles (recordando que el quintil 1 marca mayor vulnerabilidad), se separan de inmediato brechas de ingresos y empleo, aislamiento de acceso o presiones urbanas de seguridad y vivienda.</li>
    <li><strong>Cruces con otras bases abiertas:</strong> enlazar el código de UV o comuna con Censo 2024, matrícula MINEDUC, Mapa de Cuidados o avalúos del SII permite fundamentar proyectos públicos o privados con evidencia territorial fina.</li>
  </ul>
</div>

Todos los CSV de los gráficos están disponibles para descarga directa en este artículo, y los cálculos fueron verificados con pruebas automatizadas de invariantes y potencia estadística más una réplica independiente en R (discrepancia menor a 10⁻¹⁰ en reconstrucción de índices y menor a 10⁻⁶ en Shorrocks, η² y correlación entre escalas).

Los datos ya están disponibles, a explorar: puedes partir por [Diego de Almagro](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/db2e9eb0-aa11-49cd-94a0-70ec2822aa3a/resource/a38aee24-5d97-444e-93a4-7cacbb7af2dd/download/03202_diego_de_almagro.pdf) ;)

## Referencias

- Allik, Mirjam, Dandara de Oliveira Ramos, Marilyn Agranonik, Elzo Pereira Pinto, Maria Yury Ichihara, Maurício L. Barreto, Alastair H. Leyland y Ruth Dundas. 2020. ["Developing a Small-Area Deprivation Measure for Brazil"](https://eprints.gla.ac.uk/215898/1/215898.pdf). Glasgow: University of Glasgow / CIDACS-Fiocruz (BrazDep / IBP). [DOI](https://doi.org/10.36399/gla.pubs.215898) · [Scholar](https://scholar.google.com/scholar_lookup?title=Developing+a+Small-Area+Deprivation+Measure+for+Brazil&doi=10.36399%2Fgla.pubs.215898)
- Assunção, Renato M., Marcos Corrêa Neves, Gilberto Câmara y Corina da Costa Freitas. 2006. ["Efficient regionalization techniques for socio-economic geographical units using minimum spanning trees"](http://urlib.net/sid.inpe.br/ePrint@80/2006/08.02.19.20). *International Journal of Geographical Information Science* 20 (7): 797–811. [DOI](https://doi.org/10.1080/13658810600665111) · [Scholar](https://scholar.google.com/scholar_lookup?title=Efficient+regionalization+techniques+for+socio%E2%80%90economic+geographical+units+using+minimum+spanning+trees&doi=10.1080%2F13658810600665111)
- Aurenhammer, Franz. 1987. ["Power Diagrams: Properties, Algorithms and Applications"](https://doi.org/10.1137/0216006). *SIAM Journal on Computing* 16 (1): 78–96. [Scholar](https://scholar.google.com/scholar_lookup?title=Power+Diagrams%3A+Properties%2C+Algorithms+and+Applications&doi=10.1137%2F0216006)
- Australian Bureau of Statistics (ABS). 2023. [*Socio-Economic Indexes for Areas (SEIFA), Australia*](https://www.abs.gov.au/statistics/people/people-and-communities/socio-economic-indexes-areas-seifa-australia). Canberra: ABS.
- Benjamini, Yoav y Yosef Hochberg. 1995. ["Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing"](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x). *Journal of the Royal Statistical Society Series B* 57 (1): 289–300. [Scholar](https://scholar.google.com/scholar_lookup?title=Controlling+the+False+Discovery+Rate%3A+A+Practical+and+Powerful+Approach+to+Multiple+Testing&doi=10.1111%2Fj.2517-6161.1995.tb02031.x)
- Berdegué, Julio A., Fernando Carriazo, Benjamín Jara, Félix Modrego e Isidro Soloaga. 2015. ["Cities, Territories, and Inclusive Growth: Unraveling Urban–Rural Linkages in Chile, Colombia, and Mexico"](https://doi.org/10.1016/j.worlddev.2014.12.013). *World Development* 73: 56–71. [Scholar](https://scholar.google.com/scholar_lookup?title=Cities%2C+Territories%2C+and+Inclusive+Growth%3A+Unraveling+Urban%E2%80%93Rural+Linkages+in+Chile%2C+Colombia%2C+and+Mexico&doi=10.1016%2Fj.worlddev.2014.12.013)
- Blondel, Vincent D., Jean-Loup Guillaume, Renaud Lambiotte y Etienne Lefebvre. 2008. ["Fast unfolding of communities in large networks"](https://pure.unamur.be/ws/files/1384844/fast.pdf). *Journal of Statistical Mechanics: Theory and Experiment* 2008 (10): P10008. [DOI](https://doi.org/10.1088/1742-5468/2008/10/p10008) · [Scholar](https://scholar.google.com/scholar_lookup?title=Fast+unfolding+of+communities+in+large+networks&doi=10.1088%2F1742-5468%2F2008%2F10%2Fp10008)
- Casado-Díaz, José Manuel, Lucas Martínez-Bernabéu y Francisco Rowe. 2017. ["An evolutionary approach to the delimitation of labour market areas: an empirical application for Chile"](https://doi.org/10.1080/17421772.2017.1273541). *Spatial Economic Analysis* 12 (4): 379–403. [Scholar](https://scholar.google.com/scholar_lookup?title=An+evolutionary+approach+to+the+delimitation+of+labour+market+areas%3A+an+empirical+application+for+Chile&doi=10.1080%2F17421772.2017.1273541)
- Centers for Disease Control and Prevention (CDC) y Agency for Toxic Substances and Disease Registry (ATSDR). 2024. [*CDC/ATSDR Social Vulnerability Index (SVI)*](https://www.atsdr.cdc.gov/place-health/php/svi). Atlanta: U.S. Department of Health and Human Services.
- Duque, Juan C., Luc Anselin y Sergio J. Rey. 2012. ["The Max-p-Regions Problem"](https://doi.org/10.1111/j.1467-9787.2011.00743.x). *Journal of Regional Science* 52 (3): 397–419. [Scholar](https://scholar.google.com/scholar_lookup?title=The+Max-p-Regions+Problem&doi=10.1111%2Fj.1467-9787.2011.00743.x)
- Flanagan, Barry E., Edward W. Gregory, Elaine J. Hallisey, Janet L. Heitgerd y Brian Lewis. 2011. ["A Social Vulnerability Index for Disaster Management"](https://doi.org/10.2202/1547-7355.1792). *Journal of Homeland Security and Emergency Management* 8 (1): artículo 3. [Scholar](https://scholar.google.com/scholar_lookup?title=A+Social+Vulnerability+Index+for+Disaster+Management&doi=10.2202%2F1547-7355.1792)
- Fotheringham, A. Stewart y David W. S. Wong. 1991. ["The Modifiable Areal Unit Problem in Multivariate Statistical Analysis"](https://doi.org/10.1068/a231025). *Environment and Planning A* 23 (7): 1025–1044. [Scholar](https://scholar.google.com/scholar_lookup?title=The+Modifiable+Areal+Unit+Problem+in+Multivariate+Statistical+Analysis&doi=10.1068%2Fa231025)
- Horner, Mark W. y Alan T. Murray. 2002. ["Excess Commuting and the Modifiable Areal Unit Problem"](https://doi.org/10.1080/00420980220099113). *Urban Studies* 39 (1): 131–139. [Scholar](https://scholar.google.com/scholar_lookup?title=Excess+Commuting+and+the+Modifiable+Areal+Unit+Problem&doi=10.1080%2F00420980220099113)
- Keele, Luke J. y Rocío Titiunik. 2015. ["Geographic Boundaries as Regression Discontinuities"](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2A59F3077F49AD2B908B531F6E458430/S1047198700011645a.pdf/div-class-title-geographic-boundaries-as-regression-discontinuities-div.pdf). *Political Analysis* 23 (1): 127–155. [DOI](https://doi.org/10.1093/pan/mpu014) · [Scholar](https://scholar.google.com/scholar_lookup?title=Geographic+Boundaries+as+Regression+Discontinuities&doi=10.1093%2Fpan%2Fmpu014)
- Kind, Amy J. H. y William R. Buckingham. 2018. ["Making Neighborhood-Disadvantage Metrics Accessible — The Neighborhood Atlas"](https://doi.org/10.1056/NEJMp1802313). *New England Journal of Medicine* 378 (26): 2456–2458. [Scholar](https://scholar.google.com/scholar_lookup?title=Making+Neighborhood-Disadvantage+Metrics+Accessible+%E2%80%94+The+Neighborhood+Atlas&doi=10.1056%2FNEJMp1802313)
- Ministry of Housing, Communities and Local Government (MHCLG). 2025. [*English Indices of Deprivation 2025*](https://www.gov.uk/government/statistics/english-indices-of-deprivation-2025). Londres: GOV.UK.
- Noble, Michael, Gemma Wright, George Smith y Chris Dibben. 2006. ["Measuring Multiple Deprivation at the Small-Area Level"](https://doi.org/10.1068/a37168). *Environment and Planning A: Economy and Space* 38 (1): 169–185. [Scholar](https://scholar.google.com/scholar_lookup?title=Measuring+Multiple+Deprivation+at+the+Small-Area+Level&doi=10.1068%2Fa37168)
- Oates, Wallace E. 1999. ["An Essay on Fiscal Federalism"](https://doi.org/10.1257/jel.37.3.1120). *Journal of Economic Literature* 37 (3): 1120–1149. [Scholar](https://scholar.google.com/scholar_lookup?title=An+Essay+on+Fiscal+Federalism&doi=10.1257%2Fjel.37.3.1120)
- Okabe, Atsuyuki, Toshiaki Satoh, Takehiro Furuta, Atsuo Suzuki y K. Okano. 2008. ["Generalized network Voronoi diagrams: Concepts, computational methods, and applications"](https://doi.org/10.1080/13658810701587891). *International Journal of Geographical Information Science* 22 (9): 965–994. [Scholar](https://scholar.google.com/scholar_lookup?title=Generalized+network+Voronoi+diagrams%3A+Concepts%2C+computational+methods%2C+and+applications&doi=10.1080%2F13658810701587891)
- Romano, Simone, Nguyen Xuan Vinh, James Bailey y Karin Verspoor. 2016. ["Adjusting for Chance Clustering Comparison Measures"](https://www.jmlr.org/papers/v17/15-627.html). *Journal of Machine Learning Research* 17 (134): 1–32.
- Sabatini, Francisco, Gonzalo Cáceres y Jorge Cerda. 2001. ["Segregación residencial en las principales ciudades chilenas: Tendencias de las tres últimas décadas y posibles cursos de acción"](https://doi.org/10.4067/S0250-71612001008200002). *EURE* 27 (82): 21–42. [Scholar](https://scholar.google.com/scholar_lookup?title=Segregaci%C3%B3n+residencial+en+las+principales+ciudades+chilenas%3A+Tendencias+de+las+tres+%C3%BAltimas+d%C3%A9cadas+y+posibles+cursos+de+acci%C3%B3n&doi=10.4067%2FS0250-71612001008200002)
- Shorrocks, Anthony F. 1982. ["Inequality Decomposition by Factor Components"](https://doi.org/10.2307/1912537). *Econometrica* 50 (1): 193–211. [Scholar](https://scholar.google.com/scholar_lookup?title=Inequality+Decomposition+by+Factor+Components&doi=10.2307%2F1912537)
- Subsecretaría de Evaluación Social, Ministerio de Desarrollo Social y Familia. 2026. [*Bases de Datos SIVUST: Noviembre 2026 (y documentación metodológica disponible en BIDAT)*](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/bases-de-datos-noviembre-2026). Santiago: Gobierno de Chile.
- Womble, William H. 1951. ["Differential Systematics"](https://doi.org/10.1126/science.114.2961.315). *Science* 114 (2961): 315–322. [Scholar](https://scholar.google.com/scholar_lookup?title=Differential+Systematics&doi=10.1126%2Fscience.114.2961.315)
- Wong, David W. S. 2009. ["The Modifiable Areal Unit Problem (MAUP)"](https://doi.org/10.4135/9780857020130.n7). En *The SAGE Handbook of Spatial Analysis*, editado por A. Stewart Fotheringham y Peter A. Rogerson, 105–123. Londres: SAGE. [Scholar](https://scholar.google.com/scholar_lookup?title=The+Modifiable+Areal+Unit+Problem+%28MAUP%29&doi=10.4135%2F9780857020130.n7)
- Xin, Shi-Qing, Bruno Lévy, Zhonggui Chen, Lei Chu, Yaohui Yu, Changhe Tu y Wenping Wang. 2016. ["Centroidal Power Diagrams, Lloyd's Algorithm, and Applications to Optimal Location Problems"](https://arxiv.org/pdf/1409.2786). *SIAM Journal on Scientific Computing* 38 (2): A837–A864. [DOI](https://doi.org/10.1137/141000993) · [Scholar](https://scholar.google.com/scholar_lookup?title=Centroidal+Power+Diagrams%2C+Lloyd%27s+Algorithm%2C+and+Applications+to+Optimal+Location+Problems&doi=10.1137%2F141000993)

<script>
(function () {
  if (window.__fcGlossInit) return;
  window.__fcGlossInit = true;
  function closeAll(except) {
    document.querySelectorAll('.fc-gloss.is-open').forEach(function (el) {
      if (el !== except) {
        el.classList.remove('is-open');
        var btn = el.querySelector('.fc-term');
        if (btn) btn.setAttribute('aria-expanded', 'false');
      }
    });
  }
  document.addEventListener('click', function (ev) {
    var btn = ev.target.closest('.fc-term');
    if (btn) {
      var wrap = btn.closest('.fc-gloss');
      var willOpen = !wrap.classList.contains('is-open');
      closeAll(willOpen ? wrap : null);
      wrap.classList.toggle('is-open', willOpen);
      btn.setAttribute('aria-expanded', willOpen ? 'true' : 'false');
      return;
    }
    if (!ev.target.closest('.fc-bubble')) {
      closeAll(null);
    }
  });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape') closeAll(null);
  });
})();
</script>
<script defer src="{{ '/assets/js/fronteras-charts-loader.js' | relative_url }}?v={{ site.time | date: '%s' }}"></script>
