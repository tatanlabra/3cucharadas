# Guion referencial A/B · Fronteras en 3 cucharadas (NotebookLM Deep Dive)

> **Nota editorial:** Este guion sirve como referencia de estructura, rigor y tono para contrastar luego la grabación real de NotebookLM (no es garantía de interpretación literal ni sustituye la escucha humana). Las referencias `[EV-*]` son únicamente trazabilidad interna y no deben leerse en voz alta.

---

## Movimiento 1 · Apertura y el problema concreto (~4,5 min)

**A (conductor, es-ES):** Si cruzas una calle en el sur de Santiago y caminas ochocientos cincuenta metros entre dos barrios vecinos, el puntaje oficial de vulnerabilidad de Chile salta casi catorce puntos y cambia cinco mil cuatrocientos puestos en el ranking nacional. La tentación inmediata es pensar que las fronteras municipales ordenan el país con bisturí. Pero cuando se miran las dieciocho mil setecientas fronteras vecinales de todo Chile, la foto es bastante más incómoda.

**B (experta, es-CL):** Exacto. Y lo interesante es que ahora cualquiera puede comprobar esa foto en su propio computador. El diez de diciembre de dos mil veintiséis, el Ministerio de Desarrollo Social y Familia publicó en abierto, en el portal BIDAT, la base completa del SIVUST, el Sistema de Indicadores de Vulnerabilidad Socioterritorial, corte noviembre de dos mil veintiséis `[EV-01]`. Son diecinueve series oficiales en CSV y Excel: dieciocho indicadores agrupados en siete dimensiones más el índice compuesto, el IGVUST, y cincuenta y siete columnas de quintiles para seis mil ochocientas sesenta y dos Unidades Vecinales `[EV-01]`.

**A:** Aclaremos rápido para quien nos escucha desde fuera de Chile: ¿qué es una Unidad Vecinal y de dónde salen esos datos?

**B:** Una Unidad Vecinal es la subdivisión territorial oficial dentro de cada comuna; en ciudad suele equivaler a un barrio o conjunto de cuadras, y en zonas rurales a una localidad o sector `[EV-01]`. Y los datos vienen principalmente del Registro Social de Hogares, el RSH, que es un registro administrativo autoinscrito del Ministerio. En esta base cubre a dieciséis coma un millones de personas asignadas a una Unidad Vecinal, cerca del ochenta y siete por ciento del Censo dos mil veinticuatro `[EV-01]`.

**A:** Y el artículo compara esto con índices famosos de otros países. ¿Qué tiene de particular el caso chileno?

**B:** La frecuencia y el detalle juntos. El índice inglés de privación múltiple, que es el referente clásico mundial, sale cada cuatro a seis años; los índices de Estados Unidos dependen de promedios móviles de cinco años; el de Australia sale cada cinco años junto al censo `[EV-02]`. Chile, en cambio, publica entregas mensuales a escala subcomunal y con los dieciocho ingredientes abiertos `[EV-02]`. Eso sí, el artículo marca de entrada la diferencia de origen: esos referentes usan censos universales, mientras el SIVUST usa un registro autoinscrito donde los hogares de mayores ingresos están menos representados y casi un millón de personas queda sin Unidad Vecinal asignada `[EV-01, EV-02]`.

**A:** Bien, tenemos un insumo mensual poco común. Y el artículo lo usa para hacer una pregunta bien directa: ¿hasta qué punto los límites de una comuna o una región cortan realmente la geografía de la vulnerabilidad?

---

## Movimiento 2 · Mecanismo y evidencia: abrir las 18 piezas y borrar el mapa (~10,5 min)

**B:** La primera sorpresa aparece apenas se abren los dieciocho indicadores del IGVUST. Su construcción es completamente pública y auditable: el Ministerio usa un Análisis Factorial Exploratorio de un factor para ponderar las dieciocho series `[EV-03]`. Pero por razones estadísticas y presupuestarias documentadas en la propia metodología, dos de esos dieciocho indicadores no se miden por barrio, sino por comuna completa `[EV-03]`.

**A:** ¿Cuáles son esos dos?

