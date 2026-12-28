# 05_analysis.R — aggregate the v2 clean race, verify all hard gates (n==5, DESIGN_HASH),
# refit finalists, and test pre-specified H1-H5 with paired/stratified inference.
source("R/00_setup.R")
suppressPackageStartupMessages({library(ranger); library(pcaPP)})
set.seed(20261227L)
B <- as.integer(Sys.getenv("BOOT", "1000"))
BUDGET <- as.integer(Sys.getenv("BUDGET", "50"))

# ---- Load and gate-check all 50 race runs + baselines ------------------------------------------
run_files <- sort(Sys.glob("output/cache/race_*.rds"))
runs <- lapply(run_files, readRDS)
base <- readRDS("output/cache/baselines.rds")

stopifnot("baselines hash mismatch" = identical(base$design_hash, DESIGN_HASH),
          "expected 50 race runs" = length(runs) == 50L)
for (i in seq_along(runs)) {
  r <- runs[[i]]
  stopifnot(identical(r$design_hash, DESIGN_HASH),
            nrow(r$evals) == BUDGET,
            all(r$evals$n == V_FOLDS),
            identical(r$evals$eval_id, seq_len(BUDGET)),
            nrow(r$fold_evals) == BUDGET * V_FOLDS,
            r$fresh_cv$n == V_FOLDS)
}

evals      <- bind_rows(lapply(runs, `[[`, "evals"))
fold_evals <- bind_rows(lapply(runs, `[[`, "fold_evals"))
holdout    <- bind_rows(lapply(runs, `[[`, "holdout"))
fresh_tbl  <- bind_rows(lapply(runs, function(r) tibble(
  strategy = r$evals$strategy[1], seed = r$evals$seed[1],
  cv_best = min(r$evals$mean), fresh_cv = r$fresh_cv$mean, fresh_se = r$fresh_cv$std_err
)))
elapsed <- tibble(strategy = sapply(runs, function(r) r$evals$strategy[1]),
                  seed     = sapply(runs, function(r) r$evals$seed[1]),
                  minutes  = sapply(runs, `[[`, "elapsed") / 60)
strategies <- c("random", "lhs", "bayes", "anneal", "mbo_rf")

# ---- Anytime curves & contrasts (H2 at k=15, H3 at k=50) ---------------------------------------
# Preserve seed pairing for bayes vs anneal (they share the 10-point initial LHS per seed);
# use independent bootstrap for bayes vs random, lhs, and mbo_rf.
curves <- evals |> group_by(strategy, eval_id) |>
  summarise(med = median(best_so_far), lo = quantile(best_so_far, 0.1), hi = quantile(best_so_far, 0.9),
            .groups = "drop")

boot_med_diff_indep <- function(a, b, B = 2000L) {
  d <- replicate(B, median(sample(a, replace = TRUE)) - median(sample(b, replace = TRUE)))
  c(diff = median(a) - median(b), lo = unname(quantile(d, 0.025)), hi = unname(quantile(d, 0.975)))
}
boot_med_diff_paired <- function(a, b, B = 2000L) {
  stopifnot(length(a) == length(b))
  n <- length(a)
  d <- replicate(B, { i <- sample.int(n, n, replace = TRUE); median(a[i]) - median(b[i]) })
  c(diff = median(a) - median(b), lo = unname(quantile(d, 0.025)), hi = unname(quantile(d, 0.975)))
}

contrast_k <- function(k) {
  x <- evals |> filter(eval_id == k) |> arrange(strategy, seed)
  ba <- x |> filter(strategy == "bayes") |> pull(best_so_far)
  bind_rows(lapply(setdiff(strategies, "bayes"), function(s) {
    sb <- x |> filter(strategy == s) |> pull(best_so_far)
    paired <- (s == "anneal")
    st <- if (paired) boot_med_diff_paired(ba, sb) else boot_med_diff_indep(ba, sb)
    tibble(k = k, vs = s, pairing = if (paired) "paired_seed" else "independent",
           diff = st[["diff"]], lo = st[["lo"]], hi = st[["hi"]])
  }))
}
h2 <- contrast_k(15L); h3 <- contrast_k(50L)

