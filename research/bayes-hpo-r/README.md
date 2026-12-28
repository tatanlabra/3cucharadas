# Bayesian Hyperparameter Optimisation in R on Chile's Social Registry (RSH)

Reproducible companion code for **"Bayesian hyperparameters in 3 spoonfuls (II): what happens when you race five tuners in R"** ([ES](https://3cucharadas.cl/mlops/bayes-hiperparametros-r/) · [EN](https://3cucharadas.cl/en/mlops/bayes-hiperparametros-r/)) on [3cucharadas.cl](https://3cucharadas.cl/).

## Research Question

Does surrogate-based Bayesian optimisation (`tidymodels` `tune_bayes()` with a `GauPro` Matérn 3/2 Gaussian process and expected improvement, plus `mlr3mbo` with a random-forest surrogate) outperform random search, Latin hypercube sampling, or simulated annealing when tuning a LightGBM proxy means test on Chile's public Social Registry of Households (RSH) sample—and what concrete household traits drive the winning model under exact TreeSHAP and tabular LIME?

## Public Data Sources (MDSF / BIDAT, CC BY)

Running `R/01_data.R` downloads both public microdata waves directly from Chile's Ministry of Social Development and Family ([BIDAT](https://bidat.gob.cl/)) under Creative Commons Attribution (CC BY) and verifies their SHA-256 checksums against [`data/SHA256SUMS`](data/SHA256SUMS):

| Resource | Rows / Households | Official URL | SHA-256 (first 16 hex) |
| --- | ---: | --- | --- |
| **RSH Sample — Dec 2025** (BIDAT landing) | 171,032 / 91,578 | [BIDAT Dataset Card](https://bidat.gob.cl/details/ficha/dataset/registro-social-de-hogares-muestra-diciembre-2025) | — |
| **Dec 2025 Microdata CSV** (*Actualizado*) | 171,032 / 91,578 | [`rsh_bidat_20251201_cor_reg171032.csv`](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/df71a718-d849-4c2b-8cb5-c69585b44a58/resource/15ba35ba-356c-4089-aac1-cf936bd3632e/download/rsh_bidat_20251201_cor_reg171032.csv) | `b93148c414843eb2` |
| **Updated Official Codebook** (CSV) | — | [`diccionario_rsh_muestra_actualizada.csv`](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/df71a718-d849-4c2b-8cb5-c69585b44a58/resource/bd0c4817-8fd3-43be-9d9e-388c7be99bda/download/diccionario_rsh_muestra_actualizada.csv) | — |
| **Methodological Note — Dec 2025** (PDF) | — | [`documento-metodologico-muestra-rsh-diciembre-2025.pdf`](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/df71a718-d849-4c2b-8cb5-c69585b44a58/resource/b788f020-c5af-4677-a7e4-010869fc1095/download/documento-metodologico-muestra-rsh-diciembre-2025.pdf) | — |
| **RSH Sample — Jun 2026** (CKAN landing) | 170,842 / 91,782 | [BIDAT/CKAN Dataset Card](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/f78246ba-c9ae-42a7-b4c0-94c36b41738e) | — |
| **Jun 2026 Microdata CSV** | 170,842 / 91,782 | [`rsh_muestra_junio2026_reg170842.csv`](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/f78246ba-c9ae-42a7-b4c0-94c36b41738e/resource/adef244d-efcd-48fc-859e-6167e3571f9b/download/rsh_muestra_junio2026_reg170842.csv) | `e89d64912c0cbbd9` |

Raw CSVs, derived Parquet files, and intermediate RDS caches are git-ignored and regenerated automatically from these public URLs.

## Environment

The experiment runs in an isolated `conda-forge` environment (`R 4.5.3`, `tune 2.1.0`, `GauPro 0.2.18`, `finetune`, `bonsai`, `lightgbm 4.7.0`, `glmnet`, `mlr3mbo 0.3.3`, `pcaPP`, `av`, `ragg`, `patchwork`):

```bash
conda env create -f environment.yml
conda activate bayes-hpo-r
# Exact package manifest used in the published run: conda-lock.txt
```

## Pipeline & Reproducibility

Every script enforces a deterministic `DESIGN_HASH` (SHA-256 of the exact 7-bracket `factor(tramo)` train/test split with `pool = 0`, 5-fold CV indices, recipe predictor width after `step_other(..., threshold = 0.001)`, and model configuration) plus a hard gate requiring `n == 5` completed folds per evaluation (zero partial averages).

```bash
# Run the full end-to-end pipeline (resumable; uses Rscript on PATH or /opt/entornos/bayes-hpo-r/bin/Rscript):
chmod +x run_all.sh
./run_all.sh
```

Step-by-step scripts inside `R/`:

1. `R/00_setup.R` — Shared data loader, exact 7-bracket stratification, 5-fold CV splits, recipe, and `DESIGN_HASH`.
2. `R/01_data.R` — Downloads Dec 2025 & Jun 2026 CSVs from BIDAT, verifies SHA-256 checksums, and aggregates person records (`FOLIOF`) to household-level Parquet files.
3. `R/04_baselines.R` — Econometric baselines (OLS PMT, ordered logit, 5-fold elastic net), untuned LightGBM (100 & 500 trees), and the `MEDIOS_ACTIVOS` administrative-rule diagnostic.
4. `R/03_surface2d.R` & `R/03b_surrogate_frames.R` — 2-D slice (`learn_rate` × `tree_depth`, 156 brute-force configs + 5 seeds each of BO, LHS, random) and step-by-step `GauPro` surrogate reconstruction.
5. `R/02_race.R` & `R/07_mlr3mbo.R` — Replicated 6-D race (5 strategies × 10 seeds × 50 evals × 5 folds = 2,500 valid evaluations / 12,500 fits) plus fresh 5-fold partition sensitivity check.
6. `R/05_analysis.R` — Paired Wilcoxon tests, stratified paired bootstraps, plateau geometry, permutation importance (`ranger`), and CSV/JSON summary exports.
7. `R/09_glassbox.R` — Exact native TreeSHAP (`lightgbm::predict(..., type = "contrib")`, verified efficiency error `< 1e-7`) across all 18,319 holdout households and tabular LIME (5,000 perturbations, ridge surrogate) for median-rule real household cases.
8. `R/06_figures.R`, `R/10_glassbox_figures.R`, `R/08_hero.R` — Renders Figures 1–7 (SVG/PNG, light/dark, ES/EN, desktop/mobile), 1080p HD MP4 animations with WebP posters, and the deterministic zero-AI-pixel hero.

## Adapting to Your Own Use Case

To test whether Bayesian optimisation pays off on another dataset, swap `R/01_data.R` and the recipe in `R/00_setup.R`, adjust `params` in `R/02_race.R` / `R/07_mlr3mbo.R`, and run `./run_all.sh` to measure both your problem's plateau width and out-of-sample gains across multiple seeds.
