# LinkedIn (ES · publicación nativa)

Chile acaba de poner a disposición un recurso casi único a nivel mundial en política pública territorial: el SIVUST, un sistema de vulnerabilidad a escala subcomunal construido sobre registros administrativos (Registro Social de Hogares, 16.126.873 personas en 6.862 Unidades Vecinales) y publicado de acceso libre en BIDAT (https://bidat.gob.cl/).

Mientras referentes internacionales como el IoD inglés (cada 4 a 6 años), el SEIFA australiano (cada 5 años) o el ADI/SVI de EE. UU. (promedios móviles de 5 años) dependen de censos o encuestas espaciadas, Chile combina entregas mensuales del IGVUST desde 2025 con el corte noviembre de 2026: 19 series oficiales (18 indicadores en 7 dimensiones más el IGVUST), 57 columnas de quintiles en CSV/Excel y fichas comunales descargables (ejemplo: Diego de Almagro, https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/db2e9eb0-aa11-49cd-94a0-70ec2822aa3a/resource/a38aee24-5d97-444e-93a4-7cacbb7af2dd/download/03202_diego_de_almagro.pdf).

Abrí las 19 series y probé qué pasa al borrar comunas y regiones (Voronoi ciego, 100 mapas contiguos aleatorios y SKATER):

1. Dos indicadores comunales (FCM y AVPP) pesan 13,6 % pero explican 28,7 % de la varianza del IGVUST; sin ellos (UV-16), el salto escalar en el borde municipal cae 82,7 % (0,74 a 0,13 pts), aunque el salto multivariado persiste (+0,64 pts).
2. Los bordes comunales concentran quiebres sobre el azar (2,62x en 18D; 1,86x en UV-16), pero 62,7 % de los mayores quiebres UV-16 vive dentro de cada comuna.
3. En algunas calles la fractura sí coincide con el límite: La Florida–La Pintana (0,85 km: +13,6 pts IGVUST-18 y +10,8 UV-16; 5.481 puestos) y La Serena–Coquimbo (2,36 km: +10,2 y +9,3 pts; 4.680 puestos).
4. Las 16 regiones quedan en percentil 55 frente al azar contiguo en UV-16 (50 en IGVUST-18), y agregar a comunas desplaza 27,0 pts acumulados el AFE (35,0 en hexágonos de 50 km).

Análisis estrictamente descriptivo (no prueba causalidad ni propone redibujar comunas). Agradeceré mucho comentarios técnicos sobre la zonificación, el efecto MAUP o qué pruebas de robustez sumar en la Parte II.

Artículo, gráficos interactivos y CSV:
https://3cucharadas.cl/fronteras-chile/?utm_source=linkedin&utm_medium=social&utm_campaign=fronteras-chile

Dejo abiertos los datos y el debate a @Ricardo Truffello @Observatorio de Ciudades UC @Instituto de Estudios Urbanos y Territoriales UC @CEDEUS @Facultad de Arquitectura y Urbanismo Universidad de Chile @COES @Ministerio de Desarrollo Social y Familia @SIET @AGORECHI @ASOMUCH @AMUCH @SUBDERE

Nota: adjuntar `carrusel-linkedin.pdf` (9 láminas 4:5) y activar cada `@` con el autocompletado de LinkedIn antes de publicar.
