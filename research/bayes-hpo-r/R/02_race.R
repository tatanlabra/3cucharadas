# 02_race.R — one (strategy, seed) run of the 6-D search race at a fixed budget (v2 clean).
# Usage: Rscript --vanilla R/02_race.R <random|lhs|bayes|anneal> <seed>
args <- commandArgs(trailingOnly = TRUE)
strategy <- args[[1]]; seed <- as.integer(args[[2]])
BUDGET <- as.integer(Sys.getenv("BUDGET", "50")); N_INIT <- as.integer(Sys.getenv("N_INIT", "10"))
out_file <- sprintf("output/cache/race_%s_%02d.rds", strategy, seed)

source("R/00_setup.R")
suppressPackageStartupMessages(library(finetune))

if (file.exists(out_file)) {
  old <- readRDS(out_file)
  if (identical(old$design_hash, DESIGN_HASH) && identical(nrow(old$evals), BUDGET) &&
      all(old$evals$n == V_FOLDS)) {
    quit(save = "no")
  }
}
dir.create("output/cache", recursive = TRUE, showWarnings = FALSE)

spec <- boost_spec(learn_rate = tune(), tree_depth = tune(), min_n = tune(),
                   loss_reduction = tune(), sample_size = tune(), mtry = tune())
wf <- workflow(rec, spec)
params <- extract_parameter_set_dials(wf) |>
  update(learn_rate = learn_rate(c(-3, -0.5)), tree_depth = tree_depth(c(2L, 12L)),
         min_n = min_n(c(5L, 300L)), loss_reduction = loss_reduction(c(-6, 1)),
         sample_size = sample_prop(c(0.4, 1)), mtry = mtry(c(5L, MTRY_MAX)))
pcols <- c("learn_rate", "tree_depth", "min_n", "loss_reduction", "sample_size", "mtry")

set.seed(seed)
ctrl_grid <- control_grid(save_pred = FALSE, verbose = FALSE, parallel_over = "resamples")
t0 <- proc.time()[["elapsed"]]

design <- function(n) {
  g <- grid_space_filling(params, size = n, type = "latin_hypercube")
  int_cols <- intersect(c("tree_depth", "min_n", "mtry"), names(g))
  g[int_cols] <- lapply(g[int_cols], function(v) as.integer(round(v)))
  g[sample(nrow(g)), ]
}

init_grid <- NULL
grid_used <- switch(strategy, random = grid_random(params, size = BUDGET), lhs = design(BUDGET), NULL)
res <- switch(strategy,
  random = , lhs = tune_grid(wf, folds, grid = grid_used, metrics = tuning_metrics, control = ctrl_grid),
  bayes  = {
    init_grid <- design(N_INIT)
    init <- tune_grid(wf, folds, grid = init_grid, metrics = tuning_metrics, control = ctrl_grid)
    tune_bayes(wf, folds, initial = init, iter = BUDGET - N_INIT, param_info = params,
               metrics = tuning_metrics, objective = exp_improve(),
               control = control_bayes(no_improve = Inf, verbose = FALSE, seed = seed, save_pred = FALSE))
  },
  anneal = {
    init_grid <- design(N_INIT)
    init <- tune_grid(wf, folds, grid = init_grid, metrics = tuning_metrics, control = ctrl_grid)
    tune_sim_anneal(wf, folds, initial = init, iter = BUDGET - N_INIT, param_info = params,
                    metrics = tuning_metrics,
                    control = control_sim_anneal(no_improve = Inf, verbose = FALSE, save_pred = FALSE))
  },
  stop("unknown strategy"))
elapsed <- proc.time()[["elapsed"]] - t0

# Hard gate: every configuration must succeed on ALL V_FOLDS folds (zero partial averages).
evals_raw <- collect_metrics(res) |> filter(.metric == "rmse")
stopifnot("incomplete fold evaluations detected" = all(evals_raw$n == V_FOLDS),
          "unexpected number of evaluations" = nrow(evals_raw) == BUDGET)

# Recover exact evaluation order without relying on lexical sorting of .config strings.
if (strategy %in% c("random", "lhs")) {
  evals <- evals_raw |> inner_join(mutate(grid_used, eval_id = row_number()), by = pcols)
} else {
  ev0 <- evals_raw |> filter(.iter == 0) |>
    inner_join(mutate(init_grid, eval_id = row_number()), by = pcols)
  ev1 <- evals_raw |> filter(.iter > 0) |> arrange(.iter) |>
    mutate(eval_id = N_INIT + row_number())
  evals <- bind_rows(ev0, ev1)
}
evals <- evals |> arrange(eval_id) |>
  mutate(strategy = strategy, seed = seed, best_so_far = cummin(mean))
stopifnot("eval_id recovery mismatch" = identical(evals$eval_id, seq_len(BUDGET)))

# Keep fold-level RMSE for every configuration (enables paired fold-level SE in 05_analysis.R)
fold_evals <- collect_metrics(res, summarize = FALSE) |> filter(.metric == "rmse") |>
  left_join(evals |> select(.config, eval_id), by = ".config") |>
  mutate(strategy = strategy, seed = seed)
stopifnot("missing fold rows" = nrow(fold_evals) == BUDGET * V_FOLDS)

# Winner by inner CV -> refit on full training set -> untouched test & Jun 2026 wave.
best <- select_best(res, metric = "rmse") |> select(all_of(pcols))
final_fit <- fit(finalize_workflow(wf, best), train)
jun <- load_wave("jun2026")
score <- function(df, label) {
  p <- predict(final_fit, df)$.pred
  elig_pred <- p <= 40; elig_true <- df$tramo == 40
  tibble(set = label, rmse = sqrt(mean((p - df$percentile_mid)^2)), tau_b = tau_b_fast(p, df$bracket),
         excl_at_40 = mean(!elig_pred[elig_true]),   # fixed-threshold diagnostic (p <= 40)
         incl_at_40 = mean(!elig_true[elig_pred]))
}
holdout <- bind_rows(score(test, "test_dec2025"), score(jun, "wave_jun2026")) |>
  mutate(strategy = strategy, seed = seed, cv_best = min(evals$mean))

# Fresh 5-fold CV (same 80% fold size, fresh split) on the winning configuration to isolate
# selection optimism from the 80% -> 100% training-size gain (H5).
fresh_res <- fit_resamples(finalize_workflow(wf, best), folds_fresh, metrics = tuning_metrics)
fresh_cv <- collect_metrics(fresh_res) |> filter(.metric == "rmse")
stopifnot("fresh CV incomplete" = fresh_cv$n == V_FOLDS)

saveRDS(list(design_hash = DESIGN_HASH, mtry_max = MTRY_MAX,
             evals = evals, fold_evals = fold_evals, best = best,
             holdout = holdout, fresh_cv = fresh_cv, elapsed = elapsed,
             session = sessionInfo()), out_file)
cat(strategy, seed, "done in", round(elapsed / 60, 1), "min | cv best", round(min(evals$mean), 4),
    "| fresh cv", round(fresh_cv$mean, 4), "| test rmse", round(holdout$rmse[1], 4), "\n")
