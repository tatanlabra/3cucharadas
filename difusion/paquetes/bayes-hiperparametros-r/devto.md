---
title: "Racing 5 Hyperparameter Tuners in R (tidymodels + mlr3mbo) Across 12,500 LightGBM Fits—and Opening the Winner with Exact TreeSHAP"
published: false
description: "Reproducible R benchmark comparing tune_bayes (GauPro), mlr3mbo, simulated annealing, Latin hypercube, and random search on 91,578 households, plus native LightGBM TreeSHAP and a silent fold-drop trap."
tags: r, machinelearning, datascience, tidymodels
canonical_url: "https://3cucharadas.cl/en/mlops/bayes-hiperparametros-r/"
cover_image: "https://3cucharadas.cl/assets/images/heroes-v2/bayes-hiperparametros-r/og-1200x630.webp"
---

I wanted an empirical, reproducible answer in R—not vibes—to a practical MLOps question: **does Bayesian hyperparameter optimisation (`tidymodels::tune_bayes` and `mlr3mbo`) beat Latin hypercube or random search out of sample on a real 91,578-household tabular problem?**

Below is the exact R architecture, the silent `tidymodels` + LightGBM fold-drop bug to guard against, the 12,500-fit results across two time waves, and how to extract exact native TreeSHAP values from `lightgbm` without external Python bridges.

