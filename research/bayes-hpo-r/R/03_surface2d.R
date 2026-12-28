# 03_surface2d.R — 2-D slice (learn_rate x tree_depth, v2 clean):
# (1) dense brute-force reference grid (13 x 12 = 156 configs, RMSE + Kendall's tau-b),
# (2) 5 seeds each of Bayesian optimisation (GP+EI), Latin hypercube, and random search at budget 30.
source("R/00_setup.R")
suppressPackageStartupMessages(library(future))
dir.create("output/cache", recursive = TRUE, showWarnings = FALSE)
WORKERS <- as.integer(Sys.getenv("WORKERS", "5"))
N_INIT2 <- 5L; ITER2 <- 25L; BUDGET2 <- N_INIT2 + ITER2; SEEDS2 <- 1:5

spec2 <- boost_spec(learn_rate = tune(), tree_depth = tune(), min_n = 20)
wf2 <- workflow(rec, spec2)
lr_range <- c(-3, -0.5); depth_range <- c(1L, 12L)
params2 <- extract_parameter_set_dials(wf2) |>
  update(learn_rate = learn_rate(lr_range), tree_depth = tree_depth(depth_range))
pcols2 <- c("learn_rate", "tree_depth")

plan(multisession, workers = WORKERS)

# (1) Reference surface: 13 x 12 = 156 configurations, 5-fold CV each (RMSE and Kendall's tau-b).
# Compute tau-b in the main process from saved OOF predictions so multisession workers need no S3 globals.
ref_file <- "output/cache/surface_reference.rds"
ref_ok <- file.exists(ref_file) && local({ o <- readRDS(ref_file); identical(o$design_hash, DESIGN_HASH) && nrow(o$metrics) == 312L && all(o$metrics$n == V_FOLDS) })
if (!ref_ok) {
  ref_grid <- expand.grid(learn_rate = 10^seq(lr_range[1], lr_range[2], length.out = 13),
                          tree_depth = depth_range[1]:depth_range[2])
  ref <- tune_grid(wf2, folds, grid = ref_grid, metrics = tuning_metrics,
                   control = control_grid(parallel_over = "everything", save_pred = TRUE))
  rm_rmse <- collect_metrics(ref) |> filter(.metric == "rmse")
  stopifnot("surface reference incomplete folds" = all(rm_rmse$n == V_FOLDS))
  preds_dt <- as.data.table(collect_predictions(ref))
  tau_folds <- preds_dt[, .(tau = pcaPP::cor.fk(.pred, percentile_mid)),
                        by = .(learn_rate, tree_depth, id)]
  rm_tau <- as_tibble(tau_folds[, .(.metric = "kendall_tau", .estimator = "standard",
                                    mean = mean(tau), n = .N, std_err = sd(tau) / sqrt(.N)),
                                by = .(learn_rate, tree_depth)])
  rm <- bind_rows(rm_rmse |> select(learn_rate, tree_depth, .metric, .estimator, mean, n, std_err), rm_tau)
  stopifnot("surface tau incomplete" = all(rm$n == V_FOLDS), nrow(rm) == 2L * nrow(ref_grid))
  saveRDS(list(design_hash = DESIGN_HASH, metrics = rm), ref_file)
  rm(preds_dt, ref); gc()
}

design2 <- function(n) {
  g <- grid_space_filling(params2, size = n, type = "latin_hypercube")
  g$tree_depth <- as.integer(round(g$tree_depth))
  g[sample(nrow(g)), ]
}

# (2) 2-D runs at budget 30: bayes (5 LHS + 25 GP+EI), lhs (30), random (30) across 5 seeds.
for (s in SEEDS2) {
  # Bayesian optimisation
  f_bo <- sprintf("output/cache/surface_bo_%02d.rds", s)
  if (!(file.exists(f_bo) && identical(readRDS(f_bo)$design_hash, DESIGN_HASH))) {
    set.seed(s)
    g0 <- design2(N_INIT2)
    init <- tune_grid(wf2, folds, grid = g0, metrics = tuning_metrics,
                      control = control_grid(parallel_over = "resamples"))
    bo <- tune_bayes(wf2, folds, initial = init, iter = ITER2, param_info = params2,
                     metrics = tuning_metrics, objective = exp_improve(),
                     control = control_bayes(no_improve = Inf, seed = s, verbose = FALSE))
    raw <- collect_metrics(bo) |> filter(.metric == "rmse")
    stopifnot("2D BO incomplete folds" = all(raw$n == V_FOLDS), nrow(raw) == BUDGET2)
    ev0 <- raw |> filter(.iter == 0) |> inner_join(mutate(g0, eval_id = row_number()), by = pcols2)
    ev1 <- raw |> filter(.iter > 0) |> arrange(.iter) |> mutate(eval_id = N_INIT2 + row_number())
    ev <- bind_rows(ev0, ev1) |> arrange(eval_id) |> mutate(strategy = "bayes", seed = s, best_so_far = cummin(mean))
    stopifnot(identical(ev$eval_id, seq_len(BUDGET2)))
    saveRDS(list(design_hash = DESIGN_HASH, evals = ev), f_bo)
  }

  # Random and LHS comparators on the exact same 2-D slice
  for (st in c("random", "lhs")) {
    f_cmp <- sprintf("output/cache/surface_%s_%02d.rds", st, s)
    if (file.exists(f_cmp) && identical(readRDS(f_cmp)$design_hash, DESIGN_HASH)) next
    set.seed(s)
    g <- if (st == "random") grid_random(params2, size = BUDGET2) else design2(BUDGET2)
    r <- tune_grid(wf2, folds, grid = g, metrics = tuning_metrics,
                   control = control_grid(parallel_over = "everything"))
    raw <- collect_metrics(r) |> filter(.metric == "rmse")
    stopifnot("2D comparator incomplete folds" = all(raw$n == V_FOLDS), nrow(raw) == BUDGET2)
    ev <- raw |> inner_join(mutate(g, eval_id = row_number()), by = pcols2) |>
      arrange(eval_id) |> mutate(strategy = st, seed = s, best_so_far = cummin(mean))
    stopifnot(identical(ev$eval_id, seq_len(BUDGET2)))
    saveRDS(list(design_hash = DESIGN_HASH, evals = ev), f_cmp)
  }
}

plan(sequential)
cat("surface v2 done\n")
