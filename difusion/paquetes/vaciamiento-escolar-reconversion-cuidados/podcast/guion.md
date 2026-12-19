# Guion editorial de referencia · Cápsula de audio Parte V (NotebookLM)

> Referencia editorial de dos voces sintéticas (**A**: conductor, es-ES; **B**: experta, es-CL). No sustituye la transcripción del audio que genere NotebookLM; ninguna de las voces representa al autor ni a personas reales.

---

## Apertura y Movimiento 1 · El problema y la trampa de los promedios

**A:** Setenta y cuatro mil ochocientos dieciséis estudiantes menos en un solo año. Esa es la caída que registró la matrícula escolar en Chile en 2026, pasando de tres millones quinientos cuarenta y un mil ochocientos cuarenta a tres millones cuatrocientos sesenta y siete mil veinticuatro alumnos. Y mientras eso ocurre en las aulas, el Censo 2024 muestra que en las doscientas noventa y cinco comunas con edad publicada —el noventa y nueve coma dos por ciento de la población— ya hay ochenta y ocho personas de sesenta y cinco años o más por cada cien niños y jóvenes en edad escolar. Dos curvas demográficas que se cruzan en los mismos barrios.

**B:** Exacto. Y este quinto artículo de la serie sobre educación en Chile hace una pregunta muy concreta: antes de que un sostenedor cierre una escuela de forma desordenada, ¿cómo distinguimos qué escuelas públicas están perdiendo matrícula de forma sostenida y qué alternativas conviene evaluar en terreno? Lo primero que deja claro el artículo es que se trata de un tamizaje descriptivo para priorizar visitas técnicas: no prueba causalidad ni recomienda cerrar ningún establecimiento.

**A:** A primera vista suena fácil: miras las escuelas donde bajó la cantidad de alumnos por profesor y listo. ¿Por qué dice el análisis que ese atajo engaña?

**B:** Porque la relación estudiantes por docente mezcla dos fenómenos completamente opuestos. Si un colegio pasa de veintidós a quince alumnos por profesor, puede ser porque perdió un tercio de su matrícula, o puede ser porque hizo bien su trabajo y contrató especialistas mediante el Programa de Integración Escolar, el PIE, la Subvención Escolar Preferencial o la Carrera Docente. Si castigas esa baja sin separar las causas, terminas marcando como «en crisis» a escuelas que reforzaron su equipo.

**A:** ¿Y cómo resolvió eso el artículo?

**B:** Construyó un índice llamado IVCO, de cero a cien, sobre tres mil trescientas cuarenta y dos escuelas públicas regulares elegibles —con al menos cinco años de historia y una media histórica de cuarenta o más estudiantes— y le puso un candado muy estricto, la guarda AFP-01. Esa regla establece que la baja en estudiantes por docente solo puntúa si la escuela perdió al menos un quince por ciento de matrícula y no aumentó su dotación.

**A:** ¿Cuántos falsos positivos evitó ese candado?

**B:** Ochocientas treinta y nueve escuelas públicas. En setecientas sesenta y ocho la alerta se apagó por completo, sesenta quedaron en observación como casos borde y solo once siguieron críticas por las otras señales duras de caída de matrícula y cursos. Un detalle muy revelador del análisis es que la proporción de estudiantes PIE es casi igual en las escuelas resguardadas —mediana treinta y dos coma tres por ciento— y en las críticas —treinta y cinco por ciento—. Lo que las separa no es cuánto PIE tienen, sino la trayectoria conjunta de alumnos y planta docente.

**A:** Una vez aplicado ese filtro, ¿cuántas escuelas públicas quedan realmente en situación crítica?

**B:** Trescientas treinta y una escuelas públicas, que equivalen al nueve coma nueve por ciento de las elegibles, y acumulan sesenta y dos mil setecientos ochenta y nueve cupos proxy. Conviene definir bien ese término: un cupo proxy es la diferencia entre el promedio de los tres mejores años de matrícula de la escuela entre 2015 y 2025 y su matrícula actual de 2026. Cuenta estudiantes que ya no están, no salas vacías ni metros cuadrados disponibles, porque el Ministerio de Educación no publica planos ni superficie.

---

## Movimiento 2 · Un país partido y 154 prioridades evaluadas por camino real

**A:** Nueve coma nueve por ciento suena moderado como promedio nacional. ¿Se reparte de forma pareja por el país?

**B:** Para nada. El promedio esconde un país territorialmente partido de norte a sur. En el Norte Grande la caída crítica casi no existe: Tarapacá registra cero escuelas públicas críticas y cero casos borde sobre cuarenta y dos elegibles; Arica y Parinacota y Antofagasta tienen apenas una escuela crítica cada una. En cambio, de Atacama al sur ninguna región baja del cuatro coma nueve por ciento. Biobío lidera con diecinueve coma cuatro por ciento —sesenta y nueve escuelas críticas—, seguida por Los Lagos con quince coma ocho, Aysén con trece coma dos, Metropolitana con doce coma uno y Magallanes con once coma cuatro. Solo cuatro regiones —Metropolitana, Biobío, Los Lagos y Valparaíso— concentran el setenta y tres por ciento de los cupos proxy públicos.

