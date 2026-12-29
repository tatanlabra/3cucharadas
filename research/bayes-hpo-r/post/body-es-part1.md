{% include post-takeaway.html
  lang="es"
  gloss_hint=true
  lead="Puse a prueba mi propia convicción —que la optimización bayesiana afina modelos de forma más robusta que buscar al azar— usando la muestra pública del Registro Social de Hogares (RSH) de Chile. En R corrí cinco estrategias durante 12.500 ajustes de LightGBM, evalué sus ganadores fuera de muestra y seis meses después, y abrí el mejor modelo con TreeSHAP exacto y LIME. Cambiar de econometría lineal a árboles impulsados mejora mucho el ordenamiento (+0,031 a +0,033 puntos de tau-b en diciembre, unos 13 a 17 hogares del tramo 40 menos omitidos por cada 1.000), mientras que entre afinadores (*hyperparameter tuners*) Bayes logra una ventaja diminuta en validación cruzada (0,005 a 0,007 puntos de error) que no produce un ganador consistente entre las 10 semillas fuera de muestra."
  c1="**La base y la ecuación:** presento la muestra pública del RSH en BIDAT (módulos de ocupación, educación, cuidados y vivienda), fijo la ecuación de *proxy means test* y muestro por qué una sola bandera administrativa pesa +0,041 puntos de tau-b."
  c2="**La carrera en R:** 5 estrategias × 10 semillas × 50 pruebas × 5 folds (2.500 evaluaciones válidas, 12.500 ajustes). Bayes metió 67,0 % de sus intentos en la zona buena frente a 18,3 % sin adaptación, pero esa meseta es tan ancha que todos llegan rápido."
  c3="**Tribunal y caja de cristal:** fuera de muestra ningún par con Bayes se separa entre las 10 semillas (Wilcoxon p ≥ 0,10). Al abrir el mejor modelo con TreeSHAP y LIME, trabajo y capital humano (48,9 %) más demografía y cuidados (33,9 %) dominan la señal, y dos hogares reales revelan por qué el PMT acierta o excluye."
%}

Imagina que preparas una cazuela (caldo) cara y solo tienes presupuesto para probar 50 combinaciones de sal, fuego, tiempo y especias. Si armas una tabla completa con todas las combinaciones posibles (una **grilla factorial completa**), el presupuesto se agota antes de empezar. Si lanzas combinaciones al azar (una **búsqueda aleatoria**), cubres rápido el terreno pero olvidas lo que acaba de salir mal. La {% include gloss-term.html lang="es" term="optimización bayesiana" def="Estrategia secuencial que usa las pruebas ya hechas para construir un mapa probabilístico del error y decidir qué combinación conviene probar a continuación." example="Tras probar 10 combinaciones, estima en qué zona el error sería menor y en qué zona todavía tiene mucha duda antes de entrenar el siguiente modelo." %} propone una salida más ordenada: después de cada prueba dibuja un mapa mental de dónde cree que está el mejor resultado y dónde todavía está a ciegas, y usa ese mapa para elegir el intento siguiente.
{: .text-justify}

En junio publiqué la [primera entrega sobre hiperparámetros con Bayes]({{ "/mlops/bayes-hiperparametros/" | relative_url }}) en Python y prometí una segunda parte sobre datos reales. Aquí está esa segunda parte, reescrita por completo en R con {% include gloss-term.html lang="es" term="tidymodels" def="Conjunto de paquetes de R que comparten una misma sintaxis para preprocesar datos, especificar modelos, remuestrear, afinar hiperparámetros y calcular métricas." example="Con tune_bayes() puedo correr optimización bayesiana sobre cualquier modelo casi igual que una grilla común." %} (tune 2.1.0, finetune, bonsai y LightGBM) y con mlr3mbo como contraste independiente. Partí convencido de que afinar modelos con Bayes era, por diseño, más robusto que buscar al azar o repartir puntos en un rango. Al someter esa premisa a cinco hipótesis explícitas —con resguardos estrictos de validación cruzada y sin folds caídos[^nota-resguardo]—, los datos me obligaron a matizarla a fondo. Y al abrir después el modelo ganador con herramientas de interpretabilidad, apareció algo todavía más útil que la carrera de {% include gloss-term.html lang="es" term="afinadores (hyperparameter tuners)" def="Algoritmos de búsqueda automática que prueban combinaciones de hiperparámetros —las perillas externas que gobiernan cómo aprende un modelo, como la velocidad de aprendizaje o la profundidad de cada árbol— para encontrar la configuración con menor error en validación." example="En este experimento comparo cinco afinadores: búsqueda aleatoria, hipercubo latino, optimización bayesiana con proceso gaussiano, recocido simulado y optimización bayesiana con bosque." %}: una radiografía concreta de cuánto permite explorar hoy la muestra pública del Registro Social de Hogares de Chile. Como el resultado depende de la geometría de cada problema, te dejo desde ya la invitación abierta a **replicar esta prueba en tus propios casos de uso** para sumar evidencia sobre cuándo paga realmente optimizar con Bayes.
{: .text-justify}

