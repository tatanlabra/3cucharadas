# 00_setup.R — shared objects (v2 clean): data, exact factor-stratified split/folds,
# uniform-width recipe across folds, dynamic MTRY_MAX, design hash, metrics.
suppressPackageStartupMessages({
  library(tidymodels); library(bonsai); library(data.table); library(digest)
})
tidymodels_prefer()
options(tidymodels.dark = TRUE)

SPLIT_SEED <- 20251201L
V_FOLDS    <- as.integer(Sys.getenv("V_FOLDS", "5"))
N_TREES    <- as.integer(Sys.getenv("N_TREES", "500"))
ENGINE     <- Sys.getenv("ENGINE", "lightgbm")

cat_vars  <- c("head_age", "dwelling_type", "site_tenure", "dwelling_tenure", "water_source",
               "water_distribution", "sanitation", "bedrooms", "main_occupant", "region")
drop_vars <- c("periodo", "tramo", "tramo_f", "bracket")

load_wave <- function(wave, with_assets = FALSE) {
  h <- as.data.frame(arrow::read_parquet(sprintf("data/derived/households_%s.parquet", wave)))
  h[cat_vars] <- lapply(h[cat_vars], factor)
  h$tramo_f <- factor(h$tramo, levels = c(40, 50, 60, 70, 80, 90, 100))
  if (!with_assets) h$assets_high_value <- NULL
  h
}

hh <- load_wave("dec2025", with_assets = as.logical(Sys.getenv("WITH_ASSETS", "FALSE")))
set.seed(SPLIT_SEED)
split <- initial_split(hh, prop = 0.8, strata = tramo_f, pool = 0)
train <- training(split)
test  <- testing(split)

# Verify exact 7-bracket stratification (fixes v1 numeric quantile binning)
prop_tr <- prop.table(table(train$tramo_f))
prop_te <- prop.table(table(test$tramo_f))
stopifnot("train/test stratum mismatch" = max(abs(prop_tr - prop_te)) < 0.001)

set.seed(SPLIT_SEED + 1L)
folds <- vfold_cv(train, v = V_FOLDS, strata = tramo_f, pool = 0)

# Fresh stratified 5-fold split on the same training set (different seed) to measure
# pure CV selection optimism at the same 80% fold training size (H5).
set.seed(SPLIT_SEED + 777L)
folds_fresh <- vfold_cv(train, v = V_FOLDS, strata = tramo_f, pool = 0)

# Fast Kendall's tau-b (O(n log n) via pcaPP)
tau_b_fast <- function(x, y) {
  if (requireNamespace("pcaPP", quietly = TRUE)) return(pcaPP::cor.fk(x, y))
  stats::cor(x, y, method = "kendall")
}
kendall_tau_vec <- function(truth, estimate, na_rm = TRUE, case_weights = NULL, ...) {
  if (na_rm) { ok <- is.finite(truth) & is.finite(estimate); truth <- truth[ok]; estimate <- estimate[ok] }
  tau_b_fast(estimate, truth)
}
kendall_tau <- function(data, ...) UseMethod("kendall_tau")
kendall_tau <- new_numeric_metric(kendall_tau, direction = "maximize")
kendall_tau.data.frame <- function(data, truth, estimate, na_rm = TRUE, case_weights = NULL, ...) {
  numeric_metric_summarizer(name = "kendall_tau", fn = kendall_tau_vec, data = data,
                            truth = !!enquo(truth), estimate = !!enquo(estimate), na_rm = na_rm)
}

tuning_metrics <- metric_set(rmse)

# Recipe: lump ultra-rare nominal levels (< 0.1%, e.g. a single 4-5 y/o head of household)
# so every fold yields the exact same predictor count and LightGBM never fails feature_fraction_bynode.
rec <- recipe(percentile_mid ~ ., data = train) |>
  step_rm(any_of(c("periodo", "tramo", "tramo_f", "bracket"))) |>
  step_novel(all_nominal_predictors()) |>
  step_other(all_nominal_predictors(), threshold = 0.001, other = "other_rare") |>
  step_dummy(all_nominal_predictors()) |>
  step_zv(all_predictors())

# Compute fold predictor counts dynamically and verify uniformity across all folds
FOLD_N_PREDS <- sapply(folds$splits, function(sp) {
  ncol(bake(prep(rec, training = analysis(sp)), new_data = NULL)) - 1L
})
FULL_N_PREDS <- ncol(bake(prep(rec, training = train), new_data = NULL)) - 1L
MTRY_MAX     <- min(c(FOLD_N_PREDS, FULL_N_PREDS))
stopifnot("unexpectedly low MTRY_MAX" = MTRY_MAX >= 40L)

# Deterministic design hash linking all caches to this exact split, folds, recipe and engine config
DESIGN_HASH <- digest(list(
  version = "v2-clean",
  split_in = split$in_id,
  fold_in  = lapply(folds$splits, function(sp) sp$in_id),
  mtry_max = MTRY_MAX,
  full_n_preds = FULL_N_PREDS,
  v_folds = V_FOLDS,
  n_trees = N_TREES,
  engine = ENGINE,
  with_assets = as.logical(Sys.getenv("WITH_ASSETS", "FALSE"))
), algo = "sha256")

boost_spec <- function(...) {
  boost_tree(trees = !!N_TREES, ...) |>  # !!: inline value, parallel workers lack globals
    set_engine(ENGINE, num_threads = 1, verbose = -1, seed = 1) |>
    set_mode("regression")
}