**A:** Si el problema se concentra en las regiones grandes, el riesgo de un ranking nacional es que las regiones pequeñas desaparezcan del mapa.

**B:** Por eso el listado corto del estudio combina hasta cinco escuelas críticas por región con todas las que superan el percentil noventa y cinco regional. Así llega a ciento cincuenta y cuatro escuelas públicas en ochenta comunas, que suman treinta y cuatro mil ciento treinta y ocho cupos proxy. Además, el artículo puso a prueba qué pasa si cambias los pesos del índice o la ventana de años: entre sesenta y una y sesenta y tres de setenta y cuatro escuelas del Top cinco regional se mantienen, con un índice de coincidencia Jaccard entre cero coma siete cero uno y cero coma siete cuatro uno.

**A:** Bien, ya tenemos las ciento cincuenta y cuatro escuelas. ¿Y qué muestra el cruce con rutas viales reales? Porque en papel, mirando círculos en línea recta, mover estudiantes a otra escuela siempre parece más sencillo de lo que es en terreno.

**B:** Justamente ese es uno de los resultados más sólidos del estudio. Al usar ruteo vial real con Valhalla sobre OpenStreetMap —considerando ríos, cerros, carreteras y desvíos, con una circuidad mediana de uno coma treinta y nueve veces la línea recta—, veintidós de las ciento cincuenta y cuatro escuelas cambiaron de categoría. Eso es un catorce coma tres por ciento del total. Por ejemplo, en Cañete la Escuela García Hurtado pasa de cuatro coma cinco kilómetros en línea recta a seis coma seis por camino, y pasa automáticamente a protección rural.

**A:** ¿Cómo queda entonces el mapa de las cinco rutas indicativas?

**B:** La vía más frecuente no es cerrar ni trasladar: es la Ruta dos de uso compartido sin cerrar, con sesenta y siete escuelas y veintidós mil quinientos veintitrés cupos proxy, como el Colegio República Argentina en Rancagua con quinientos veinticinco alumnos. Le siguen veintinueve escuelas en Ruta tres para evaluar reconversión con la comunidad, veintiséis en Ruta uno con una receptora gratuita cercana, veinticinco en protección rural —sin alternativa gratuita a cinco kilómetros por camino o ubicadas en islas, como la Escuela Rural San Francisco en Isla Meulín— y siete en evaluación técnica residual. Y atención a este filtro adicional: si en las cincuenta y cinco escuelas con traslado potencial exiges que la escuela receptora sea estrictamente pública —sin depender de colegios particulares subvencionados— y descartas las que tienen resguardos comunitarios como el Programa 4 a 7, PIE alto o planta fija, solo quedan diecisiete escuelas en todo el país, y apenas cinco en Ruta tres.

---

## Movimiento 3 · Brecha de cuidados, objeción BIP 2024–2027 y secuencia SNAC

**A:** Aquí entra la segunda mitad del relato: los cuidados. Al cruzar esas ciento cincuenta y cuatro escuelas con el Mapa de Cuidados oficial, ¿qué falta realmente?

**B:** Usando las capas oficiales del corte 2023–2024 —setecientos veintinueve ELEAM, ciento veintisiete centros diurnos CEDIAM validados y treinta y cuatro Centros Comunitarios de Cuidados en cartera—, setenta y dos de las ciento cincuenta y cuatro escuelas, un cuarenta y seis coma ocho por ciento, quedan sin cobertura diurna cercana. En las veinticinco escuelas rurales protegidas el traslape es total: las veinticinco superan cinco kilómetros al CEDIAM más cercano y veintiuna están en comunas sin ningún ELEAM. Y hay una alerta clave: dieciséis de las ciento cincuenta y cuatro escuelas ya alojan el Programa 4 a 7 de cuidado infantil vespertino, como la Escuela República de Francia en Arica. Si trasladas sin mirar, puedes romper una red de cuidados que ya funciona.

**A:** Espera un segundo, déjame hacer de abogado del diablo. El Mapa de Cuidados oficial que usa el artículo está congelado en 2023–2024. Estamos a fines de 2026. ¿No podría ser que los proyectos de inversión pública aprobados en los últimos tres años —jardines infantiles, nuevos ELEAM, nuevos CEDIAM, los convenios de Chile Cuida— ya hayan cerrado buena parte de esa brecha?

**B:** Es la objeción más legítima que se le puede hacer al mapa, y el artículo la contrastó directamente contra el Banco Integrado de Proyectos del Ministerio de Desarrollo Social y Familia al 30 de noviembre de 2026: casi sesenta mil filas de inversión pública para 2024 a 2027 cruzadas por comuna sobre las ochenta comunas del listado corto. El resultado parte la respuesta en dos.