Full write-up with HD animations and all 7 interactive figures: [3cucharadas.cl/en/mlops/bayes-hiperparametros-r/](https://3cucharadas.cl/en/mlops/bayes-hiperparametros-r/) · Complete repository (`environment.yml`, `conda-lock.txt`, `./run_all.sh`): [`research/bayes-hpo-r`](https://github.com/tatanlabra/3cucharadas/tree/main/research/bayes-hpo-r).

## 1. The Dataset: Downloading Chile's Open Household Registry (BIDAT) in 5 Lines of R

Chile's Ministry of Social Development and Family publishes a 1% stratified microdata sample of its **Registro Social de Hogares (RSH)**—the national registry used to target social programmes—under CC BY on [BIDAT](https://bidat.gob.cl/details/ficha/dataset/registro-social-de-hogares-muestra-diciembre-2025). Each row is an individual with an anonymous household key (`FOLIOF`), so you can aggregate 171,032 people into 91,578 households directly in `data.table`:

```r
library(data.table)

url_dec2025 <- "https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/df71a718-d849-4c2b-8cb5-c69585b44a58/resource/15ba35ba-356c-4089-aac1-cf936bd3632e/download/rsh_bidat_20251201_cor_reg171032.csv"
rsh <- fread(url_dec2025, sep = ";", encoding = "UTF-8")

hh <- rsh[, .(
  tramo       = first(TRAMO_CSE),        # 7 official vulnerability brackets (40..100)
  n_pers      = .N,
  employed    = sum(TRABAJO == 1),
  care_dep    = sum(DISC_DEP_NEE == 1),  # disability / dependency / special ed needs
  school_max  = max(ESCOLARIDAD, na.rm = TRUE),
  bedrooms    = first(DORMITORIOSOCUPADOS)
), by = FOLIOF]
```

**Feature audit before tuning:** the file includes `MEDIOS_ACTIVOS`, a binary flag of high-value assets used inside the state's official scoring formula (mean = `0.000` in brackets 40 and 60). Keeping it in a proxy means test inflates Kendall's tau-b by **+0.041 to +0.043**—4× to 10× larger than all hyperparameter tuning combined. Always remove rule-leaking columns before tuning.

## 2. Three Guards for `tidymodels` + LightGBM Cross-Validation

If a rare categorical level appears in only one training household (e.g., an extreme household-head age bracket), its dummy vanishes in one CV fold. Whenever a tuner samples `mtry == total_columns`, LightGBM aborts that single fold—and `tune` silently averages the 4 surviving folds, creating an artificial optimum that Bayesian search will happily exploit.

Fix it with three hard guards (`R/00_setup.R` and `R/02_race.R`):

```r
# 1) Exact 7-bracket stratification (never numeric quantile binning)
split <- initial_split(dec2025, prop = 0.8, strata = tramo_f, pool = 0)
folds <- vfold_cv(training(split), v = 5, strata = tramo_f, pool = 0)

# 2) Lump ultra-rare levels inside the recipe before dummy encoding
rec <- recipe(percentile_mid ~ ., data = train_df) |>
  step_rm(periodo, tramo, bracket, tramo_f, assets_high_value) |>
  step_other(all_nominal_predictors(), threshold = 0.001, other = "rare") |>
  step_dummy(all_nominal_predictors()) |>
  step_zv(all_predictors())

# 3) Hard gate after every tuning run: zero partial fold averages
stopifnot(all(collect_metrics(bo)$n == 5L))
```

## 3. Running the 5-Strategy Race (`tune` 2.1.0 `GauPro` + `finetune` + `mlr3mbo`)

With `trees = 500` fixed and 6 open hyperparameters (`learn_rate`, `tree_depth`, `min_n`, `loss_reduction`, `sample_size`, `mtry`), every strategy received **50 trials × 5 folds** across **10 seeds** (2,500 valid evaluations = 12,500 fits; `OMP_NUM_THREADS=1`):

```r
spec <- boost_tree(
  trees = 500, learn_rate = tune(), tree_depth = tune(),
  min_n = tune(), loss_reduction = tune(),
  sample_size = tune(), mtry = tune()
) |>
  set_engine("lightgbm", num_threads = 1, verbose = -1, seed = 1) |>
  set_mode("regression")

wf <- workflow(rec, spec)
params <- extract_parameter_set_dials(wf) |>
  update(
    learn_rate     = learn_rate(c(-3, -0.5)),
    tree_depth     = tree_depth(c(2L, 12L)),
    min_n          = min_n(c(5L, 300L)),
    loss_reduction = loss_reduction(c(-6, 1)),
    sample_size    = sample_prop(c(0.4, 1)),
    mtry           = mtry(c(5L, MTRY_MAX))  # MTRY_MAX = 64 verified across all 5 folds
  )

init <- tune_grid(wf, folds, grid = lhs_10, metrics = metric_set(rmse))
bo <- tune_bayes(
  wf, folds, initial = init, iter = 40, param_info = params,
  metrics = metric_set(rmse), objective = exp_improve(),
  control = control_bayes(no_improve = Inf, seed = seed)
)
stopifnot(all(collect_metrics(bo)$n == 5L))
```

### Results Summary (Dec 2025 Holdout n = 18,319 & Jun 2026 Wave n = 91,782)

| Model / Strategy | CV RMSE (med.) | Tau-b Dec 2025 | Tau-b Jun 2026 | Bracket-40 missed / 1,000 (Dec / Jun) |
| --- | ---: | ---: | ---: | ---: |
| OLS PMT | — | 0.4589 | 0.4499 | 256 / 247 |
| Ordered logit | — | 0.4617 | 0.4362 | 252 / 254 |
| LightGBM defaults (100 trees) | 21.2580 | 0.4900 | 0.4879 | 240 / 225 |
| LightGBM defaults (500 trees) | — | 0.4876 | 0.4783 | 240 / 227 |
| LightGBM + Random search | 21.1899 | 0.4917 | 0.4899 | 239 / 224 |
| LightGBM + Latin hypercube | 21.1882 | 0.4919 | 0.4905 | 238 / 224 |
| LightGBM + Bayes GP+EI (`tune_bayes`) | 21.1831 | 0.4918 | 0.4906 | 239 / 224 |
| LightGBM + Simulated annealing | 21.1868 | 0.4919 | 0.4904 | 238 / 224 |
| LightGBM + Bayes RF+EI (`mlr3mbo`) | 21.1830 | 0.4919 | 0.4904 | 239 / 224 |

**Key diagnostic numbers:**
- **Plateau width:** Bayes placed **67.0%** of its trials inside 1 single-CV SE vs. **18.3%** for non-adaptive search; on the 2-D brute-force reference map, **23.7%** of all cells (37/156) sat on the plateau.
- **Hyperparameter importance (`ranger` surrogate):** `learn_rate` carried **92.5%** (94.3% on non-adaptive trials), `tree_depth` 6.1%, and the other four `< 0.5%` each.
- **Out-of-sample tests:** no pairwise Wilcoxon contrast involving Bayes reached significance across the 10 seeds in December (`p >= 0.21`) or June (`p >= 0.10` across all 10 pairs).

## 4. Exact Native TreeSHAP in R (`lightgbm` Without Python)

You don't need `reticulate` to compute exact TreeSHAP on LightGBM in R—`lightgbm::predict(..., type = "contrib")` returns the exact `(n × (p + 1))` matrix directly (last column = `base_value`):

```r
# Extract exact native TreeSHAP contributions on the 18,319-row holdout
contrib <- predict(lgb_booster, X_test_mat, type = "contrib")
base_val <- contrib[1, ncol(contrib)]              # 44.62 percentile points
phi_64   <- contrib[, -ncol(contrib), drop = FALSE]

# Hard efficiency gate: base_val + rowSums(phi) == y_hat
max_eff_err <- max(abs(base_val + rowSums(phi_64) - y_hat))
stopifnot(max_eff_err < 1e-10)                     # observed: 2.70e-13
```

Grouping the 64 dummy columns back into the 34 original household attributes (`R/09_glassbox.R`) shows **labour & human capital** carrying **48.9%** of summed mean `|SHAP|`, **demographics & care** **33.9%** (female headship #4 at 2.01 pts; disability/dependency #8 at 1.31 pts), **housing** **13.0%**, and **territory** **4.3%**.

## Limits & Reproducing on Your Own Dataset

Caveats: one 73,259-household training set, low tunability (0.075 RMSE vs. 100-tree defaults), 50-eval budget, prior debugging touch on test sets before locking the final run, possible overlap between December 2025 and June 2026 waves, and strictly predictive (non-causal) TreeSHAP/LIME attributions.

To test whether Bayesian optimisation pulls ahead on *your* problem, clone [`research/bayes-hpo-r`](https://github.com/tatanlabra/3cucharadas/tree/main/research/bayes-hpo-r), swap `R/01_data.R` + the recipe in `R/00_setup.R`, and run `./run_all.sh`.