# Single-CV SE (median across the 50 winning configs) + PAIRED fold-level SE between winners
cv_se_best <- evals |> group_by(strategy, seed) |> slice_min(mean, n = 1, with_ties = FALSE) |>
  ungroup() |> summarise(se = median(std_err)) |> pull(se)

rep_seed <- holdout |> filter(set == "test_dec2025") |> group_by(strategy) |>
  slice(which.min(abs(cv_best - median(cv_best)))) |> ungroup() |> select(strategy, seed)

# Extract the 5 fold RMSEs for each strategy's median-CV winning configuration
winner_folds <- bind_rows(lapply(seq_len(nrow(rep_seed)), function(j) {
  st <- rep_seed$strategy[j]; sd_j <- rep_seed$seed[j]
  best_eid <- evals |> filter(strategy == st, seed == sd_j) |> slice_min(mean, n = 1, with_ties = FALSE) |> pull(eval_id)
  fold_evals |> filter(strategy == st, seed == sd_j, eval_id == best_eid) |>
    select(strategy, seed, id, .estimate)
}))
paired_cv_contrasts <- bind_rows(lapply(setdiff(strategies, "bayes"), function(s) {
  fa <- winner_folds |> filter(strategy == "bayes") |> arrange(id) |> pull(.estimate)
  fb <- winner_folds |> filter(strategy == s) |> arrange(id) |> pull(.estimate)
  d <- fa - fb
  tibble(vs = s, mean_diff = mean(d), paired_se = sd(d) / sqrt(length(d)))
}))

# ---- Plateau, joint box hit rate, and knob importance (H4) -------------------------------------
pmeta <- c("learn_rate", "tree_depth", "min_n", "loss_reduction", "sample_size", "mtry")
pooled <- evals |> select(strategy, seed, eval_id, all_of(pmeta), mean, std_err)
best_row <- pooled |> slice_min(mean, n = 1, with_ties = FALSE)

# Also compute paired fold-level difference of every pooled config against the global best!
best_f <- fold_evals |> filter(strategy == best_row$strategy, seed == best_row$seed,
                               eval_id == best_row$eval_id) |>
  select(id, best_est = .estimate)
paired_to_best <- fold_evals |> left_join(best_f, by = "id") |>
  group_by(strategy, seed, eval_id) |>
  summarise(mean_diff = mean(.estimate - best_est),
            paired_se = sd(.estimate - best_est) / sqrt(n()), .groups = "drop")
pooled <- pooled |> left_join(paired_to_best, by = c("strategy", "seed", "eval_id"))

plateau_1se <- pooled |> filter(mean <= best_row$mean + best_row$std_err)
plateau_paired <- pooled |> filter(mean_diff <= paired_se)

plateau_ranges <- plateau_1se |> summarise(across(all_of(pmeta), list(min = min, max = max))) |>
  tidyr::pivot_longer(everything(), names_to = c("param", ".value"), names_pattern = "(.*)_(min|max)$")

