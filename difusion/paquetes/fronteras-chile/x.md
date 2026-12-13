# Hilo para X (ES · 5 entradas)

## 1/5
El 10 de diciembre de 2026 se liberaron en BIDAT las 19 series oficiales del SIVUST: 18 indicadores en 7 dimensiones, IGVUST y 57 columnas de quintiles para 6.862 Unidades Vecinales con entregas mensuales en CSV. Abrí la base completa para probar cuánto cortan realmente las fronteras de comunas y regiones. Hilo 👇

Adjunto: `media/hero-1600x900.png`

## 2/5
Cucharada 1: dos indicadores medidos a escala comunal (FCM y AVPP) pesan 13,6 % pero explican 28,7 % de la varianza del IGVUST. Al aislar los 16 indicadores subcomunales (UV-16), el salto escalar en bordes municipales cae 82,7 % (0,74 a 0,13 puntos), aunque el salto multivariado persiste (+0,64 puntos) y 62,7 % de los mayores quiebres ocurre dentro de cada comuna.

## 3/5
Cucharada 2: si borramos las comunas y las comparamos contra Voronoi ciego y 100 mapas contiguos aleatorios de tamaño equivalente, las comunas siguen superando al azar (41,8 % frente a percentil 95 nulo de 32,3 % en UV-16), pero las 16 regiones no se distinguen del azar en el puntaje global (percentil 55).

Adjunto: `media/fig3-qgis-recortes-es.png`

## 4/5
¿Cómo luce un quiebre real calle a calle? Bajo una regla fija nacional:
- La Florida frente a La Pintana (0,85 km): +13,6 pts en IGVUST-18 y +10,8 en UV-16 (salto de 5.481 puestos, Q5 a Q1).
- La Serena frente a Coquimbo (2,36 km): +10,2 pts en IGVUST-18 y +9,3 en UV-16 (4.680 puestos).
SKATER y Laguerre-Voronoi también trazan el corte ahí.

Adjunto: `media/fig5-quiebres-uv-es.png`

## 5/5
El aporte práctico del SIVUST no es redibujar comunas, sino usar sus 7 dimensiones por Unidad Vecinal en investigación, política pública e inversión local (todos los resultados son descriptivos). Post completo, gráficos interactivos y CSV abiertos en:
https://3cucharadas.cl/fronteras-chile/?utm_source=x&utm_medium=social&utm_campaign=fronteras-chile