Todo el código, el entorno reproducible en conda y los checksums SHA-256 de las bases públicas viven en el [repositorio del proyecto](https://github.com/tatanlabra/3cucharadas/tree/main/research/bayes-hpo-r).
{: .text-justify}

---

## Cucharada 1: la muestra pública del RSH y la ecuación que estimo

Antes de elegir un algoritmo de búsqueda hay que conocer a fondo la base y responder una pregunta sustantiva: **¿qué relación económica y de política pública trato de estimar?** Si la ecuación está mal planteada o esconde una circularidad, el afinador más ingenioso solo aprende más rápido a explotar un atajo.
{: .text-justify}

### Qué trae la muestra estadística del Registro Social de Hogares en BIDAT

Para quienes leen desde fuera de Chile —o para quienes trabajan con datos sociales y todavía no la han abierto—, el **Registro Social de Hogares (RSH)** es la columna vertebral administrativa con la que el Estado chileno caracteriza socioeconómicamente a millones de hogares para focalizar transferencias, subsidios y apoyos sociales. A través del portal abierto [BIDAT](https://bidat.gob.cl/), el Ministerio de Desarrollo Social y Familia publica periódicamente una **muestra estadística estratificada del 1 %** de los hogares del registro bajo licencia libre CC BY: aquí uso la [muestra de diciembre de 2025](https://bidat.gob.cl/details/ficha/dataset/registro-social-de-hogares-muestra-diciembre-2025) (171.032 personas agrupadas en 91.578 hogares, junto a su [diccionario oficial actualizado](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/df71a718-d849-4c2b-8cb5-c69585b44a58/resource/bd0c4817-8fd3-43be-9d9e-388c7be99bda/download/diccionario_rsh_muestra_actualizada.csv)) y la [muestra de junio de 2026](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/f78246ba-c9ae-42a7-b4c0-94c36b41738e) (170.842 personas en 91.782 hogares[^mdsf2026]). Cada fila corresponde a una persona con un identificador ficticio individual y otro de grupo familiar, de modo que cualquier investigador puede reconstruir en segundos la composición exacta de cada hogar y estudiar dinámicas intrafamiliares sin exponer identidades.
{: .text-justify}

Lo más valioso de esta muestra pública es que conserva **variables seleccionadas de varios módulos clave del formulario real del RSH**, convirtiéndola en un laboratorio abierto de primera línea para política pública y econometría aplicada. Incluye variables de **ocupación y educación** (situación laboral de cada persona, años de escolaridad de 0 a 21, nivel educativo alcanzado y asistencia escolar), un indicador agregado de **cuidados, discapacidad y dependencia** (presencia de discapacidad, dependencia o necesidades educativas especiales, que al cruzarse con niños pequeños, adultos mayores y empleo permite estudiar cargas de cuidado dentro del hogar), variables clave de **vivienda y servicios básicos** (tipo de vivienda —casa, departamento, pieza dentro de una vivienda o vivienda precaria—, tenencia del sitio y de la vivienda, condición de principal ocupante, dormitorios ocupados, fuente y distribución de agua y sistema de baño), además de demografía básica (edad en ocho tramos, sexo, parentesco, nacionalidad y pertenencia a pueblos originarios) y territorio (las 16 regiones y zona urbana o no urbana). Por resguardo de privacidad, la muestra omite direcciones y montos de ingreso, pero entrega el tramo oficial de {% include gloss-term.html lang="es" term="Calificación Socioeconómica (CSE)" def="Tramo oficial que usa el Estado de Chile para focalizar beneficios sociales: va desde el tramo 40 (mayor vulnerabilidad relativa) hasta el tramo 100 (menores carencias), calculado a partir de ingresos administrativos y autorreportados, necesidades del hogar y evaluación de medios." example="Un hogar en el tramo 40 pertenece al grupo de mayor vulnerabilidad según la calibración nacional y califica para la mayoría de las transferencias." %}, numerados del 40 al 100 (40, 50, 60, 70, 80, 90 y 100).
{: .text-justify}

### La forma funcional: de la regla oficial del Estado a un *proxy means test*

La metodología oficial del Ministerio (MDSF 2024[^mdsf2024]) construye el tramo mediante una regla explícita: suma los ingresos laborales, de pensiones y de capital de los adultos del hogar (con reglas específicas y excepciones administrativas), divide ese total por un índice de necesidades (que crece con el tamaño del hogar y con factores como edad, discapacidad o dependencia) y asigna un tramo inicial, sobre el cual aplica una **evaluación de medios** (vehículos, bienes raíces, cotizaciones de salud o colegiaturas de alto valor) que puede fijar pisos superiores o ubicar directamente en el tramo 100 cuando concurren dos o más medios de muy alto valor. Intentar reconstruir ese ordenamiento mirando únicamente características observables del hogar —sin ver el ingreso— tiene un nombre clásico en economía del desarrollo y políticas sociales: es un {% include gloss-term.html lang="es" term="proxy means test (PMT)" def="Método estadístico de focalización que estima el bienestar o ingreso de un hogar a partir de características fáciles de observar (vivienda, escolaridad, bienes, demografía) cuando el ingreso real no se observa o es difícil de verificar." example="En programas de transferencias en América Latina y África se usa una regresión sobre activos y vivienda para ordenar hogares cuando falta el ingreso formal." %}.
{: .text-justify}

<div class="editorial-equation">
  <p><strong>Forma funcional conceptual y especificación a estimar (nivel hogar <em>h</em>):</strong></p>
  <p class="editorial-equation__formula">Regla oficial observada por el Estado: &nbsp; CSE<sub>h</sub> = T( Ingreso<sub>h</sub> / Necesidades<sub>h</sub> ; Medios<sub>h</sub> )</p>
  <p class="editorial-equation__formula">Ecuación PMT estimada sin ingreso: &nbsp; y<sub>h</sub> = f( D<sub>h</sub> , E<sub>h</sub> , V<sub>h</sub> , T<sub>h</sub> ) + ε<sub>h</sub></p>
  <ul>
    <li><strong>Objetivo (y<sub>h</sub>):</strong> punto medio porcentual del tramo CSE (20, 45, 55, 65, 75, 85 y 95), evaluado fuera de muestra por ordenamiento (tau-b) y omisión en el tramo 40.</li>
    <li><strong>Cuatro bloques observables de política pública (34 atributos, sin Medios<sub>h</sub>):</strong> demografía, género y cuidados/dependencia (<strong>D<sub>h</sub></strong>, 15 atributos), trabajo y capital humano (<strong>E<sub>h</sub></strong>, 8 atributos), vivienda y servicios básicos (<strong>V<sub>h</sub></strong>, 9 atributos) y territorio (<strong>T<sub>h</sub></strong>, 2 atributos).</li>
    <li><strong>Tres especificaciones en competencia para f(·):</strong> una recta aditiva econométrica —<strong>ŷ<sub>h</sub> = β<sub>0</sub> + β<sub>D</sub>′D<sub>h</sub> + β<sub>E</sub>′E<sub>h</sub> + β<sub>V</sub>′V<sub>h</sub> + β<sub>T</sub>′T<sub>h</sub></strong> (OLS y <em>elastic net</em>, con efectos marginales constantes)—, un <strong>logit ordenado</strong> que modela los <em>log-odds</em> acumulados de los siete tramos con efectos no lineales sobre las probabilidades (convertidas luego a percentil esperado), y un ensamble de árboles impulsados —<strong>ŷ<sub>h</sub> = φ<sub>0</sub> + Σ<sub>m=1..500</sub> η · g<sub>m</sub>(D<sub>h</sub>, E<sub>h</sub>, V<sub>h</sub>, T<sub>h</sub>)</strong>—, que aprende umbrales no lineales e interacciones automáticas reguladas por sus hiperparámetros (como la velocidad de aprendizaje <strong>η</strong> y la profundidad de cada árbol <strong>g<sub>m</sub></strong>).</li>
    <li><strong>Sentido de política pública del residuo (ε<sub>h</sub>):</strong> mezcla todo lo que la ecuación observable no logra capturar —ingresos no observados, informalidad, choques recientes, factores omitidos, especificación imperfecta y posibles errores de medición—. Ningún PMT elimina ε<sub>h</sub>, y de ahí brota la omisión de hogares clasificados en el tramo 40 bajo cobertura fija que mediré en la Cucharada 3 (nota: la elegibilidad efectiva varía según cada programa social).</li>
  </ul>
</div>

Plantear la ecuación así hace que el ejercicio tenga sentido económico y no solo estadístico. Primero, conecta directamente con décadas de literatura sobre focalización mediante variables proxy (Grosh y Baker 1995[^grosh1995]), sus errores conocidos de exclusión (Brown, Ravallion y van de Walle 2018[^brown2018]) y el debate sobre cuánto aporta pasar de modelos lineales a aprendizaje automático validado fuera de muestra (McBride y Nichols 2018[^mcbride2018]). Segundo, dialoga con la historia institucional de Chile, que dejó un instrumento basado en capacidad estimada de generar ingresos —la Ficha de Protección Social— precisamente al transitar al RSH en enero de 2016 (Gobierno de Chile 2015[^gobcl2015]). Tercero, traza desde el primer minuto el límite epistémico: **esta ecuación no identifica efectos causales ni mide "vulnerabilidad verdadera"**; estima cuánto del ordenamiento oficial por ingresos queda reflejado en la estructura laboral, educativa, de cuidados y habitacional del hogar.
{: .text-justify}

Dos detalles prácticos ayudan a leer todas las cifras que siguen. El tramo 40 concentra al **50,9 %** de los hogares de diciembre de 2025 (y al 53,4 % en junio de 2026), porque "40 %" refleja una calibración nacional y no un corte interno del registro, donde los hogares de menores ingresos están sobrerrepresentados. Además, entrené los modelos minimizando un error continuo y suave —la {% include gloss-term.html lang="es" term="raíz del error cuadrático medio (RMSE)" def="Promedio de qué tan lejos quedan las predicciones del valor real, penalizando más los errores grandes; aquí se mide en puntos de percentil del tramo." example="Un RMSE de 21 puntos significa que el error típico al estimar el percentil del hogar ronda esa magnitud." %} sobre el punto medio del tramo—, pero juzgué el resultado con tres indicadores cercanos a una decisión de focalización: la {% include gloss-term.html lang="es" term="tau-b de Kendall" def="Medida de concordancia de rangos entre -1 y 1: indica qué tan bien un modelo ordena pares de hogares respecto de su tramo real (1 es orden perfecto y 0 indica ausencia de concordancia neta)." example="Una tau-b de 0,49 significa que los pares ordenados correctamente superan ampliamente a los invertidos." %}, el área bajo la curva ROC (AUC) para identificar al tramo 40 y un indicador diagnóstico en hogares reales: **cuántos hogares oficialmente clasificados en el tramo 40, de cada 1.000, quedan fuera** al seleccionar exactamente el mismo cupo total que existe en ese tramo (cobertura fija; la elegibilidad efectiva depende de cada beneficio).
{: .text-justify}

```r
# Una fila por hogar (FOLIOF): tramo y vivienda son constantes dentro de cada hogar
h <- p[, .(
  tramo = first(TRAMO_CSE), n_pers = .N,
  n_working = sum(TRABAJO == 1), n_disab = sum(DISC_DEP_NEE == 1),
  school_max = max(ESCOLARIDAD, na.rm = TRUE),
  school_head = ESCOLARIDAD[PARENTESCOID == 1][1],
  dwelling_type = first(TIPOVIVIENDA), sanitation = first(SISTEMABANO),
  bedrooms = first(DORMITORIOSOCUPADOS), region = first(C_REGION)
  # ... 34 atributos observables (64 predictores tras dummies y agrupación < 0,1 %)
), by = FOLIOF]
h[, percentile_mid := c(`40` = 20, `50` = 45, `60` = 55, `70` = 65,
                        `80` = 75, `90` = 85, `100` = 95)[as.character(tramo)]]
```

### La regla administrativa que saqué de la ecuación antes de tocar una sola perilla

La muestra pública incluye una columna binaria que marca si el hogar posee al menos un activo de alto o muy alto valor (`MEDIOS_ACTIVOS`, el componente `Medios_h` de la fórmula oficial). Al cruzarla por tramo apareció una pista imposible de ignorar: su promedio es **exactamente 0,000 en los tramos 40 y 60**, y positivo en los tramos 50, 70, 80, 90 y 100 (incluidos 136 hogares del tramo 100 en diciembre), tal como produce la evaluación oficial de medios al fijar pisos superiores o ubicar directamente en el tramo 100 cuando concurren dos o más medios de muy alto valor (MDSF 2024[^mdsf2024]). Aunque esa marca existe en el trámite real, meterla dentro de la ecuación PMT introduce directamente una pieza mecánica de la regla objetivo en los predictores. La retiré de todos los modelos principales y la dejé aparte como diagnóstico.
{: .text-justify}

{: .table-caption}
**Tabla 1** — Incluir la bandera de activos de alto valor sube el ordenamiento mucho más que cualquier afinador (examen de diciembre de 2025, 18.319 hogares)

| Modelo | Sin bandera de activos (tau-b) | Con bandera de activos (tau-b) | Salto por la regla | Elegibles fuera por cada 1.000 |
| --- | ---: | ---: | ---: | ---: |
| Regresión lineal (OLS PMT) | 0,459 | 0,500 | +0,041 | baja de 256 a 234 |
| LightGBM por defecto (100 árboles) | 0,490 | 0,533 | +0,043 | baja de 240 a 220 |
{: .table--compact .table--scroll}

En diciembre de 2025, afinar los hiperparámetros de LightGBM agrega apenas entre 0,002 y 0,005 puntos de tau-b (y en junio de 2026 hasta cerca de 0,012 frente a un modelo sin afinar de 500 árboles). **Una sola columna ligada a la regla oficial pesa entre cuatro y diez veces más que toda la búsqueda de hiperparámetros.**
{: .text-justify}

{% include meme.html image_path="/assets/images/bayes-hiperparametros-r/xkcd-1838-machine-learning-742x877.png" ancho="742" alto="877" ancho_visible="371" alt="Viñeta de xkcd. Una persona pregunta: \"¿Este es tu sistema de aprendizaje automático?\". Otra, de pie con un remo sobre una pila de símbolos matemáticos, responde: \"Sí. Viertes los datos en esta gran pila de álgebra lineal y recoges las respuestas al otro lado\". \"¿Y si las respuestas están mal?\". \"Revuelve la pila hasta que empiecen a verse bien\"." caption="Afinar es revolver la pila; ningún remo avisa que la ecuación tiene un atajo." obra="Machine Learning" credito="xkcd n.º 1838, de Randall Munroe" fuente="https://xkcd.com/1838/" licencia="cc-by-nc-2.5" texto="Ningún optimizador advierte ese atajo: optimiza con el mismo entusiasmo una ecuación limpia y una circularidad." %}

### El punto de partida econométrico sin perillas

Dividí los 91.578 hogares de diciembre de 2025 en 80 % de entrenamiento (**73.259 hogares**) y 20 % de examen final (**18.319 hogares**), conservando la proporción exacta de los siete tramos del CSE. Dentro del 80 % fijé una única {% include gloss-term.html lang="es" term="validación cruzada de 5 folds" def="Procedimiento que parte los datos de entrenamiento en cinco bloques iguales: entrena cinco veces dejando un bloque fuera cada vez y promedia el error para evaluar cada configuración sin mirar el examen final." example="Cada una de las 50 configuraciones probadas en la carrera corresponde en realidad a cinco entrenamientos completos." %} compartida por todos los modelos y afinadores. Guardé además un segundo examen seis meses posterior: la muestra pública de **junio de 2026** (91.782 hogares; al ser anónima sin identificador longitudinal, la trato como una prueba fuera de tiempo con posible solapamiento parcial de hogares).
{: .text-justify}

Sobre esos datos estimé tres referencias econométricas: dos lineales aditivas —regresión lineal ordinaria (OLS PMT) y *elastic net* afinado en los mismos cinco folds sobre los 64 predictores normalizados— y un logit ordenado (62 predictores sin colinealidad exacta, al igual que OLS, convertido a percentil esperado). En estos datos, el *elastic net* eligió una penalización casi nula (0,0038) y empató a la regresión lineal hasta el tercer decimal (tau-b 0,4590 frente a 0,4589): con 73.259 hogares y 64 predictores, la regularización lineal prácticamente no alteró el ajuste. El paso lógico siguiente es liberar la forma funcional hacia árboles impulsados con interacciones —y poner a prueba cuánto importa cómo afino sus perillas.
{: .text-justify}

---

## Cucharada 2: cinco afinadores en la misma pista

### Cinco estrategias, un mismo presupuesto y diez repeticiones

Fijé LightGBM (Ke et al. 2017[^ke2017]) en 500 árboles y abrí seis hiperparámetros que gobiernan la forma funcional del ensamble: la **velocidad de aprendizaje** (el factor *η* que controla cuánto corrige cada árbol nuevo al anterior), la **profundidad máxima** de cada árbol (*g*<sub>m</sub>), el mínimo de hogares por hoja, la exigencia mínima para dividir una rama, la fracción de hogares muestreados por árbol y la cantidad de variables candidatas por corte (hasta el máximo uniforme de 64 verificable en los cinco folds). Cada estrategia recibió exactamente **50 intentos** —cada intento equivale a cinco ajustes en validación cruzada— y repetí toda la carrera **10 veces con distintas semillas** para separar patrones estables de golpes de suerte. En total sumaron **2.500 evaluaciones válidas** (2.395 combinaciones únicas, porque Bayes y {% include gloss-term.html lang="es" term="recocido simulado (simulated annealing)" def="Método iterativo de optimización inspirado en la metalurgia, donde un metal se calienta y se enfría lentamente para eliminar defectos y alcanzar un estado de mínima energía. Al inicio acepta saltos ocasionales hacia configuraciones peores para escapar de mínimos locales; al enfriarse, se concentra solo en mejoras." example="En finetune::tune_sim_anneal(), las primeras iteraciones aceptan vecinos arriesgados y las últimas refinan alrededor del mejor punto encontrado." %} parten desde los mismos 10 puntos iniciales de {% include gloss-term.html lang="es" term="hipercubo latino (Latin hypercube sampling, LHS)" def="Diseño de muestreo que reparte los puntos de una sola vez dividiendo cada hiperparámetro en intervalos iguales y asegurando que no queden zonas vacías ni puntos amontonados en una misma franja." example="Con 50 puntos en seis dimensiones, LHS cubre el rango completo de velocidad de aprendizaje de forma mucho más pareja que 50 sorteos independientes." %} en cada semilla) y 12.500 ajustes completos sin ningún fold caído.
{: .text-justify}

{: .table-caption}
**Tabla 2** — Los cinco competidores de la carrera (presupuesto fijo: 50 intentos × 5 folds por corrida)

| Estrategia | Cómo decide qué combinación probar | Implementación en R |
| --- | --- | --- |
| Búsqueda aleatoria | Sortea 50 combinaciones independientes dentro de los rangos definidos | `grid_random()` + `tune_grid()` |
| Hipercubo latino (LHS) | Reparte 50 puntos de una sola vez cubriendo de forma pareja cada dimensión | `grid_space_filling(type = "latin_hypercube")` |
| Optimización bayesiana (GP+EI) | Parte con 10 puntos LHS y propone 40 más guiada por un proceso gaussiano y mejora esperada | `tune::tune_bayes()` |
| Recocido simulado | Parte exactamente desde los mismos 10 puntos LHS y avanza con pasos locales controlados | `finetune::tune_sim_anneal()` |
| Optimización bayesiana con bosque (RF+EI) | Misma búsqueda secuencial bayesiana, usando un bosque aleatorio como mapa sustituto en vez de un proceso gaussiano | `mlr3mbo::bayesopt_ego` |
{: .table--compact .table--scroll}

Dejé fuera la grilla factorial completa de forma deliberada: con seis perillas, incluso probar apenas dos valores por cada una exige 64 combinaciones, más que todo mi presupuesto. Bergstra y Bengio (2012[^bergstra2012]) ya mostraron que el rival honesto de Bayes no es una grilla gigante, sino la búsqueda aleatoria al mismo costo. Sumé además mlr3mbo con un bosque aleatorio como sustituto para contrastar dos familias distintas de optimización bayesiana, no una sola implementación.
{: .text-justify}

Este fragmento muestra el núcleo de la carrera en tidymodels (la receta completa, los folds fijos y las compuertas de verificación están en el repositorio):
{: .text-justify}

```r
# Extracto de R/02_race.R (carga tidymodels, bonsai, rec, folds y MTRY_MAX desde R/00_setup.R)
spec <- boost_tree(trees = 500, learn_rate = tune(), tree_depth = tune(),
                   min_n = tune(), loss_reduction = tune(),
                   sample_size = tune(), mtry = tune()) |>
  set_engine("lightgbm", num_threads = 1, verbose = -1, seed = 1) |>
  set_mode("regression")
wf <- workflow(rec, spec)

params <- extract_parameter_set_dials(wf) |>
  update(learn_rate = learn_rate(c(-3, -0.5)), tree_depth = tree_depth(c(2L, 12L)),
         min_n = min_n(c(5L, 300L)), loss_reduction = loss_reduction(c(-6, 1)),
         sample_size = sample_prop(c(0.4, 1)), mtry = mtry(c(5L, MTRY_MAX)))

set.seed(seed)
lhs_10 <- grid_space_filling(params, size = 10, type = "latin_hypercube") |>
  mutate(across(c(tree_depth, min_n, mtry), ~ as.integer(round(.x)))) |>
  slice_sample(prop = 1)

init <- tune_grid(wf, folds, grid = lhs_10, metrics = metric_set(rmse))
bo <- tune_bayes(wf, folds, initial = init, iter = 40, param_info = params,
                 metrics = metric_set(rmse), objective = exp_improve(),
                 control = control_bayes(no_improve = Inf, seed = seed))
stopifnot(all(collect_metrics(bo)$n == 5L))  # compuerta dura: cero promedios parciales
```

Por debajo, la optimización bayesiana de tidymodels (tune 2.1.0, que reemplazó GPfit por GauPro[^nota-gaupro]) repite dos pasos en cada turno. Primero ajusta un {% include gloss-term.html lang="es" term="proceso gaussiano" def="Modelo sustituto probabilístico que estima no solo el error esperado en combinaciones todavía no probadas, sino cuánta incertidumbre existe en cada zona del mapa." example="Si ya probé velocidades 0,01 y 0,1, predice el error en 0,04 junto con una banda de duda." %} sobre los resultados ya medidos. Luego evalúa 5.000 combinaciones candidatas y elige la que maximiza la {% include gloss-term.html lang="es" term="mejora esperada (EI)" def="Regla de decisión que puntúa cada candidato combinando cuánto promete bajar el error actual y cuánta incertidumbre queda en esa zona." example="Una zona poco explorada con mucha duda puede ganarle a un punto conocido que solo promete bajar una milésima." %} (Jones, Schonlau y Welch 1998[^jones1998]; Kuhn y Silge 2022[^kuhn2022]). Si el mapa todavía es inestable con pocos puntos, el paquete salta temporalmente a una combinación alejada de todo lo ya probado para ganar información.
{: .text-justify}

### Qué ocurrió en la carrera: todos alcanzan el mismo piso antes del intento 15

<div class="editorial-guide">
  <p><strong>Qué observar en la Figura 1 (y su animación en modo cine):</strong></p>
  <ul>
    <li><strong>Las líneas solo bajan o se quedan planas:</strong> cada curva registra el <em>mejor</em> error encontrado hasta ese intento (mediana de 10 corridas). Más abajo es mejor.</li>
    <li><strong>La franja verde es una referencia descriptiva de cercanía:</strong> mide un error estándar individual de validación cruzada (0,061 puntos). Entrar ahí muestra qué tan cerca quedan todas las curvas del mejor piso observado.</li>
    <li><strong>Fíjate en el marcador de arriba a la derecha al reproducir la animación:</strong> en los primeros 10 intentos todas caen juntas dentro de la franja verde, y durante los 40 intentos siguientes la brecha entre la 1.ª y la 5.ª estrategia se achica hasta apenas <strong>0,007 puntos</strong>.</li>
  </ul>
</div>

⟦RACE_CINEMA⟧

BODY CONTINUES
