# Fuente editorial para NotebookLM · Fronteras en 3 cucharadas

Artículo de origen: *Fronteras en 3 cucharadas: ¿cómo se ve Chile al borrar comunas y regiones?*
Autor: Cristián Labra Olivares. Publicado en `3cucharadas.cl` (`/fronteras-chile/`), diciembre de 2026.
Datos oficiales analizados: Sistema de Indicadores de Vulnerabilidad Socioterritorial (SIVUST), corte noviembre de 2026, publicado de acceso libre el 10 de diciembre de 2026 por la Subsecretaría de Evaluación Social del Ministerio de Desarrollo Social y Familia (MDSF) a través del portal BIDAT (https://bidat.gob.cl/).

## 1. Tesis central y por qué importa este lanzamiento

El 10 de diciembre de 2026 Chile liberó una base poco común en datos públicos: las 19 series oficiales del SIVUST en formato abierto (Excel, CSV y diccionario en PDF), cubriendo 18 indicadores distribuidos en 7 dimensiones (Ingresos, Trabajo y Pensiones, Salud y Dependencia, Educación, Vivienda, Accesibilidad y Seguridad) más el índice compuesto IGVUST (expresado de 0 a 100, donde un valor mayor marca más vulnerabilidad relativa) y 57 columnas de quintiles (nacionales, regionales y comunales, donde el quintil 1 representa mayor vulnerabilidad).

La base cubre 6.862 Unidades Vecinales (UV, subdivisiones oficiales dentro de cada comuna, como barrios en zonas urbanas o sectores y localidades en zonas rurales) con población asignada en el Registro Social de Hogares (RSH): 16.126.873 personas en UV dentro de un total comunal de 17.102.717 (Antártica registra cero población RSH y 975.844 personas quedan sin asignación a UV).

Comparado con referentes internacionales de pequeña escala, el SIVUST destaca por su frecuencia mensual: los English Indices of Deprivation (IoD/IMD) de Inglaterra se actualizan cada 4 a 6 años sobre 33.755 áreas locales; en Estados Unidos el ADI y el SVI descansan en promedios móviles de cinco años de la American Community Survey; los SEIFA de Australia salen cada cinco años junto al censo; y el IBP de Brasil nació con el Censo 2010 y recién incorporó el Censo 2022 en 2026. Existe una diferencia de origen importante: aquellos referentes usan censos universales, mientras el SIVUST se apoya en el RSH (un registro administrativo autoinscrito que cubre cerca del 87 % del Censo 2024 en UV y subrepresenta a los estratos de mayores ingresos).

La pregunta de fondo que examina el artículo es estrictamente descriptiva: ¿hasta qué punto las fronteras de una comuna o una región cortan realmente los clústeres de vulnerabilidad? La conclusión principal tiene dos caras: los límites municipales sí concentran quiebres extremos por sobre el azar y coinciden con fracturas urbanas profundas en algunas calles, pero casi la mitad de las mayores brechas vive dentro de cada comuna, y las 16 regiones no se distinguen de bloques contiguos aleatorios en el puntaje global.

## 2. Primera parte: abrir las 18 piezas del índice

El IGVUST resume los 18 indicadores mediante un Análisis Factorial Exploratorio (AFE) de un factor cuya construcción es pública y auditable. Sin embargo, por disponibilidad estadística y presupuestaria, dos de los 18 indicadores se miden a escala comunal y se repiten idénticos en todas las Unidades Vecinales de cada comuna: la participación del Fondo Común Municipal (FCM, dentro de Ingresos, con 9,0 % de peso nominal) y los Años Potenciales de Vida Perdidos (AVPP, mortalidad prematura dentro de Salud y Dependencia, con 4,6 % de peso nominal). Como no varían dentro de una comuna, el 100 % de su variación ocurre al cruzar un borde municipal.

Al aplicar una descomposición exacta de varianza de Shorrocks sobre las 6.862 UV válidas:
- Ingresos (19,5 % nominal) aporta 40,6 % al puntaje medio y 46,0 % de la varianza.
- Trabajo y Pensiones (29,1 % nominal) aporta 33,1 % al puntaje y 41,6 % de la varianza.
- Accesibilidad (11,3 % nominal) aporta 3,7 % al puntaje y 16,9 % de la varianza.
- Salud y Dependencia (14,4 % nominal) aporta 10,9 % al puntaje y 6,0 % de la varianza.
- En cambio, dimensiones más urbanas registran aportes negativos a la varianza global: Vivienda (-1,3 %), Educación (-3,8 %) y Seguridad (-5,4 %), porque suelen subir en UV urbanas cuyo puntaje global (dominado por ingresos, empleo y acceso rural) es más bajo.
- Juntos, FCM y AVPP pesan 13,6 % nominal, pero concentran 20,3 % del puntaje medio y 28,7 % de toda la varianza del IGVUST.

Al comparar el contraste absoluto en las 18.717 parejas de UV contiguas del país (controlando por distancia entre centroides, diferencia de urbanidad, logaritmo de la población RSH y macrozona):
- Con los 18 indicadores completos (IGVUST-18), cruzar un límite comunal añade 0,74 puntos en escala 0 a 100 sobre el contraste típico dentro de una comuna (intervalo al 95 % entre 0,50 y 0,97).
- Al aislar los 16 indicadores nativos a escala de UV (IGVUST-UV16, retirando FCM y AVPP), ese salto escalar baja a 0,13 puntos (intervalo al 95 % de -0,07 a 0,32, p = 0,195): una reducción puntual de 82,7 % respecto de los 0,74 puntos del índice completo, frente a 12,41 puntos en FCM y AVPP solos.
- Sin embargo, si se evalúa el salto multivariado acumulado sobre los mismos 16 indicadores subcomunales (sin que signos opuestos se anulen al promediar), cruzar una comuna sigue añadiendo +0,64 puntos (intervalo entre 0,37 y 0,92, p < 0,0001), 6 de las 7 dimensiones saltan significativamente y 12 de los 16 indicadores subcomunales superan el ajuste Benjamini-Hochberg (q < 0,05).
- Usando Wombling multidimensional (el 10 % de bordes contiguos con saltos más bruscos, 1.872 bordes) y mirando la tasa base (80,0 % de los bordes contiguos están dentro de comunas y solo 20,0 % cruzan comuna), los límites comunales concentran quiebres extremos 2,62 veces por sobre lo esperado en 18D y 1,86 veces en UV-16. Al mismo tiempo, en volumen absoluto, 47,5 % de los quiebres en 18D (890 de 1.872) y 62,7 % en UV-16 ocurren dentro de la misma comuna.
- Como contexto de vida cotidiana, en el Censo 2024 (7.791.748 vínculos laborales válidos) el 46,19 % de quienes trabajan fuera de su vivienda cruza una frontera comunal cada día, y en matrícula escolar MINEDUC 2025 (3.541.117 estudiantes) el 26,41 % estudia fuera de su comuna.

## 3. Segunda parte: borrar la DPA, probar escalas y bajar a la calle

Para calibrar cuánto ordenan las 345 comunas activas y las 16 regiones de la División Político-Administrativa (DPA), el artículo las hace competir contra dos varas de referencia:
- Vara mínima (mapas ciegos sin datos sociales): cinco particiones geométricas de Voronoi (cabeceras, Voronoi Centroidal de Lloyd, Laguerre-Voronoi balanceado por población RSH, Voronoi multiplicativo por empleo y tres pilotos sobre red vial OpenStreetMap) más 100 mapas contiguos aleatorios de tamaño equivalente.
- Vara de techo dentro de muestra (mapas armados con los propios indicadores): algoritmos heurísticos de regionalización espacial (SKATER, Ward espacial y Louvain).

Resultados clave (ponderados por población RSH en UV):
1. Comunas frente al azar y Voronoi: en IGVUST-18, la comuna explica 67,8 % de la varianza (η²), pero al retirar FCM y AVPP baja 26,0 puntos hasta 41,8 % (casi seis de cada diez puntos de desigualdad barrial UV-16 ocurren dentro de las comunas). Aun así, las comunas superan a los 100 mapas contiguos aleatorios de tamaño equivalente (percentil 95 nulo de 32,3 % en UV-16 y 48,4 % en 18D). El Voronoi ciego de Lloyd prácticamente empata a las comunas (41,6 %), y Laguerre-Voronoi RSH las supera (46,2 %, con desigualdad poblacional CV de 0,25 frente a 1,43 comunal), pero a costa de partir en islas inconexas el 36,7 % de sus zonas (63,3 % conexas frente a 95,4 % de las comunas). Como techo dentro de muestra, SKATER-18D llega a 81,7 % en IGVUST-18 y 68,4 % en UV-16 (con 96,8 % de zonas conexas).
2. Regiones frente al azar: en las 16 regiones, la varianza explicada escalar (14,8 % en IGVUST-18; 8,6 % en UV-16) queda en el percentil 55 en UV-16 (percentil 50 en IGVUST-18) frente a 100 bloques contiguos aleatorios de igual tamaño. En cohesión multidimensional 16D (20,5 %) superan al nulo de tamaño equivalente (percentil 100), pero sin restricción de tamaño poblacional quedan bajo el percentil 95 (percentil 83 en 16D y 59 en 18D).
3. Efecto escala MAUP: reestimar el modelo factorial sobre promedios comunales en vez de las 6.862 UV desplaza 27,0 puntos acumulados sus pesos (mayor giro individual en Distancia a salud primaria: 4,3 puntos), y 35,0 puntos al agregar en 140 hexágonos de 50 kilómetros. Agrupar por 18 variables en SKATER-18D diverge de agrupar solo por el puntaje 1D (AMI = 0,728) y reasigna a 48,3 % de la población RSH a otra zona.

Dos ejemplos concretos de quiebre brusco calle a calle, extraídos bajo una regla fija nacional (UV urbanas contiguas de comunas distintas con al menos 1.500 habitantes RSH por lado y centroides a menos de 3,5 kilómetros, eligiendo el mayor salto en IGVUST-18 dentro del Gran Santiago y el mayor fuera de la Región Metropolitana):
- Gran Santiago, La Florida (UV 131105551, 5.081 hab., quintil 5) frente a La Pintana (UV 131125582, 24.574 hab., quintil 1): centroides a 0,85 kilómetros. El IGVUST-18 salta +13,6 puntos (24,9 a 38,5; 5.481 puestos de diferencia en el ranking nacional; Ingresos +21,4 con +38,8 en FCM y Salud +7,0) y UV-16 salta +10,8 puntos (23,4 a 34,2), liderado en indicadores propios de UV por Seguridad (+76,6), hacinamiento (+13,7), Trabajo y Pensiones (+8,9) y CSE (+6,5).
- Conurbación La Serena–Coquimbo (fuera de la RM), La Serena (UV 4101535, 9.445 hab., quintil 5) frente a Coquimbo (UV 4102449, 50.997 hab., quintil 1): centroides a 2,36 kilómetros. El IGVUST-18 salta +10,2 puntos (24,8 a 34,9; 4.680 puestos) y UV-16 salta +9,3 puntos (24,5 a 33,8): más del 90 % del quiebre persiste sin FCM ni AVPP, liderado por Seguridad (+63,9), Ingresos (+18,5, con +14,6 en CSE y +23,1 en FCM), Trabajo (+5,7) y hacinamiento (+8,8).
- En ambos pares, los tres recortes alternativos (SKATER-18D, SKATER-UV16 y Laguerre-Voronoi) también trazan la separación en la misma frontera comunal. Son casos reales de fractura urbana, no la regla universal del país.

## 4. Tercera parte: política pública, límites e invitación

Todos los resultados son estrictamente descriptivos: no estiman efectos causales ni proponen redibujar comunas por ley (algo que, además de exigir ley orgánica constitucional de iniciativa presidencial, puede profundizar brechas fiscales si no cambia la igualación del FCM, como advierte la literatura de federalismo fiscal).

El verdadero valor del SIVUST está en aprovechar sus 7 dimensiones por Unidad Vecinal hoy mismo:
- Economistas y evaluadores: estudios cuasiexperimentales y auditoría de focalización de subsidios cruzando 6.862 UV con Censo 2024, avalúos del SII y matrícula MINEDUC.
- Geógrafos y analistas espaciales: autocorrelación local, accesibilidad en redes viales reales y pruebas de sensibilidad al MAUP antes de asignar recursos.
- Urbanistas, municipios y gobiernos regionales: distinguir problemas urbanos (delitos, allegamiento, inasistencia) de aislamiento rural (distancia a salud, escuelas o agua potable) y articular convenios intercomunales o carteras FNDR por corredores funcionales.
- Inversión pública y privada con pertinencia local: ubicar centros de cuidados, jardines infantiles, CESFAM, transporte e infraestructura según demanda real de cada UV.

El artículo incluye todos los CSV abiertos de los gráficos, una guía de inicio rápido de 15 minutos con BIDAT y un guiño final para partir explorando el informe comunal SIVUST de Diego de Almagro.