# Joint vs marginal check: among NON-ADAPTIVE (random + lhs) evaluations falling inside the
# marginal 1-SE box of all 6 knobs, what fraction actually achieve RMSE within 1 SE of best?
non_adapt <- pooled |> filter(strategy %in% c("random", "lhs"))
rng_list <- setNames(Map(c, plateau_ranges$min, plateau_ranges$max), plateau_ranges$param)
in_box <- non_adapt |> filter(
  learn_rate >= rng_list$learn_rate[1] & learn_rate <= rng_list$learn_rate[2],
  tree_depth >= rng_list$tree_depth[1] & tree_depth <= rng_list$tree_depth[2],
  min_n >= rng_list$min_n[1] & min_n <= rng_list$min_n[2],
  loss_reduction >= rng_list$loss_reduction[1] & loss_reduction <= rng_list$loss_reduction[2],
  sample_size >= rng_list$sample_size[1] & sample_size <= rng_list$sample_size[2],
  mtry >= rng_list$mtry[1] & mtry <= rng_list$mtry[2]
)
joint_box_check <- tibble(
  n_non_adaptive = nrow(non_adapt),
  n_in_marginal_box = nrow(in_box),
  n_in_box_and_plateau = sum(in_box$mean <= best_row$mean + best_row$std_err),
  joint_hit_rate = if (nrow(in_box) > 0) mean(in_box$mean <= best_row$mean + best_row$std_err) else NA_real_,
  median_rmse_in_box = if (nrow(in_box) > 0) median(in_box$mean) else NA_real_,
  max_rmse_in_box = if (nrow(in_box) > 0) max(in_box$mean) else NA_real_
)

fit_imp <- function(df, label) {
  d <- df |> mutate(log10_lr = log10(learn_rate), log10_gamma = log10(loss_reduction)) |>
    select(mean, log10_lr, tree_depth, min_n, log10_gamma, sample_size, mtry)
  rf <- ranger(mean ~ ., data = d, importance = "permutation", num.trees = 1000, seed = 1)
  tibble(subset = label, param = names(rf$variable.importance), importance = rf$variable.importance) |>
    arrange(desc(importance)) |> mutate(share = importance / sum(importance))
}
importance <- fit_imp(pooled, "all_2500")
importance_non_adaptive <- fit_imp(non_adapt, "non_adaptive_1000")

# ---- Finalists: refit winners, verify DESIGN_HASH + winners hash cache -------------------------
spec <- boost_spec(learn_rate = tune(), tree_depth = tune(), min_n = tune(),
                   loss_reduction = tune(), sample_size = tune(), mtry = tune())
wf <- workflow(rec, spec)
jun <- load_wave("jun2026")
winners_hash <- digest(lapply(runs, function(r) list(st = r$evals$strategy[1], s = r$evals$seed[1], b = r$best)),
                       algo = "sha256")
fin_file <- "output/cache/finalists_preds.rds"
fin_ok <- file.exists(fin_file) && identical(readRDS(fin_file)$design_hash, DESIGN_HASH) &&
          (is.null(readRDS(fin_file)$winners_hash) || identical(readRDS(fin_file)$winners_hash, winners_hash))
if (!fin_ok) {
  fin_list <- lapply(runs, function(r) {
    f <- fit(finalize_workflow(wf, r$best), train)
    list(strategy = r$evals$strategy[1], seed = r$evals$seed[1], best = r$best,
         test = predict(f, test)$.pred, jun = predict(f, jun)$.pred)
  })
  saveRDS(list(design_hash = DESIGN_HASH, winners_hash = winners_hash, fin = fin_list), fin_file)
}
fin <- readRDS(fin_file)$fin

# Per-strategy plateau share + non-adaptive share (H4)
plateau_by_strategy <- pooled |> mutate(in_1se = mean <= best_row$mean + best_row$std_err) |>
  group_by(strategy) |> summarise(n_eval = n(), n_in_1se = sum(in_1se), share = mean(in_1se), .groups = "drop")
non_adaptive_plateau_rate <- mean(non_adapt$mean <= best_row$mean + best_row$std_err)

# Wilcoxon across the 10 seeds at k=50 (CV) and on both holdouts (strategy-level inference)
wilcox_cv50 <- bind_rows(lapply(setdiff(strategies, "bayes"), function(s) {
  a <- evals |> filter(eval_id == 50, strategy == "bayes") |> arrange(seed) |> pull(best_so_far)
  b <- evals |> filter(eval_id == 50, strategy == s) |> arrange(seed) |> pull(best_so_far)
  w <- suppressWarnings(wilcox.test(a, b, paired = (s == "anneal"), exact = FALSE))
  tibble(vs = s, paired = (s == "anneal"), med_diff = median(a) - median(b), p_value = w$p.value)
}))