**B:** Uno es la participación del Fondo Común Municipal, el FCM, que mide qué parte del presupuesto de la municipalidad depende del fondo de igualación entre comunas; pesa nueve por ciento nominal `[EV-03]`. El otro son los Años Potenciales de Vida Perdidos, un indicador de mortalidad prematura que en barrios pequeños tendría muy pocos casos anuales para estimarse con estabilidad; pesa cuatro coma seis por ciento `[EV-03]`.

**A:** Espera. Si un indicador se mide a nivel de comuna y se copia idéntico en todos los barrios de esa comuna, entonces dentro de la comuna su diferencia entre vecinos es cero y todo su salto ocurre justo en la frontera municipal.

**B:** Justo ahí está el punto. Al aplicar una descomposición exacta de varianza de Shorrocks sobre las seis mil ochocientas sesenta y dos Unidades Vecinales, el artículo mide que esos dos indicadores comunales pesan trece coma seis por ciento en el papel, pero explican veinte coma tres por ciento del puntaje medio y veintiocho coma siete por ciento de toda la varianza del IGVUST `[EV-04]`. Más del doble de su peso nominal.

**A:** ¿Y qué pasa cuando el análisis los aparta un momento para mirar solo los dieciséis indicadores medidos realmente a escala de barrio?

**B:** Aquí aparece la tensión más interesante del estudio. El artículo compara las dieciocho mil setecientas diecisiete parejas de Unidades Vecinales contiguas del país, controlando por distancia entre centros, diferencia de urbanidad, tamaño poblacional y macrozona `[EV-05]`. Con los dieciocho indicadores completos, cruzar un límite comunal añade cero coma setenta y cuatro puntos en una escala de cero a cien `[EV-05]`. Cuando se aíslan los dieciséis indicadores barriales, el llamado UV-16, ese salto escalar cae a cero coma trece puntos, estadísticamente indistinguible de cero: una caída puntual de ochenta y dos coma siete por ciento `[EV-05]`.

**A:** Entonces alguien podría cerrar el cuaderno y decir que las fronteras comunales son un espejismo contable del Fondo Común Municipal.

**B:** Y se equivocaría, porque el propio artículo muestra inmediatamente la otra mitad del cuadro. Si en vez de mirar el promedio único de los dieciséis indicadores barriales, donde subidas y bajadas de distinto signo se cancelan entre sí, miras el salto multivariado acumulado en las dieciséis variables a la vez, cruzar una comuna sigue añadiendo cero coma sesenta y cuatro puntos de manera muy robusta, y doce de los dieciséis indicadores subcomunales muestran saltos significativos `[EV-06]`.

**A:** O sea, el promedio plano aplana cosas que sí cambian al cruzar de comuna.

**B:** Exacto. Y lo mismo confirma una prueba de detección de quiebres llamada Wombling, que busca el diez por ciento de bordes vecinales con saltos más bruscos sin mirar el mapa político `[EV-07]`. Hay que mirar la tasa base: el ochenta por ciento de todos los bordes entre vecinos está dentro de una comuna y solo el veinte por ciento cruza de una comuna a otra `[EV-07]`. Si el mapa político fuera irrelevante, solo el veinte por ciento de los quiebres caería en fronteras comunales. En realidad caen dos coma sesenta y dos veces más de lo esperado en el índice completo y uno coma ochenta y seis veces incluso sin FCM ni mortalidad comunal `[EV-07]`. Pero al mismo tiempo, en volumen bruto, cuarenta y siete coma cinco por ciento de los quiebres totales y sesenta y dos coma siete por ciento de los quiebres en carencias barriales ocurren dentro de la misma comuna `[EV-07]`.

**A:** Me gusta esa dualidad porque rompe la caricatura en los dos sentidos. Ahora pasemos a la segunda parte del artículo, que es todavía más gráfica: borrar las comunas y las regiones del mapa. ¿Qué sentido tiene hacer ese experimento si nadie va a redibujar Chile mañana?

**B:** Porque no existe una nota absoluta para saber si una frontera "ordena bien" un país. El artículo necesita dos varas de comparación `[EV-08]`. Primero, una vara mínima ciega: cinco versiones de diagramas de Voronoi, que reparten el territorio solo por cercanía a un centro o para equilibrar población sin mirar ningún dato social, más cien mapas contiguos dibujados al azar con tamaños equivalentes `[EV-08]`. Segundo, una vara de techo optimizada dentro de muestra: algoritmos de regionalización espacial como SKATER, Ward espacial y Louvain, que miran los dieciocho indicadores para agrupar barrios vecinos parecidos sin respetar fronteras municipales `[EV-08]`.

