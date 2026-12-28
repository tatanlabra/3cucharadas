# 04_baselines.R — econometric benchmarks and untuned LightGBM baselines (v2 clean).
# Elastic net is tuned inside the exact same 5 folds (preprocessing inside each fold),
# over both penalty and mixture (no fixed alpha = 0.5 assumption).
source("R/00_setup.R")
suppressPackageStartupMessages({library(MASS); library(glmnet)})
if (file.exists("output/cache/baselines.rds") &&
    identical(readRDS("output/cache/baselines.rds")$design_hash, DESIGN_HASH)) {
  cat("baselines.rds already matches DESIGN_HASH; skipping\n"); quit(save = "no")
}
dir.create("output/cache", recursive = TRUE, showWarnings = FALSE)

jun <- load_wave("jun2026")
mids <- c(20, 45, 55, 65, 75, 85, 95)
preds <- list()
keep <- function(name, p_test, p_jun) preds[[name]] <<- list(test = p_test, jun = p_jun)

# Econometric recipe: same predictors as rec, plus median imputation for Jun 2026 missing
# flags (0.8% of rows) and removal of exact linear combinations for OLS / ordered logit.
rec_econ <- rec |>
  step_impute_median(any_indigenous, rural) |>
  step_lincomb(all_numeric_predictors())

prepped <- prep(rec_econ, training = train)
dropped_lincomb <- tidy(prepped, number = 7)$terms
X_tr <- bake(prepped, new_data = NULL); X_te <- bake(prepped, test); X_jn <- bake(prepped, jun)
n_pred_econ <- ncol(X_tr) - 1L
cat("Tree predictors:", FULL_N_PREDS, "| Econometric predictors:", n_pred_econ,
    "| dropped by step_lincomb:", paste(dropped_lincomb, collapse = ", "), "\n")

ols <- lm(percentile_mid ~ ., data = X_tr)
keep("OLS PMT", predict(ols, X_te), predict(ols, X_jn))

tr_ord <- X_tr |> mutate(y = factor(train$bracket, ordered = TRUE)) |> dplyr::select(-percentile_mid)
pol <- polr(y ~ ., data = tr_ord, Hess = FALSE, method = "logistic")
ep <- function(m, X) as.vector(predict(m, X, type = "probs") %*% mids)
keep("Ordered logit", ep(pol, X_te), ep(pol, X_jn))

# Elastic net inside tidymodels using the exact same 5 folds (preprocessing inside each fold)
enet_spec <- linear_reg(penalty = tune(), mixture = tune()) |> set_engine("glmnet")
enet_rec <- rec |> step_impute_median(any_indigenous, rural) |> step_normalize(all_numeric_predictors())
enet_wf <- workflow(enet_rec, enet_spec)
enet_grid <- expand.grid(penalty = 10^seq(-4, 1, length.out = 20), mixture = c(0, 0.25, 0.5, 0.75, 1))
enet_res <- tune_grid(enet_wf, folds, grid = enet_grid, metrics = tuning_metrics)
stopifnot("elastic net fold failure" = all(collect_metrics(enet_res)$n == V_FOLDS))
enet_best <- select_best(enet_res, metric = "rmse")
enet_fit <- fit(finalize_workflow(enet_wf, enet_best), train)
keep("Elastic net (penalty & mixture by CV)", predict(enet_fit, test)$.pred, predict(enet_fit, jun)$.pred)
cat("Elastic net best:", enet_best$penalty, "mixture:", enet_best$mixture, "\n")

rec_for <- function(df) recipe(percentile_mid ~ ., data = df) |>
  step_rm(any_of(c("periodo", "tramo", "tramo_f", "bracket"))) |>
  step_novel(all_nominal_predictors()) |>
  step_other(all_nominal_predictors(), threshold = 0.001, other = "other_rare") |>
  step_dummy(all_nominal_predictors()) |>
  step_zv(all_predictors())

fit_lgb <- function(trees, df_train) {
  spec <- boost_tree(trees = !!trees) |>
    set_engine("lightgbm", num_threads = 2, verbose = -1, seed = 1) |>
    set_mode("regression")
  fit(workflow(rec_for(df_train), spec), df_train)
}
f100 <- fit_lgb(100L, train); f500 <- fit_lgb(500L, train)
keep("LightGBM defaults (100 trees)", predict(f100, test)$.pred, predict(f100, jun)$.pred)
keep("LightGBM defaults (500 trees)", predict(f500, test)$.pred, predict(f500, jun)$.pred)

# Also record 5-fold CV RMSE of LightGBM defaults (100 & 500 trees) on the same folds for tunability
cv_def <- list(
  lgb100 = collect_metrics(fit_resamples(workflow(rec, boost_tree(trees = 100L) |>
    set_engine("lightgbm", num_threads = 1, verbose = -1, seed = 1) |> set_mode("regression")),
    folds, metrics = tuning_metrics)),
  lgb500 = collect_metrics(fit_resamples(workflow(rec, boost_tree(trees = 500L) |>
    set_engine("lightgbm", num_threads = 1, verbose = -1, seed = 1) |> set_mode("regression")),
    folds, metrics = tuning_metrics)),
  ols = collect_metrics(fit_resamples(workflow(rec_econ, linear_reg() |> set_engine("lm")),
    folds, metrics = tuning_metrics)),
  enet = collect_metrics(enet_res) |> filter(.config == enet_best$.config)
)

# Mechanical-rule diagnostic: same split, same households, now including MEDIOS_ACTIVOS.
hh_a <- load_wave("dec2025", with_assets = TRUE)
train_a <- hh_a[split$in_id, ]; test_a <- hh_a[complement(split), ]
stopifnot(identical(train_a$percentile_mid, train$percentile_mid),
          identical(test_a$percentile_mid, test$percentile_mid))
jun_a <- load_wave("jun2026", with_assets = TRUE)
pa <- prep(rec_for(train_a) |> step_impute_median(any_indigenous, rural) |>
             step_lincomb(all_numeric_predictors()), training = train_a)
ols_a <- lm(percentile_mid ~ ., data = bake(pa, new_data = NULL))
keep("OLS PMT + assets flag (rule leak)", predict(ols_a, bake(pa, test_a)), predict(ols_a, bake(pa, jun_a)))
f100a <- fit_lgb(100L, train_a)
keep("LightGBM defaults + assets flag (rule leak)", predict(f100a, test_a)$.pred, predict(f100a, jun_a)$.pred)

saveRDS(list(design_hash = DESIGN_HASH,
             n_pred_tree = FULL_N_PREDS, n_pred_econ = n_pred_econ, dropped_lincomb = dropped_lincomb,
             enet_best = enet_best, cv_def = cv_def, preds = preds,
             truth = list(test = test[, c("percentile_mid", "bracket", "tramo", "tramo_f")],
                          jun = jun[, c("percentile_mid", "bracket", "tramo", "tramo_f")]),
             ols_coef = broom::tidy(ols), session = sessionInfo()),
        "output/cache/baselines.rds")
for (n in names(preds)) cat(sprintf("%-46s test tau_b %.4f | jun tau_b %.4f\n", n,
  tau_b_fast(preds[[n]]$test, test$bracket), tau_b_fast(preds[[n]]$jun, jun$bracket)))
