# 07_mlr3mbo.R — surrogate-based BO with a random-forest surrogate (RF+EI, SMAC-style)
# on the exact same 6-D space, folds, budget and objective as the tidymodels race (v2 clean).
# Usage: Rscript --vanilla R/07_mlr3mbo.R <seed>
args <- commandArgs(trailingOnly = TRUE); seed <- as.integer(args[[1]])
BUDGET <- as.integer(Sys.getenv("BUDGET", "50")); N_INIT <- as.integer(Sys.getenv("N_INIT", "10"))
out_file <- sprintf("output/cache/race_mbo_rf_%02d.rds", seed)

source("R/00_setup.R")
suppressPackageStartupMessages({library(bbotk); library(paradox); library(mlr3mbo); library(mlr3learners)})
lgr::get_logger("bbotk")$set_threshold("warn"); lgr::get_logger("mlr3")$set_threshold("warn")

if (file.exists(out_file)) {
  old <- readRDS(out_file)
  if (identical(old$design_hash, DESIGN_HASH) && identical(nrow(old$evals), BUDGET) &&
      all(old$evals$n == V_FOLDS)) {
    quit(save = "no")
  }
}

spec <- boost_spec(learn_rate = tune(), tree_depth = tune(), min_n = tune(),
                   loss_reduction = tune(), sample_size = tune(), mtry = tune())
wf <- workflow(rec, spec)
pcols <- c("learn_rate", "tree_depth", "min_n", "loss_reduction", "sample_size", "mtry")

space <- ps(
  log10_lr    = p_dbl(-3, -0.5),
  tree_depth  = p_int(2L, 12L),
  min_n       = p_int(5L, 300L),
  log10_gamma = p_dbl(-6, 1),
  sample_size = p_dbl(0.4, 1),
  mtry        = p_int(5L, MTRY_MAX)
)

fold_records <- list()
eval_counter <- 0L

evaluate <- function(xs) {
  eval_counter <<- eval_counter + 1L
  prm <- tibble(learn_rate = 10^xs$log10_lr, tree_depth = as.integer(xs$tree_depth),
                min_n = as.integer(xs$min_n), loss_reduction = 10^xs$log10_gamma,
                sample_size = xs$sample_size, mtry = as.integer(xs$mtry))
  r <- fit_resamples(finalize_workflow(wf, prm), folds, metrics = tuning_metrics)
  m <- collect_metrics(r) |> filter(.metric == "rmse")
  stopifnot("mlr3mbo fold failure" = nrow(m) == 1L && m$n == V_FOLDS && is.finite(m$mean))
  f_ev <- collect_metrics(r, summarize = FALSE) |> filter(.metric == "rmse") |>
    mutate(eval_id = eval_counter, strategy = "mbo_rf", seed = seed)
  fold_records[[eval_counter]] <<- f_ev
  list(rmse = m$mean, std_err = m$std_err, n_folds = m$n)
}

objective <- ObjectiveRFun$new(fun = evaluate, domain = space,
                               codomain = ps(rmse = p_dbl(tags = "minimize")), check_values = FALSE)
instance <- OptimInstanceBatchSingleCrit$new(objective = objective,
                                             terminator = trm("evals", n_evals = BUDGET))

set.seed(seed)
t0 <- proc.time()[["elapsed"]]
instance$eval_batch(generate_design_lhs(space, N_INIT)$data)
surrogate <- srlrn(lrn("regr.ranger", num.trees = 500, keep.inbag = TRUE, se.method = "jack"))
optimizer <- opt("mbo", loop_function = bayesopt_ego, surrogate = surrogate,
                 acq_function = acqf("ei"),
                 acq_optimizer = acqo(opt("random_search", batch_size = 1000),
                                      terminator = trm("evals", n_evals = 5000)))
optimizer$optimize(instance)
elapsed <- proc.time()[["elapsed"]] - t0

arch <- as.data.table(instance$archive)
evals <- tibble(eval_id = seq_len(nrow(arch)), learn_rate = 10^arch$log10_lr,
                tree_depth = as.integer(arch$tree_depth), min_n = as.integer(arch$min_n),
                loss_reduction = 10^arch$log10_gamma, sample_size = arch$sample_size,
                mtry = as.integer(arch$mtry), mean = arch$rmse, std_err = arch$std_err,
                n = as.integer(arch$n_folds), .metric = "rmse",
                strategy = "mbo_rf", seed = seed) |>
  mutate(best_so_far = cummin(mean))
stopifnot("mlr3mbo incomplete folds" = all(evals$n == V_FOLDS), nrow(evals) == BUDGET)
fold_evals <- bind_rows(fold_records)
stopifnot("mlr3mbo fold row count mismatch" = nrow(fold_evals) == BUDGET * V_FOLDS)

best <- evals |> slice_min(mean, n = 1, with_ties = FALSE) |> select(all_of(pcols))
final_fit <- fit(finalize_workflow(wf, best), train)
jun <- load_wave("jun2026")
score <- function(df, label) {
  p <- predict(final_fit, df)$.pred
  elig_pred <- p <= 40; elig_true <- df$tramo == 40
  tibble(set = label, rmse = sqrt(mean((p - df$percentile_mid)^2)), tau_b = tau_b_fast(p, df$bracket),
         excl_at_40 = mean(!elig_pred[elig_true]), incl_at_40 = mean(!elig_true[elig_pred]))
}
holdout <- bind_rows(score(test, "test_dec2025"), score(jun, "wave_jun2026")) |>
  mutate(strategy = "mbo_rf", seed = seed, cv_best = min(evals$mean))

fresh_res <- fit_resamples(finalize_workflow(wf, best), folds_fresh, metrics = tuning_metrics)
fresh_cv <- collect_metrics(fresh_res) |> filter(.metric == "rmse")
stopifnot("fresh CV incomplete" = fresh_cv$n == V_FOLDS)

saveRDS(list(design_hash = DESIGN_HASH, mtry_max = MTRY_MAX,
             evals = evals, fold_evals = fold_evals, best = best,
             holdout = holdout, fresh_cv = fresh_cv, elapsed = elapsed,
             session = sessionInfo()), out_file)
cat("mbo_rf", seed, "done in", round(elapsed / 60, 1), "min | cv best", round(min(evals$mean), 4),
    "| fresh cv", round(fresh_cv$mean, 4), "| test rmse", round(holdout$rmse[1], 4), "\n")