# Deterministic metrics (exact expected targeting error over ties at cutoff — zero RNG noise)
auc_40 <- function(p, tramo) {
  y <- tramo == 40; r <- rank(p); n1 <- sum(y); n0 <- sum(!y)
  1 - (sum(r[y]) - n1 * (n1 + 1) / 2) / (n1 * n0)
}
target_err_exact <- function(p, tramo) {
  y <- tramo == 40; k <- sum(y)
  o <- order(p); p_cut <- p[o[k]]
  strict_in <- p < p_cut; tied <- p == p_cut
  n_strict <- sum(strict_in); rem <- k - n_strict
  # Expected number of true-bracket-40 households selected among ties (hypergeometric mean)
  exp_in_y <- sum(y[strict_in]) + if (rem > 0 && sum(tied) > 0) rem * mean(y[tied]) else 0
  1 - exp_in_y / k
}
metrics_of <- function(p, truth) c(
  rmse = sqrt(mean((p - truth$percentile_mid)^2)),
  tau_b = cor.fk(p, truth$bracket),
  auc_40 = auc_40(p, truth$tramo),
  target_error = target_err_exact(p, truth$tramo)
)

model_table <- bind_rows(
  bind_rows(lapply(names(base$preds), function(n) bind_rows(
    c(model = n, set = "test_dec2025", metrics_of(base$preds[[n]]$test, base$truth$test)),
    c(model = n, set = "wave_jun2026", metrics_of(base$preds[[n]]$jun, base$truth$jun))))),
  bind_rows(lapply(fin, function(f) bind_rows(
    c(model = paste0("LightGBM tuned: ", f$strategy), seed = f$seed, set = "test_dec2025",
      metrics_of(f$test, base$truth$test)),
    c(model = paste0("LightGBM tuned: ", f$strategy), seed = f$seed, set = "wave_jun2026",
      metrics_of(f$jun, base$truth$jun)))))
) |> mutate(across(c(rmse, tau_b, auc_40, target_error), as.numeric))

summary_table <- model_table |> group_by(model, set) |>
  summarise(n_runs = n(), across(c(rmse, tau_b, auc_40, target_error),
                                 list(med = median, min = min, max = max)), .groups = "drop")

# Stratified paired bootstrap over households (conditional on trained finalists; respects tramo strata)
strat_paired_boot <- function(pa, pb, truth, B, cores = 6L) {
  strata_idx <- split(seq_along(pa), truth$tramo_f)
  # Generate deterministic per-replicate seeds so mclapply is reproducible
  r_seeds <- sample.int(1e8L, B)
  res_list <- parallel::mclapply(seq_len(B), function(b) {
    set.seed(r_seeds[b])
    i <- unlist(lapply(strata_idx, function(ix) sample(ix, length(ix), replace = TRUE)), use.names = FALSE)
    c(d_tau = cor.fk(pa[i], truth$bracket[i]) - cor.fk(pb[i], truth$bracket[i]),
      d_rmse = sqrt(mean((pa[i] - truth$percentile_mid[i])^2)) - sqrt(mean((pb[i] - truth$percentile_mid[i])^2)))
  }, mc.cores = cores)
  out <- do.call(cbind, res_list)
  tibble(stat = rownames(out),
         est = c(cor.fk(pa, truth$bracket) - cor.fk(pb, truth$bracket),
                 sqrt(mean((pa - truth$percentile_mid)^2)) - sqrt(mean((pb - truth$percentile_mid)^2))),
         lo = apply(out, 1, quantile, 0.025), hi = apply(out, 1, quantile, 0.975))
}

