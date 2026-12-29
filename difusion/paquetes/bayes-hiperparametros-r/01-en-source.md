# Does Bayesian Hyperparameter Tuning Actually Pay Off? A 12,500-Fit R Experiment on Public Social-Registry Data

*Canonical English article (part of the three-part "3 Cucharadas" evidence format): [3cucharadas.cl/en/mlops/bayes-hiperparametros-r/](https://3cucharadas.cl/en/mlops/bayes-hiperparametros-r/) · Reproducible R code: [research/bayes-hpo-r](https://github.com/tatanlabra/3cucharadas/tree/main/research/bayes-hpo-r)*

I started this experiment convinced that Bayesian optimisation tunes machine learning models more robustly than random search or space-filling grids. To put that belief to a falsifiable test in R—using `tidymodels` (`tune` 2.1.0 with `GauPro`, `finetune`, `bonsai`, and `lightgbm` 4.7.0) alongside `mlr3mbo` 0.3.3 as an independent surrogate family—I ran 12,500 LightGBM fits across 91,578 real households and checked every winning model on a held-out test set and a second wave collected six months later.

## The Policy Problem Behind the Benchmark

Instead of a toy dataset, I used Chile's open 1% microdata sample of the **Registro Social de Hogares (RSH)**—Chile's national household registry used to target social transfers and care programmes—published under CC BY on the Ministry of Social Development and Family's open portal [BIDAT](https://bidat.gob.cl/details/ficha/dataset/registro-social-de-hogares-muestra-diciembre-2025) (171,032 people in 91,578 households for December 2025, plus a second 91,782-household sample for [June 2026](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/f78246ba-c9ae-42a7-b4c0-94c36b41738e)).

The public file omits income for privacy while keeping household demographics, labour status, schooling, care/disability indicators, housing quality, region, and each household's official **Socioeconomic Classification (CSE)** bracket (seven tiers from 40 = highest vulnerability to 100 = lowest). Predicting that income-based tier from observable traits alone is a classic **proxy means test (PMT)**—the same class of targeting model evaluated by [Grosh and Baker (1995)](https://doi.org/10.1596/0-8213-3313-5), [Brown, Ravallion, and van de Walle (2018)](https://doi.org/10.1016/j.jdeveco.2018.05.004), and [McBride and Nichols (2018)](https://doi.org/10.1093/wber/lhw056).

Before touching a single hyperparameter, auditing the equation exposed a mechanical rule leak: one binary column (`MEDIOS_ACTIVOS`, flagging high-value assets used by the state's official means test) has an exact 0.000 mean in brackets 40 and 60 and boosts Kendall's tau-b by **+0.041 to +0.043**—four to ten times larger than all hyperparameter tuning combined. No optimiser warns you about that shortcut: it optimises a clean equation and a circular one with equal enthusiasm (the exact spirit of Randall Munroe's [xkcd #1838](https://xkcd.com/1838/)). I removed that flag from all main models and kept it purely as a diagnostic.

## Five Tuners, One Budget, Ten Seeds

I split December 2025 80/20 (73,259 train / 18,319 holdout) stratified exactly across all seven CSE brackets (`factor(tramo)` with `pool = 0`), fixed one shared 5-fold cross-validation scheme, and tuned six LightGBM hyperparameters (500 trees fixed) under an identical budget of **50 trials × 5 folds** across **10 independent seeds** (2,500 valid evaluations, 12,500 complete fits, hard gate `n == 5` folds):

1. Random search (`grid_random()` + `tune_grid()`)
2. Latin hypercube sampling (`grid_space_filling(type = "latin_hypercube")`)
3. Gaussian-process Bayesian optimisation with expected improvement (`tune::tune_bayes()`, 10 LHS + 40 BO)
4. Simulated annealing (`finetune::tune_sim_anneal()`, starting from the exact same 10 LHS points)
5. Random-forest Bayesian optimisation (`mlr3mbo::bayesopt_ego`)

Inside cross-validation, Bayesian optimisation earned a tiny, measurable edge at trial 50 (0.0068 RMSE below random search, Wilcoxon p = 0.014; 0.0051 below LHS, p = 0.017) and aimed nearly four times as many trials into the 1-SE good zone (**67.0% vs. 18.3%** for memoryless strategies).

Yet a 2-D brute-force map (156 combinations of learning rate and tree depth) and a permutation-importance forest over all 2,500 evaluations revealed why every method converged before trial 15: **the optimum sits on a wide plateau covering 23.7% of the 2-D surface**, and **learning rate alone carries 92.5% of normalised importance** (with low tunability of 0.075 RMSE over 100-tree defaults). When roughly one in five random draws lands on the plateau, 50 unguided darts land there repeatedly.

## Out-of-Sample Verdict and Glassbox Explanations

Refitting all 50 winners on the full training set and scoring them on December 2025 (18,319 households) and June 2026 (91,782 households) separated what matters from what barely moves:

- **Functional form dominates:** moving from linear OLS / elastic net / ordered logit to tuned LightGBM adds **+0.0306 to +0.0333 Kendall's tau-b** in December (95% bootstrap CIs well above zero), cutting fixed-coverage bracket-40 omissions from 252–256 down to **238–239 per 1,000 households** (and 23–30 fewer omissions per 1,000 in June).
- **Tuning prevents overfitting, but no tuner wins out of sample:** untuned 500-tree LightGBM degrades to 0.4783 tau-b in June 2026; every tuner recovers up to +0.012. Across all 10 seeds, however, **no pair involving Bayes reaches significance in December (Wilcoxon p ≥ 0.21) or June (all 10 pairs p ≥ 0.10 in both tau-b and RMSE)**, with operational gaps below 1 household per 1,000.
- **Opening the winning model (`mlr3mbo` seed 4) with exact native TreeSHAP and tabular LIME** shows what the PMT actually learns: labour and human capital carry **48.9%** of summed mean `|SHAP|`, demographics and care **33.9%** (female household headship ranks 4th at 2.01 points; disability/dependency 8th at 1.31 points), housing **13.0%**, and territory **4.3%**. Comparing two rule-selected real bracket-40 households (cutoff 43.10)—a correctly placed older adult (27.18) versus an omitted foreign worker renting a room (53.16)—exposes why observables-only PMTs still miss ~239 of every 1,000 bracket-40 households and why independent marginal perturbations in tabular LIME can flip signs when variables obey structural constraints (`employed ≤ household size`).

## Limits and an Open Invitation

This benchmark covers one 73,259-household training tabular dataset, one gradient-boosted tree family with low tunability, and a 50-trial budget; both test waves were checked once during initial pipeline debugging before the final run, June 2026 may partially overlap December 2025, fresh-split checks do not replace full nested CV, and neither TreeSHAP nor LIME identifies causal effects.

Bayesian optimisation remains the right tool when fits are slow, valleys are narrow, and evaluations run sequentially; when fits take seconds and cores are free, a Latin hypercube gets you to the same out-of-sample floor without sequential overhead. I invite readers to take the reproducible protocol in [`research/bayes-hpo-r`](https://github.com/tatanlabra/3cucharadas/tree/main/research/bayes-hpo-r) and test it on their own datasets to keep building empirical evidence on where Bayes truly pulls ahead.
