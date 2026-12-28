# LinkedIn — Copy nativo (ES + variante EN)

Regla aplicada: el valor completo va en el cuerpo nativo y el enlace se incluye dentro del cuerpo (no en el primer comentario). Adjuntar el carrusel nativo PDF: `difusion/paquetes/bayes-hiperparametros-r/linkedin/out/carrusel-linkedin.pdf`.

---

## Versión principal (Español — Chile, primera persona singular)

Partí convencido de que la optimización bayesiana afina modelos de forma más robusta que buscar al azar o repartir puntos en un rango.

Para no quedarme en la intuición, diseñé una carrera replicada en R (`tidymodels` + `mlr3mbo`) sobre la muestra pública del Registro Social de Hogares de Chile (91.578 hogares en diciembre de 2025 y 91.782 en junio de 2026, descargables libremente desde BIDAT):

- **5 afinadores (*hyperparameter tuners*):** búsqueda aleatoria, hipercubo latino, optimización bayesiana con proceso gaussiano (`tune_bayes`), recocido simulado y optimización bayesiana con bosque (`mlr3mbo`).
- **12.500 ajustes válidos de LightGBM** (10 semillas × 50 intentos × 5 folds, con compuerta dura de cero folds caídos).
- **Doble evaluación fuera de muestra** (muestra reservada de diciembre y corte seis meses después) + **caja de cristal** con TreeSHAP exacto y LIME.

Lo que realmente movió la aguja —en orden de magnitud—:

1. **Auditar la ecuación antes de afinar:** un solo indicador administrativo ligado a la regla oficial pesó +0,041 puntos de tau-b (cuatro a diez veces más que afinar hiperparámetros).
2. **Cambiar la forma funcional:** pasar de econometría lineal (OLS / logit ordenado) a árboles de gradiente (LightGBM) sumó +0,031 a +0,033 tau-b y bajó las omisiones del tramo 40 de 256 a 238–239 hogares por cada 1.000.
3. **Entre los cinco afinadores, nadie se despegó fuera de muestra:** Bayes sí apuntó mejor (67,0 % de sus intentos en la zona buena frente a 18,3 % sin memoria), pero la meseta es tan ancha —y la velocidad de aprendizaje concentra 92,5 % de la importancia— que en diciembre y junio ningún par con Bayes se separó entre las 10 semillas (Wilcoxon p ≥ 0,10; brecha menor a 1 hogar por cada 1.000).

Al abrir el mejor modelo con TreeSHAP sobre los 18.319 hogares del holdout, **trabajo y capital humano** reunieron 48,9 % de la atribución y **demografía y cuidados** 33,9 % (jefatura femenina 4.º lugar global; discapacidad/dependencia 8.º). Y contrastar dos hogares reales del tramo 40 muestra por qué un *proxy means test* todavía excluye ~239 de cada 1.000 hogares cuando no observa ingresos ni formalidad laboral.

Un solo experimento tabular no zanja todos los casos: Bayes brilla cuando cada ajuste demora varios minutos u horas y el valle es estrecho. Si trabajas con otros datos o modelos más costosos, te invito a tomar el protocolo reproducible y probarlo en tu propio caso de uso.

Artículo completo, figuras, videos HD y código en R:
https://3cucharadas.cl/mlops/bayes-hiperparametros-r/?utm_source=linkedin&utm_medium=carousel&utm_campaign=bayes_hpo_r

#RStats #tidymodels #MachineLearning #PoliticaPublica #DatosAbiertos #MLOps

---

## Variante en inglés (English — para red técnica internacional / R community)

I started this experiment convinced that Bayesian hyperparameter tuning beats random search by design. So I raced five tuners in R (`tidymodels` with `tune` 2.1.0's `GauPro` backend, `finetune`, and `mlr3mbo`) across **12,500 LightGBM fits** on Chile's open Social Registry of Households sample (91,578 households in Dec 2025 + 91,782 in Jun 2026) and opened the winning model with exact native TreeSHAP and tabular LIME.

What actually moved the needle, ranked by impact:

1. **Auditing the equation first:** one administrative asset flag tied to the official scoring rule weighed +0.041 Kendall's tau-b—4× to 10× more than hyperparameter tuning.
2. **Functional form:** switching from linear econometrics (OLS, elastic net, ordered logit) to tuned LightGBM added +0.031 to +0.033 tau-b and cut fixed-coverage bracket-40 omissions by 13–17 households per 1,000 in December (23–30 in June).
3. **Tuner choice out of sample:** Bayes put 67.0% of its trials inside the good plateau versus 18.3% for memoryless search, yet learning rate alone carried 92.5% of hyperparameter importance on a wide plateau—so across all 10 seeds, no pair involving Bayes separated out of sample (Wilcoxon p ≥ 0.10; < 1 eligible household per 1,000 apart in June).

Opening the winning model with exact TreeSHAP (`lightgbm::predict(..., type = "contrib")`) revealed labour & human capital (48.9%) and demographics & care (33.9%, with female headship #4 and disability/dependency #8) driving the proxy means test—while two real bracket-40 households show both why observables-only targeting still misses ~239/1,000 households and why independent marginal perturbations in tabular LIME can flip signs under structural constraints.

Bayesian tuning shines on slow fits and narrow valleys; on fast tabular trees with spare cores, a Latin hypercube lands on the same out-of-sample floor. Full post, 1080p surrogate animations, and reproducible R code (`./run_all.sh`):
https://3cucharadas.cl/en/mlops/bayes-hiperparametros-r/?utm_source=linkedin&utm_medium=post&utm_campaign=bayes_hpo_r

#RStats #tidymodels #MachineLearning #LightGBM #ExplainableAI #OpenData
