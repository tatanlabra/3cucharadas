# LinkedIn (ES · publicación nativa)

El 10 de diciembre de 2026 el Ministerio de Desarrollo Social y Familia publicó de acceso libre en BIDAT (https://bidat.gob.cl/) las 19 series oficiales del Sistema de Indicadores de Vulnerabilidad Socioterritorial (SIVUST, corte noviembre de 2026): 18 indicadores en 7 dimensiones más el IGVUST y 57 columnas de quintiles para 6.862 Unidades Vecinales (16.126.873 personas en el Registro Social de Hogares).

A diferencia de referentes como el IoD inglés (cada 4 a 6 años) o el SEIFA australiano (cada 5 años con el censo), Chile suma entregas mensuales del IGVUST desde 2025 y ahora incorpora el primer corte con sus 18 indicadores y quintiles en CSV y Excel.

Al abrir los 18 indicadores y probar qué ocurre cuando se borran las comunas y regiones del mapa (con Voronoi ciego, 100 mapas contiguos aleatorios y regionalización SKATER), aparecen cuatro hechos concretos:

1. Dos indicadores medidos a escala comunal (participación del Fondo Común Municipal y Años Potenciales de Vida Perdidos) pesan 13,6 % pero explican 28,7 % de la varianza del IGVUST. Al retirarlos para aislar las 16 carencias barriales (UV-16), el salto escalar promedio en el borde municipal cae 82,7 % (de 0,74 a 0,13 puntos), aunque el salto multivariado sigue siendo real (+0,64 puntos).
2. Las fronteras comunales concentran quiebres extremos muy por sobre el azar (2,62 veces en 18D y 1,86 veces en UV-16), pero 47,5 % de los mayores quiebres en 18D (y 62,7 % en UV-16) ocurren dentro de la misma comuna.
3. En algunas calles el límite municipal sí coincide con una fractura urbana profunda: bajo una regla fija nacional, cruzar de La Florida a La Pintana (0,85 km entre centroides) suma +13,6 puntos en IGVUST-18 (+10,8 en UV-16; 5.481 puestos en el ranking nacional), y de La Serena a Coquimbo (2,36 km) suma +10,2 puntos (+9,3 en UV-16; 4.680 puestos). En ambos casos, SKATER-18D, SKATER-UV16 y Laguerre-Voronoi trazan la separación en el mismo borde.
4. En las 16 regiones, el puntaje global no se distingue de 100 cortes contiguos aleatorios de tamaño equivalente (percentil 55 en UV-16 y percentil 50 en IGVUST-18), y recalcular el modelo factorial sobre promedios comunales desplaza 27,0 puntos acumulados sus pesos (35,0 en hexágonos de 50 kilómetros).

Todo el análisis es estrictamente descriptivo (no estima causalidad ni propone redibujar comunas por ley). El valor práctico inmediato del SIVUST está en aprovechar sus 7 dimensiones por Unidad Vecinal para evaluación de políticas, estudios territoriales, gestión municipal e inversión pública y privada con pertinencia local.

Artículo completo, figuras interactivas y CSV descargables:
https://3cucharadas.cl/fronteras-chile/?utm_source=linkedin&utm_medium=social&utm_campaign=fronteras-chile

Portal oficial BIDAT (descarga directa del SIVUST):
https://bidat.gob.cl/

Nota: adjuntar el carrusel PDF nativo `carrusel-linkedin.pdf` (9 láminas 4:5) o las láminas PNG de las Figuras 3 y 5.