**A:** ¿Y cómo salen paradas las trescientas cuarenta y cinco comunas activas de Chile en esa competencia?

**B:** Con un empate muy revelador. Con el índice completo, saber la comuna explica sesenta y siete coma ocho por ciento de las diferencias entre Unidades Vecinales `[EV-09]`. Al sacar FCM y AVPP, esa capacidad cae veintiséis puntos, hasta cuarenta y uno coma ocho por ciento: casi seis de cada diez puntos de desigualdad barrial ocurren dentro de las comunas `[EV-09]`. Aun así, las comunas ganan con claridad a los cien mapas contiguos aleatorios, cuyo percentil noventa y cinco queda en treinta y dos coma tres por ciento `[EV-09]`. Un Voronoi ciego balanceado por población, Laguerre-Voronoi, sí supera a las comunas y llega a cuarenta y seis coma dos por ciento, pero pagando un costo geográfico enorme: parte en islas inconexas casi treinta y siete por ciento de sus zonas, frente a noventa y cinco coma cuatro por ciento de comunas conexas `[EV-09]`.

**A:** O sea, las comunas se defienden bastante mejor que el azar. ¿Y qué ocurre cuando subimos un piso hacia las dieciséis regiones?

**B:** Ahí el resultado es mucho más duro para el promedio global. Al comparar las dieciséis regiones de Chile contra cien formas aleatorias de cortar el país en dieciséis bloques contiguos de tamaño equivalente, el puntaje global queda justo en la mitad de la tabla: percentil cincuenta y cinco en carencias barriales y percentil cincuenta en el índice completo `[EV-10]`. En términos llanos, el promedio regional del IGVUST resume tan poca variación como un corte contiguo al azar `[EV-10]`. En las dieciséis variables juntas sí superan al azar de igual tamaño, pero si se libera la restricción de tamaño poblacional tampoco pasan el umbral del percentil noventa y cinco `[EV-10]`.

**A:** Y además el artículo prueba el famoso MAUP, el Problema de la Unidad Espacial Modificable. ¿Qué tan fuerte es ese efecto escala?

**B:** Bastante. Si el mismo modelo factorial del SIVUST se estimara sobre promedios comunales en vez de las seis mil ochocientas sesenta y dos Unidades Vecinales, los pesos de los indicadores se moverían veintisiete puntos acumulados, y treinta y cinco puntos si se agregan en hexágonos de cincuenta kilómetros `[EV-11]`. Y si agrupas con SKATER mirando los dieciocho indicadores en lugar del puntaje único, casi la mitad de la población —cuarenta y ocho coma tres por ciento— cambia de zona `[EV-11]`. El tamaño de la lupa cambia la foto que entrega el índice.

**A:** Volvamos al ejemplo con el que abrimos. Para que esto no sea solo estadística abstracta, el artículo baja a dos pares reales de barrios contiguos separados por una frontera municipal. ¿Cómo evitó elegir ejemplos a dedo?

**B:** Aplicó una regla fija sobre todas las fronteras urbanas del país: parejas de Unidades Vecinales contiguas de comunas distintas, con al menos mil quinientos habitantes RSH por lado y centroides a menos de tres coma cinco kilómetros, y extrajo el mayor salto del Gran Santiago y el mayor fuera de la Región Metropolitana `[EV-12]`.

**A:** ¿Cuáles salieron?

**B:** En Santiago, el borde entre La Florida y La Pintana, con centroides a apenas ochocientos cincuenta metros `[EV-12]`. Cruzar esa calle sube el IGVUST-18 en trece coma seis puntos, de veinticuatro coma nueve a treinta y ocho coma cinco, saltando cinco mil cuatrocientos ochenta y un puestos del quintil cinco al quintil uno nacional `[EV-12]`. Y lejos de ser solo efecto del Fondo Común Municipal, sin FCM ni AVPP el salto sigue siendo de diez coma ocho puntos, impulsado por seguridad, ingresos, trabajo, salud y hacinamiento `[EV-12]`. Fuera de la capital, el mayor quiebre aparece entre La Serena y Coquimbo, a dos coma treinta y seis kilómetros: diez coma dos puntos en el índice completo y nueve coma tres puntos en UV-16 —más del noventa por ciento del quiebre sobrevive sin los indicadores comunales— `[EV-12]`.

