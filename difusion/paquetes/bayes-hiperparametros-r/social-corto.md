# Redes cortas — Hilo 4 + 2 adaptado por plataforma (Bluesky, Mastodon, X)

Regla aplicada: una idea por publicación, imagen o gráfico en la primera, enlace en la última, texto alternativo explícito para Mastodon y redacción diferenciada por plataforma.

---

## 1. Bluesky (EN — comunidad #RStats / #tidymodels)

**Imagen adjunta en 1/6:** `assets/images/bayes-hiperparametros-r/fig1-race-en-light-desktop.png`
**Alt-text:** `Line chart comparing five hyperparameter tuners in R across 50 evaluations and 10 seeds on LightGBM. All five median curves drop into the 1-SE tie band before trial 15 and finish 0.007 RMSE apart.`

- **1/6:** I started convinced Bayesian optimisation tunes models more robustly than random search. So I raced 5 tuners in R (`tidymodels` + `mlr3mbo`) across 12,500 LightGBM fits on 91,578 households from Chile's public Social Registry—and my premise had to be qualified hard. #RStats #tidymodels
- **2/6:** Before tuning a single knob, auditing the equation caught a mechanical rule flag (`MEDIOS_ACTIVOS`) worth +0.041 Kendall's tau-b—4× to 10× more than all hyperparameter tuning combined. No optimiser warns you about a circular feature.
- **3/6:** Inside CV, Bayes aimed 67.0% of its trials into the good zone vs. 18.3% for random/LHS. Yet a 156-cell brute-force 2-D slice showed a wide plateau (23.7% of the board) where learning rate alone carries 92.5% of importance.
- **4/6:** Out of sample (Dec 2025 holdout + Jun 2026 wave), switching from linear econometrics to tuned LightGBM cut bracket-40 omissions by 13–17 per 1,000 households (+0.031 to +0.033 tau-b). Among the five tuners, no pair involving Bayes separated across 10 seeds (Wilcoxon p ≥ 0.10).
- **5/6 (glassbox):** Opening the winning model with exact native LightGBM TreeSHAP (`type = "contrib"`) showed labour & human capital (48.9%) and demographics & care (33.9%, female headship #4) drive the proxy means test—while two real households show why observables-only targeting still misses ~239/1,000.
- **6/6 (CTA + límite):** One tabular dataset with low tunability doesn't settle every case—Bayes still shines on slow fits and narrow valleys. Full write-up, 1080p animations & reproducible R code (`./run_all.sh`): https://3cucharadas.cl/en/mlops/bayes-hiperparametros-r/?utm_source=bluesky&utm_medium=social&utm_campaign=bayes_hpo_r

---

## 2. Mastodon (ES — comunidad técnica / datos abiertos, con alt-text obligatorio)

**Imagen adjunta en 1/6:** `assets/images/bayes-hiperparametros-r/fig5-models-es-light-desktop.png`
**Alt-text (obligatorio en Mastodon):** `Gráfico de puntos comparando la tau-b de Kendall fuera de muestra en diciembre de 2025 y junio de 2026 para modelos lineales econométricos, LightGBM sin afinar y afinado por cinco estrategias, más el diagnóstico con la bandera de activos de alto valor. El salto grande ocurre al pasar de modelos lineales a árboles impulsados; los cinco afinadores quedan superpuestos.`

- **1/6:** Puse a prueba en R mi propia convicción de que la optimización bayesiana afina modelos mejor que buscar al azar. Corrí 5 afinadores × 10 semillas × 50 intentos × 5 folds (12.500 ajustes de LightGBM) sobre la muestra abierta del Registro Social de Hogares de Chile (BIDAT, CC BY). #RStats #DatosAbiertos #MLOps
- **2/6:** Primer hallazgo (y recordatorio de higiene): una sola columna ligada a la regla administrativa oficial (`MEDIOS_ACTIVOS`) pesó +0,041 de tau-b, entre 4 y 10 veces más que toda la búsqueda de hiperparámetros. Ningún afinador te avisa que tu ecuación tiene un atajo.
- **3/6:** Segundo hallazgo: Bayes sí aprovecha su mapa y mete 67,0 % de sus intentos en la meseta buena frente a 18,3 % sin memoria. Pero el terreno es tan ancho —y la velocidad de aprendizaje concentra 92,5 % de la importancia— que todos los métodos llegan antes del intento 15.
- **4/6:** Fuera de muestra (dic. 2025 y seis meses después en jun. 2026), el salto real vino de cambiar de econometría lineal a árboles (+0,031 a +0,033 tau-b; 13 a 17 hogares menos omitidos en tramo 40 por cada 1.000). Entre los cinco afinadores, ningún par con Bayes se separó (Wilcoxon p ≥ 0,10).
- **5/6:** Al abrir el mejor modelo con TreeSHAP exacto y LIME (sin afirmar causalidad), trabajo y capital humano explican 48,9 % de la atribución y demografía y cuidados 33,9 %. Además apareció un fallo instructivo de LIME tabular al perturbar variables correlacionadas generando vecinos imposibles.
- **6/6:** Bayes sigue siendo gran herramienta cuando cada ajuste demora horas y el valle es estrecho; con ajustes rápidos y núcleos libres, un hipercubo latino empata fuera de muestra. Post completo, videos HD y código reproducible en R: https://3cucharadas.cl/mlops/bayes-hiperparametros-r/?utm_source=mastodon&utm_medium=social&utm_campaign=bayes_hpo_r

---

## 3. X (ES — formato ágil, datos y política pública)

**Imagen adjunta en 1/6:** `assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-es-light-desktop.png`
**Alt-text:** `Comparación estilo Titanic de contribuciones TreeSHAP y LIME para dos hogares reales del tramo 40 del RSH: Caso A acertado (27,18 puntos) frente a Caso C excluido por el modelo (53,16 puntos).`

- **1/6:** ¿De verdad conviene afinar modelos con optimización bayesiana en vez de buscar al azar? Lo sometí a prueba en R con 12.500 ajustes de LightGBM sobre 91.578 hogares de la muestra pública del RSH (BIDAT). Los números obligaron a matizar mi premisa 👇
- **2/6:** Antes de tocar perillas: una sola bandera administrativa (`MEDIOS_ACTIVOS`) movió +0,041 puntos de tau-b —entre 4 y 10 veces más que cualquier afinador. Auditar la ecuación siempre paga más que afinar.
- **3/6:** En la carrera de 5 afinadores (`tidymodels` + `mlr3mbo`), Bayes acertó 67,0 % de sus tiros en la zona buena vs. 18,3 % al azar. Pero como la velocidad de aprendizaje concentra 92,5 % de la importancia en una meseta ancha, fuera de muestra empataron en las 10 semillas (Wilcoxon p ≥ 0,10).
- **4/6:** Lo que SÍ movió la aguja: pasar de regresión lineal / logit ordenado a árboles impulsados bajó las omisiones del tramo 40 de 256 a 238–239 hogares por cada 1.000 en diciembre (y 23–30 menos en junio).
- **5/6:** Al abrir el ganador con TreeSHAP y LIME sobre dos hogares reales del tramo 40, se ve por qué un PMT acierta con un adulto mayor sin empleo (27,18) y deja fuera a un trabajador extranjero en pieza arrendada (53,16) cuando no observa ingresos.
- **6/6:** Bayes brilla en modelos lentos y valles estrechos; en tablas rápidas con núcleos libres, un hipercubo latino llega al mismo piso. Si quieres probarlo en tus propios datos, todo el código R y las URLs de BIDAT están abiertos aquí: https://3cucharadas.cl/mlops/bayes-hiperparametros-r/?utm_source=x&utm_medium=social&utm_campaign=bayes_hpo_r