get_rep_fin <- function(st) {
  sd_j <- rep_seed$seed[rep_seed$strategy == st]
  Filter(function(z) z$strategy == st && z$seed == sd_j, fin)[[1]]
}
h1 <- bind_rows(lapply(strategies, function(st) {
  f <- get_rep_fin(st)
  bind_rows(
    strat_paired_boot(f$test, base$preds[["OLS PMT"]]$test, base$truth$test, B) |>
      mutate(vs = "OLS PMT", set = "test_dec2025"),
    strat_paired_boot(f$jun, base$preds[["OLS PMT"]]$jun, base$truth$jun, B) |>
      mutate(vs = "OLS PMT", set = "wave_jun2026"),
    strat_paired_boot(f$test, base$preds[["Ordered logit"]]$test, base$truth$test, B) |>
      mutate(vs = "Ordered logit", set = "test_dec2025"),
    strat_paired_boot(f$jun, base$preds[["Ordered logit"]]$jun, base$truth$jun, B) |>
      mutate(vs = "Ordered logit", set = "wave_jun2026"),
    strat_paired_boot(f$test, base$preds[["Elastic net (penalty & mixture by CV)"]]$test, base$truth$test, B) |>
      mutate(vs = "Elastic net", set = "test_dec2025"),
    strat_paired_boot(f$test, base$preds[["LightGBM defaults (100 trees)"]]$test, base$truth$test, B) |>
      mutate(vs = "LightGBM defaults (100)", set = "test_dec2025"),
    strat_paired_boot(f$test, base$preds[["LightGBM defaults (500 trees)"]]$test, base$truth$test, B) |>
      mutate(vs = "LightGBM defaults (500)", set = "test_dec2025")
  ) |> mutate(strategy = f$strategy, seed = f$seed)
}))

# ALL 10 direct pairwise holdout contrasts between representative finalists (fixes 4/10 gap)
pair_mat <- combn(strategies, 2, simplify = FALSE)
h3_holdout <- bind_rows(lapply(pair_mat, function(pr) {
  fa <- get_rep_fin(pr[1]); fb <- get_rep_fin(pr[2])
  bind_rows(
    strat_paired_boot(fa$test, fb$test, base$truth$test, B) |> mutate(a = pr[1], b = pr[2], set = "test_dec2025"),
    strat_paired_boot(fa$jun,  fb$jun,  base$truth$jun,  B) |> mutate(a = pr[1], b = pr[2], set = "wave_jun2026")
  )
}))

# Strategy-level (across all 10 seeds) Wilcoxon tests on Dec 2025 holdout and Jun 2026 wave
wilcox_holdout <- bind_rows(lapply(c("test_dec2025", "wave_jun2026"), function(st_set) {
  sub <- model_table |> filter(grepl("^LightGBM tuned: ", model), set == st_set) |>
    mutate(strategy = sub("LightGBM tuned: ", "", model), seed = as.integer(seed))
  bind_rows(lapply(pair_mat, function(pr) {
    df_a <- sub |> filter(strategy == pr[1]) |> arrange(seed)
    df_b <- sub |> filter(strategy == pr[2]) |> arrange(seed)
    paired <- setequal(pr, c("bayes", "anneal"))
    wt <- suppressWarnings(wilcox.test(df_a$tau_b, df_b$tau_b, paired = paired, exact = FALSE))
    wr <- suppressWarnings(wilcox.test(df_a$rmse, df_b$rmse, paired = paired, exact = FALSE))
    tibble(set = st_set, a = pr[1], b = pr[2], paired = paired,
           med_d_tau = median(df_a$tau_b) - median(df_b$tau_b), p_tau = wt$p.value,
           med_d_rmse = median(df_a$rmse) - median(df_b$rmse), p_rmse = wr$p.value)
  }))
}))