**A:** ¿Y qué hacen los mapas alternativos en esas dos calles?

**B:** Los tres —SKATER-18D, SKATER-UV16 y Laguerre-Voronoi— trazan un corte exactamente en la misma frontera municipal `[EV-12]`. Ahí el límite legal sí coincide con una fractura urbana tangible.

---

## Movimiento 3 · Objeción, límites y utilidad práctica (~5 min)

**A:** Aquí tengo que ponerme escéptico. Si en esas calles la frontera coincide con un abismo social, y a la vez el sesenta y dos coma siete por ciento de los quiebres barriales vive dentro de las comunas y las regiones apenas superan al azar, ¿no está sugiriendo el estudio que habría que redibujar comunas o regiones?

**B:** No, y el artículo es tajante en frenar esa lectura `[EV-13]`. Primero, porque todo el trabajo es estrictamente descriptivo: no estima efectos causales de la administración municipal ni prueba que mover una línea mejore la vida de nadie `[EV-13]`. Segundo, porque como advierte la literatura de federalismo fiscal, agrupar barrios homogéneos en municipios separados puede profundizar la desigualdad fiscal si no cambia la igualación de ingresos vía FCM, además de requerir una ley orgánica constitucional de iniciativa presidencial `[EV-13]`.

**A:** Y supongo que hay que recordar también el límite de los datos base.

**B:** Sí: el RSH es una herramienta muy potente, pero es autoinscrita; faltan novecientas setenta y cinco mil personas sin Unidad Vecinal asignada y los estratos de mayores ingresos están menos representados que en un censo universal `[EV-01]`.

**A:** Entonces, si el destino no es redibujar el mapa por ley, ¿qué gana alguien —un economista, un municipio, un inversionista o un vecino— descargando hoy el SIVUST desde BIDAT?

**B:** Pasa de un ranking plano a un diagnóstico fino en siete dimensiones por Unidad Vecinal, actualizado cada mes `[EV-14]`. Para economistas y evaluadores, abre evaluaciones cuasiexperimentales y auditorías de focalización cruzando las seis mil ochocientas sesenta y dos UV con Censo dos mil veinticuatro, avalúos del SII y matrícula escolar `[EV-14]`. Para municipios y gobiernos regionales, permite separar barrios urbanos golpeados por delitos o allegamiento de sectores rurales marcados por distancia a salud primaria o falta de agua potable, y coordinar convenios intercomunales o carteras del Fondo Nacional de Desarrollo Regional por corredores funcionales sin esperar reformas legales `[EV-14]`. Y para inversión pública y privada con pertinencia local, cambia completamente dónde instalar un centro de cuidados, un jardín infantil, un centro de salud familiar o un recorrido de transporte `[EV-14]`.

**A:** Incluso el artículo deja una guía de quince minutos para abrir los Excel o CSV sin saber programar y hacer un diagnóstico de tu propia comuna, con un guiño final para partir mirando el informe comunal de Diego de Almagro `[EV-14]`.

**B:** Exacto: los datos ya están abiertos y gratis. Antes de cerrar, una aclaración transparente: somos dos voces sintéticas conversando a partir del artículo *Fronteras en 3 cucharadas*, disponible con sus gráficos interactivos, mapas en QGIS y todos los archivos CSV descargables en tres cucharadas punto ce ele.

**A:** Ya saben: el mapa oficial cuenta una parte de la historia, pero las siete dimensiones por Unidad Vecinal ya están ahí listas para explorar en tres cucharadas punto ce ele.

---

## Registro ligero de evidencia (no pronunciado)