**A:** ¿En qué sí cambia el panorama y en qué no?

**B:** En personas mayores, el BIP no cierra la brecha. En las treinta y seis comunas sin ELEAM del corte 2023–2024 aparecen solo dos iniciativas aprobadas o financiadas —San Ignacio en ejecución y Coyhaique en diseño— y ambas son reposiciones de hogares existentes: cero recintos nuevos. En las treinta y siete comunas sin CEDIAM aparece apenas un proyecto financiado, en Villa Alegre, y solo dos en las cincuenta comunas sin cobertura diurna. Los dieciséis Condominios de Viviendas Tuteladas y tres centros comunitarios de adulto mayor que sí aparecen en el BIP son apoyo habitacional o social, no centros diurnos clínicos ni residencias de larga estadía.

**A:** ¿Y dónde sí apareció una cartera fuerte en el BIP?

**B:** En primera infancia. El BIP registra ciento treinta y una iniciativas aprobadas o financiadas de jardines infantiles y salas cuna en cuarenta y seis de las ochenta comunas, incluidas cincuenta y dos obras de nueva capacidad —construcción, habilitación o ampliación— en treinta y tres comunas. Eso significa que antes de proponer instalar una sala cuna en una escuela con menos alumnos, hay que revisar esa cartera BIP para no duplicar inversión pública.

**A:** ¿Y qué pasa con los programas del Sistema Nacional de Apoyos y Cuidados que no pasan por el BIP, como la Red Local PRLAC y los Centros Comunitarios de Cuidados?

**B:** Ahí sí hubo una expansión fuerte en 2025 y 2026 que todavía no tiene padrón georreferenciado abierto. Los Centros Comunitarios de Cuidados que impulsa el MINVU junto al Ministerio de Desarrollo Social superaron los setenta y seis recintos inaugurados rumbo a la meta de cien, aunque en el BIP tradicional figuran en cero. Y mediante la Resolución número dos de enero de 2026, la Red Local PRLAC creció desde doscientas quince comunas de continuidad en 2025 —cerca de treinta y siete mil hogares— hasta una proyección de trescientas nueve comunas en 2026. Pero aquí hay una distinción técnica fundamental: PRLAC entrega atención domiciliaria, no construye centros diurnos ni residencias. Por tanto, no cierra la brecha física de recintos, aunque sí deja obsoleta la vieja separación entre estar dentro o fuera de las ciento cuarenta comunas de Chile Cuida y multiplica las contrapartes municipales con las que coordinar uso compartido.

**A:** Con todo eso sobre la mesa —y con la Ley 21.805 del SNAC recién publicada en febrero de 2026, donde Educación tiene asiento formal en el Comité Interministerial—, ¿cuál es la secuencia concreta que propone el artículo?

**B:** Tres pasos ordenados de menor a mayor riesgo. Primero, auditar los noventa y dos registros de salida recientes —sesenta y tres salidas provisionales de 2026 y veintinueve cierres de 2025— que quedaron fuera del filtro activo, para identificar edificios realmente desocupados sin mover a ningún estudiante. Segundo, en escuelas activas, priorizar uso compartido en primer piso con accesos segregados —como hacen las escuelas-complejo en Corea del Sur— para centros comunitarios, CEDIAM, salas cuna o Programa 4 a 7, en lugar de intentar convertir escuelas de dos o más pisos en residencias ELEAM 24/7, que enfrentan normas muy exigentes de ascensores, evacuación y accesibilidad bajo el Decreto Supremo 20/2021 del Ministerio de Salud vigente desde octubre de 2025. Y tercero, resolver la habilitación jurídica patrimonial, porque casi la mitad de las escuelas públicas activas —el cuarenta y siete coma nueve por ciento— ya depende de un Servicio Local de Educación Pública bajo la Ley 21.040, con fiscalización de Contraloría y consulta indígena del Convenio 169 donde corresponda.

---

## Cierre

**A:** Incluso en Japón, con veinte años de experiencia y un portal nacional para reutilizar escuelas cerradas, casi el veinte por ciento de los edificios aún en pie sigue sin uso definido. La conclusión del artículo es modesta pero práctica: los datos abiertos no reemplazan la visita en terreno ni el acuerdo con las comunidades, pero permiten ganar tiempo antes de un cierre improvisado.

**B:** Exactamente. Si quieren revisar las cifras de las dieciséis regiones, descargar los CSV abiertos de las ciento cincuenta y cuatro escuelas y de las ciento cincuenta y ocho iniciativas del BIP, o explorar su propia comuna en el mapa interactivo, todo está disponible en tres cucharadas punto ce ele.

**A:** Esta cápsula de audio fue generada con voces sintéticas a partir de la quinta parte de la serie sobre educación en Chile publicada en tres cucharadas punto ce ele.