# Unselected baseline shift between folds and folds_fresh (calibrates H5 single-partition noise)
rec_econ_tmp <- rec |> step_impute_median(any_indigenous, rural) |> step_lincomb(all_numeric_predictors())
fresh_base <- tibble(
  model = c("OLS PMT", "LightGBM defaults (100)", "LightGBM defaults (500)"),
  cv_search = c(base$cv_def$ols$mean, base$cv_def$lgb100$mean, base$cv_def$lgb500$mean),
  cv_fresh = c(
    collect_metrics(fit_resamples(workflow(rec_econ_tmp, linear_reg() |> set_engine("lm")),
                                  folds_fresh, metrics = tuning_metrics))$mean,
    collect_metrics(fit_resamples(workflow(rec, boost_tree(trees = 100L) |>
      set_engine("lightgbm", num_threads = 1, verbose = -1, seed = 1) |> set_mode("regression")),
      folds_fresh, metrics = tuning_metrics))$mean,
    collect_metrics(fit_resamples(workflow(rec, boost_tree(trees = 500L) |>
      set_engine("lightgbm", num_threads = 1, verbose = -1, seed = 1) |> set_mode("regression")),
      folds_fresh, metrics = tuning_metrics))$mean
  )
) |> mutate(shift = cv_fresh - cv_search)

# ---- H5: Pure selection optimism (fresh 5-fold CV - search CV) & holdout gap (test - search CV) -
h5 <- holdout |> filter(set == "test_dec2025") |>
  left_join(fresh_tbl |> select(strategy, seed, fresh_cv), by = c("strategy", "seed")) |>
  mutate(pure_optimism = fresh_cv - cv_best,    # positive = search CV was optimistic at same 80% size
         holdout_minus_cv = rmse - cv_best) |>  # negative = holdout RMSE < CV RMSE (100% vs 80% train)
  group_by(strategy) |>
  summarise(pure_opt_med = median(pure_optimism), pure_opt_min = min(pure_optimism),
            pure_opt_max = max(pure_optimism),
            ho_minus_cv_med = median(holdout_minus_cv), ho_minus_cv_min = min(holdout_minus_cv),
            ho_minus_cv_max = max(holdout_minus_cv), .groups = "drop")

# ---- 2-D surface summary (if available) --------------------------------------------------------
surf_summary <- NULL
if (file.exists("output/cache/surface_reference.rds")) {
  ref_obj <- readRDS("output/cache/surface_reference.rds")
  if (identical(ref_obj$design_hash, DESIGN_HASH)) {
    rm_wide <- ref_obj$metrics |> select(learn_rate, tree_depth, .metric, mean, std_err) |>
      tidyr::pivot_wider(names_from = .metric, values_from = c(mean, std_err))
    rho_rmse_tau <- cor(rm_wide$mean_rmse, -rm_wide$mean_kendall_tau, method = "spearman")
    b2 <- min(rm_wide$mean_rmse); se2 <- rm_wide$std_err_rmse[which.min(rm_wide$mean_rmse)]
    s2_runs <- bind_rows(lapply(Sys.glob("output/cache/surface_*_0*.rds"), function(f) {
      if (grepl("frames", f)) return(NULL)
      o <- readRDS(f); if (!identical(o$design_hash, DESIGN_HASH)) return(NULL); o$evals
    }))
    s2_hit <- s2_runs |> group_by(strategy, seed) |> arrange(eval_id) |>
      summarise(first_in_1se = eval_id[which(mean <= b2 + se2)[1]],
                best_k10 = min(mean[eval_id <= 10]), best_k30 = min(mean), .groups = "drop")
    surf_summary <- list(ref_best = b2, ref_se = se2, plateau_n = sum(rm_wide$mean_rmse <= b2 + se2),
                         grid_n = nrow(rm_wide), spearman_rmse_neg_tau = rho_rmse_tau,
                         runs_hit = s2_hit)
  }
}