| ID | Afirmación clave | Localizador en `_posts/2026-12-13-fronteras-chile.md` | Naturaleza |
|---|---|---|---|
| `EV-01` | Lanzamiento 10 dic 2026 en BIDAT; 19 series, 57 columnas de quintiles, 6.862 UV, 16.126.873 hab. RSH en UV (17.102.717 total comunal; 975.844 sin UV; ~87 % Censo 2024; Antártica 0). | Introducción (línea 245) | Hecho / límite de cobertura |
| `EV-02` | Contraste internacional: IoD Inglaterra (4–6 años, 33.755 LSOA), ADI/SVI EE. UU. (ACS 5 años), SEIFA Australia (5 años), IBP Brasil (2010→2022 en 2026); censal vs. RSH autoinscrito. | Introducción (líneas 247–249) | Hecho comparativo / límite |
| `EV-03` | AFE de 1 factor público y auditable; FCM (9,0 %) y AVPP (4,6 %) medidos a escala comunal. | Cucharada 1 (líneas 269–271) | Hecho metodológico |
| `EV-04` | Shorrocks: FCM + AVPP pesan 13,6 % nominal, 20,3 % puntaje medio, 28,7 % varianza; Seguridad (-5,4 %), Educación (-3,8 %), Vivienda (-1,3 %). | Cucharada 1, Tabla 1 (líneas 280–293) | Resultado descriptivo |
| `EV-05` | 18.717 parejas contiguas: salto comunal IGVUST-18 = 0,74 pts (IC 0,50–0,97); UV-16 = 0,13 pts (-0,07 a 0,32, p = 0,195), caída puntual 82,7 % (57 %–100 %); FCM+AVPP solos = 12,41. | Cucharada 1 (línea 296) | Resultado descriptivo |
| `EV-06` | Salto multivariado UV-16 = +0,64 pts (0,37–0,92, p < 0,0001); 6/7 dimensiones; 12/16 UV-16 significativas (q < 0,05). | Cucharada 1 (líneas 298–300) | Resultado descriptivo |
| `EV-07` | Wombling p90 (1.872 bordes): tasa base 80,0 % intra / 20,0 % inter; concentración comunal 2,62x (18D) y 1,86x (UV-16); 47,5 % (18D) y 62,7 % (UV-16) intracomunales; flujos Censo 2024 (46,19 %) y MINEDUC 2025 (26,41 %). | Cucharada 1 y `<details>` (líneas 313, 321) | Resultado descriptivo |
| `EV-08` | Diseño Cucharada 2: 5 Voronoi ciegos + 100 mapas contiguos aleatorios de tamaño equivalente frente a SKATER, Ward y Louvain (referentes dentro de muestra). | Cucharada 2 (líneas 327–333) | Diseño metodológico |
| `EV-09` | Tabla 2: DPA comunas η² 67,8 % (18D) → 41,8 % (UV-16, -26,0 pts) vs. p95 nulo 32,3 %; CVT Lloyd 41,6 %; Laguerre-Voronoi 46,2 % (CV 0,25; 63,3 % conexas vs. 95,4 % DPA); SKATER-18D 81,7 % / 68,4 % (96,8 % conexas). | Cucharada 2, Tabla 2 (líneas 345–366) | Resultado descriptivo |
| `EV-10` | Regiones (16): percentil 55 en UV-16 (50 en 18D) en η² escalar frente a 100 bloques de tamaño equivalente; cohesión 16D 20,5 % (p100 con tamaño, p83 sin restricción; p59 en 18D). | Cucharada 2 (línea 367) | Resultado descriptivo |
| `EV-11` | MAUP: deriva AFE de 27,0 pts en 345 comunas (4,3 en salud primaria) y 35,0 pts en 140 hexágonos de 50 km; SKATER-18D vs. 1D AMI = 0,728 (reasigna 48,3 % de población RSH). | Cucharada 2 (línea 368) | Resultado descriptivo |
| `EV-12` | Casos bajo regla fija: La Florida (131105551) vs. La Pintana (131125582), 0,85 km, +13,6 IGVUST-18 / +10,8 UV-16 / 5.481 puestos; La Serena (4101535) vs. Coquimbo (4102449), 2,36 km, +10,2 / +9,3 / 4.680 puestos; SKATER-18D, SKATER-UV16 y Laguerre-Voronoi también separan ambos pares. | Cucharada 2, Fig. 5 (líneas 377–389) | Ejemplo empírico / límite de generalización |
| `EV-13` | Estrictamente descriptivo; no causal; no propone reforma legal de comunas (Oates 1999; LOC iniciativa presidencial). | Introducción y Cucharada 3 (líneas 265, 404) | Límite e interpretación |
| `EV-14` | Usos en 7D para economistas, geógrafos, urbanistas/municipios/FNDR e inversión local; guía 15 min BIDAT y cierre Diego de Almagro. | Cucharada 3 (líneas 406–427) | Recomendación práctica |