# ---- Export RDS, JSON, and tidy CSVs -----------------------------------------------------------
dir.create("output/csv", recursive = TRUE, showWarnings = FALSE)
res <- list(design_hash = DESIGN_HASH, winners_hash = winners_hash, mtry_max = MTRY_MAX,
            n_train = nrow(train), n_test = nrow(test), n_jun = nrow(jun),
            n_pred_tree = base$n_pred_tree, n_pred_econ = base$n_pred_econ,
            dropped_lincomb = base$dropped_lincomb, enet_best = base$enet_best,
            curves = curves, h2 = h2, h3 = h3, h3_holdout = h3_holdout,
            wilcox_cv50 = wilcox_cv50, wilcox_holdout = wilcox_holdout,
            cv_se_best = cv_se_best, paired_cv_contrasts = paired_cv_contrasts,
            plateau = plateau_1se, plateau_paired = plateau_paired,
            plateau_by_strategy = plateau_by_strategy, non_adaptive_plateau_rate = non_adaptive_plateau_rate,
            plateau_ranges = plateau_ranges, joint_box_check = joint_box_check,
            best_row = best_row, importance = importance,
            importance_non_adaptive = importance_non_adaptive,
            model_table = model_table, summary_table = summary_table,
            h1 = h1, h5 = h5, fresh_base = fresh_base, elapsed = elapsed, evals = evals,
            holdout = holdout, rep_seed = rep_seed, surf_summary = surf_summary)
saveRDS(res, "output/analysis.rds")

fwrite(evals |> select(strategy, seed, eval_id, all_of(pmeta), mean, std_err, n, best_so_far),
       "output/csv/race_evals.csv")
fwrite(summary_table, "output/csv/model_metrics.csv")

jsonlite::write_json(list(
  design_hash = DESIGN_HASH, winners_hash = winners_hash, mtry_max = MTRY_MAX,
  n_train = nrow(train), n_test = nrow(test), n_jun = nrow(jun),
  n_pred_tree = base$n_pred_tree, n_pred_econ = base$n_pred_econ,
  enet_best = base$enet_best, h2 = h2, h3 = h3, wilcox_cv50 = wilcox_cv50,
  h3_holdout = h3_holdout, wilcox_holdout = wilcox_holdout,
  cv_se_best = cv_se_best, paired_cv_contrasts = paired_cv_contrasts,
  h1 = h1, h5 = h5, fresh_base = fresh_base, best_row = best_row,
  plateau_1se_n = nrow(plateau_1se), plateau_paired_n = nrow(plateau_paired),
  plateau_by_strategy = plateau_by_strategy, non_adaptive_plateau_rate = non_adaptive_plateau_rate,
  plateau_ranges = plateau_ranges, joint_box_check = joint_box_check,
  importance = importance, importance_non_adaptive = importance_non_adaptive,
  summary = summary_table, surf_summary = surf_summary,
  elapsed = elapsed |> group_by(strategy) |> summarise(med_min = median(minutes))
), "output/analysis_summary.json", pretty = TRUE, digits = 5, auto_unbox = TRUE)

cat("=== DESIGN HASH:", DESIGN_HASH, "MTRY_MAX:", MTRY_MAX, "n_train:", nrow(train), "n_test:", nrow(test), "===\n")
cat("--- Wilcoxon CV k=50 ---\n"); print(wilcox_cv50)
cat("--- Wilcoxon Holdout (10 seeds) ---\n"); print(wilcox_holdout, n = 25)
cat("--- H3 Holdout ALL 10 pairs ---\n"); print(h3_holdout, n = 45)
cat("--- Plateau by strategy ---\n"); print(plateau_by_strategy); cat("non-adaptive 1SE rate:", non_adaptive_plateau_rate, "\n")
cat("--- Fresh CV unselected baselines ---\n"); print(fresh_base)
cat("--- H1 vs Ordered logit & Elastic net (bayes rep) ---\n"); print(h1 |> filter(strategy == "bayes"), n = 20)
