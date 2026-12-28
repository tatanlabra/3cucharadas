# 09_glassbox.R — Exact TreeSHAP (global & grouped by 34 policy attributes) + faithful tabular LIME
# on the winning LightGBM model (v2 clean) evaluated on the untouched December 2025 holdout (18,319 hh).
# Run: /opt/entornos/bayes-hpo-r/bin/Rscript --vanilla R/09_glassbox.R
source("R/00_setup.R")
suppressPackageStartupMessages({
  library(lightgbm); library(glmnet); library(jsonlite)
})

set.seed(20261228L)
res <- readRDS("output/analysis.rds")
stopifnot("analysis.rds design hash mismatch" = identical(res$design_hash, DESIGN_HASH))

# Select winning model: global best CV configuration across all 2,500 valid evaluations
best_cfg <- res$best_row
cat("Winning model (global best CV):\n")
print(best_cfg[, c("strategy", "seed", "eval_id", "learn_rate", "tree_depth",
                   "min_n", "loss_reduction", "sample_size", "mtry", "mean", "std_err")])

# Prep recipe on train (73,259 hh) and bake train & untouched Dec 2025 holdout (18,319 hh)
rec_prep <- prep(rec, training = train)
tr_baked <- bake(rec_prep, new_data = NULL)
te_baked <- bake(rec_prep, new_data = test)

feat_cols <- setdiff(names(tr_baked), "percentile_mid")
stopifnot(length(feat_cols) == FULL_N_PREDS)

# Fit exact winning workflow via tidymodels/bonsai -> extract native lgb.Booster
win_spec <- boost_spec(
  learn_rate     = best_cfg$learn_rate,
  tree_depth     = as.integer(best_cfg$tree_depth),
  min_n          = as.integer(best_cfg$min_n),
  loss_reduction = best_cfg$loss_reduction,
  sample_size    = best_cfg$sample_size,
  mtry           = as.integer(best_cfg$mtry)
)
win_wf  <- workflow(rec, win_spec)
win_fit <- fit(win_wf, data = train)
booster <- extract_fit_engine(win_fit)

X_te <- as.matrix(te_baked[, feat_cols, drop = FALSE])
y_te <- test$percentile_mid
tramo_te <- test$tramo

# Native LightGBM predictions & exact TreeSHAP (Lundberg et al. 2020)
pred_wf   <- predict(win_fit, new_data = test)$.pred
pred_lgb  <- predict(booster, X_te)
stopifnot("workflow vs booster prediction mismatch" = max(abs(pred_wf - pred_lgb)) < 1e-8)

# Exact TreeSHAP contributions: ncol = length(feat_cols) + 1 (last col is base_value / bias)
shap_raw <- predict(booster, X_te, type = "contrib")
stopifnot(ncol(shap_raw) == length(feat_cols) + 1L)
base_val <- shap_raw[1, ncol(shap_raw)]
stopifnot("non-constant TreeSHAP bias" = max(abs(shap_raw[, ncol(shap_raw)] - base_val)) < 1e-10)
shap_feat <- shap_raw[, seq_len(length(feat_cols)), drop = FALSE]
colnames(shap_feat) <- feat_cols

# Hard efficiency gate: base_value + sum(phi_j) == y_hat on ALL 18,319 holdout households
max_eff_err <- max(abs(base_val + rowSums(shap_feat) - pred_lgb))
cat(sprintf("TreeSHAP exact efficiency max error across %d holdout hh: %.3e\n", nrow(X_te), max_eff_err))
stopifnot("TreeSHAP efficiency violated" = max_eff_err < 1e-7)

# Holdout performance check of winning model
tau_te  <- tau_b_fast(pred_lgb, tramo_te)
rmse_te <- sqrt(mean((pred_lgb - y_te)^2))
n_el40  <- sum(tramo_te == 40)
ord_te  <- order(pred_lgb)
pred_el40 <- logical(length(pred_lgb))
pred_el40[ord_te[seq_len(n_el40)]] <- TRUE
cutoff_40 <- pred_lgb[ord_te[n_el40]]
missed_per_1000 <- mean(!pred_el40[tramo_te == 40]) * 1000
cat(sprintf("Holdout metrics: tau_b=%.4f, RMSE=%.4f, cutoff_tramo40=%.3f, missed/1000=%.1f\n",
            tau_te, rmse_te, cutoff_40, missed_per_1000))

# ---- Group 64 baked dummy predictors back into the 34 real household attributes ----------------
raw_attrs <- setdiff(names(train), c("periodo", "tramo", "tramo_f", "bracket", "percentile_mid"))
map_col_to_attr <- function(cname) {
  if (cname %in% raw_attrs) return(cname)
  hits <- raw_attrs[startsWith(cname, paste0(raw_attrs, "_"))]
  stopifnot(length(hits) == 1L)
  hits
}
col_attr <- vapply(feat_cols, map_col_to_attr, character(1))

# Sum exact TreeSHAP across dummy columns of each raw attribute (additivity preserves exact efficiency)
shap_34 <- matrix(0, nrow = nrow(X_te), ncol = length(raw_attrs))
colnames(shap_34) <- raw_attrs
for (a in raw_attrs) {
  idx <- which(col_attr == a)
  shap_34[, a] <- if (length(idx) == 1L) shap_feat[, idx] else rowSums(shap_feat[, idx, drop = FALSE])
}
max_grp_err <- max(abs(base_val + rowSums(shap_34) - pred_lgb))
stopifnot("Grouped TreeSHAP efficiency violated" = max_grp_err < 1e-7)

# Policy block classification (aligned with conceptual PMT equation: D_h, E_h, V_h, T_h)
policy_blocks <- c(
  n_pers = "D", n_age_0_3 = "D", n_age_4_5 = "D", n_age_6_13 = "D", n_age_14_17 = "D",
  n_age_18_24 = "D", n_age_25_44 = "D", n_age_45_64 = "D", n_age_65_ = "D",
  n_women = "D", n_disab = "D", any_foreign = "D", any_indigenous = "D",
  head_female = "D", head_age = "D",
  n_working = "E", n_adults_not_working = "E", head_working = "E",
  school_max = "E", school_mean_adults = "E", school_head = "E",
  any_higher_ed = "E", n_school_age_not_attending = "E",
  dwelling_type = "V", site_tenure = "V", dwelling_tenure = "V",
  water_source = "V", water_distribution = "V", sanitation = "V",
  bedrooms = "V", main_occupant = "V", crowding = "V",
  region = "T", rural = "T"
)
stopifnot(setequal(names(policy_blocks), raw_attrs))

# Global TreeSHAP summary across all 18,319 holdout households
shap_global <- tibble(
  attr = raw_attrs,
  block = unname(policy_blocks[raw_attrs]),
  mean_abs_shap = colMeans(abs(shap_34)),
  mean_shap     = colMeans(shap_34),
  sd_shap       = apply(shap_34, 2, sd),
  p10_shap      = apply(shap_34, 2, quantile, probs = 0.10),
  p90_shap      = apply(shap_34, 2, quantile, probs = 0.90),
  dir_cor       = vapply(raw_attrs, function(a) {
    v <- test[[a]]
    if (is.numeric(v)) suppressWarnings(cor(v, shap_34[, a], use = "complete.obs")) else NA_real_
  }, numeric(1))
) |>
  arrange(desc(mean_abs_shap)) |>
  mutate(share = mean_abs_shap / sum(mean_abs_shap))

block_summary <- shap_global |>
  group_by(block) |>
  summarise(n_attrs = n(), sum_mean_abs = sum(mean_abs_shap), share = sum(share), .groups = "drop") |>
  arrange(desc(share))

cat("\n--- TOP 15 GLOBAL TREESHAP ATTRIBUTES (18,319 holdout hh) ---\n")
print(as.data.frame(head(shap_global, 15)), row.names = FALSE)
cat("\n--- POLICY BLOCK SHARES ---\n")
print(block_summary)

# ---- Pre-declared rule-based selection of 3 real holdout households (zero cherry-picking) ------
# Case A: Median predicted score among true bracket-40 households correctly placed in bracket 40
# Case B: Median predicted score among true upper-bracket (90-100) households
# Case C: Median predicted score among true bracket-40 households MISSED by fixed-coverage targeting
pick_median_idx <- function(mask) {
  ids <- which(mask)
  target <- median(pred_lgb[ids])
  ids[which.min(abs(pred_lgb[ids] - target))]
}
idx_A <- pick_median_idx(tramo_te == 40 & pred_el40)
idx_B <- pick_median_idx(tramo_te >= 90)
idx_C <- pick_median_idx(tramo_te == 40 & !pred_el40)

case_ids <- c(A_tramo40_ok = idx_A, B_tramo90_100 = idx_B, C_tramo40_excluido = idx_C)
cat("\n--- SELECTED RULE-BASED HOLDOUT CASES ---\n")
for (nm in names(case_ids)) {
  i <- case_ids[[nm]]
  cat(sprintf("%s (row %d): tramo=%d, y_mid=%d, y_hat=%.2f, cutoff40=%.2f, n_pers=%d, n_work=%d, n_not_work=%d, school_max=%d, school_mean=%.1f, head_age=%s, head_work=%d, disab=%d, region=%s, rural=%d, crowding=%.2f\n",
              nm, i, tramo_te[i], y_te[i], pred_lgb[i], cutoff_40,
              test$n_pers[i], test$n_working[i], test$n_adults_not_working[i],
              test$school_max[i], test$school_mean_adults[i], as.character(test$head_age[i]),
              test$head_working[i], test$n_disab[i], as.character(test$region[i]),
              test$rural[i], test$crowding[i]))
}

# ---- Faithful Tabular LIME (Ribeiro, Singh & Guestrin 2016) in the 34-attribute space ----------
# For each attribute j, interpretable binary indicator z_j = 1 iff neighbor shares x*'s exact
# category (factors/small integers) or training-quartile bin (continuous/multi-valued numeric).
# Perturbations replace z_j = 0 attributes by drawing empirical training values outside x*'s bin.
# Weighted ridge regression (glmnet, alpha = 0, exponential kernel width 0.75 * sqrt(p)) yields
# local linear weights w_j directly comparable in percentile-point units to TreeSHAP phi_j.
train_bins <- lapply(raw_attrs, function(a) {
  v <- train[[a]]
  if (is.factor(v) || length(unique(v)) <= 5L) {
    list(type = "discrete", vals = v)
  } else {
    qs <- unique(quantile(v, probs = c(0, 0.25, 0.5, 0.75, 1), na.rm = TRUE))
    list(type = "binned", breaks = qs, vals = v, bins = cut(v, breaks = qs, include.lowest = TRUE))
  }
})
names(train_bins) <- raw_attrs

run_lime_case <- function(row_idx, n_perm = 5000L, seed = 42L) {
  set.seed(seed)
  x_row <- test[row_idx, raw_attrs, drop = FALSE]
  p <- length(raw_attrs)
  # Sample keep probability per perturbation so neighborhood spans close and medium distances
  keep_prob <- runif(n_perm, 0.25, 0.95)
  Z <- matrix(0L, nrow = n_perm, ncol = p)
  colnames(Z) <- raw_attrs
  for (j in seq_len(p)) Z[, j] <- as.integer(runif(n_perm) < keep_prob)
  # Always include the original instance itself as row 1 (z = 1..1)
  Z[1, ] <- 1L

  # Build perturbed raw data frame preserving columns removed by step_rm() during bake()
  pert <- test[rep(row_idx, n_perm), , drop = FALSE]
  rownames(pert) <- NULL
  for (j in seq_len(p)) {
    a <- raw_attrs[j]
    off <- which(Z[, j] == 0L)
    if (!length(off)) next
    info <- train_bins[[a]]
    x_val <- x_row[[a]][1]
    if (info$type == "discrete") {
      pool <- info$vals[info$vals != x_val]
    } else {
      x_bin <- cut(x_val, breaks = info$breaks, include.lowest = TRUE)
      pool <- info$vals[info$bins != x_bin]
    }
    if (!length(pool)) pool <- info$vals
    pert[[a]][off] <- sample(pool, size = length(off), replace = TRUE)
  }
  pert_baked <- bake(rec_prep, new_data = pert)
  X_pert <- as.matrix(pert_baked[, feat_cols, drop = FALSE])
  y_pert <- predict(booster, X_pert)

  # Exponential kernel on Euclidean distance from z = (1,...,1), sigma = 0.75 * sqrt(p)
  dists <- sqrt(rowSums((1 - Z)^2))
  sigma <- 0.75 * sqrt(p)
  w <- exp(-(dists^2) / (sigma^2))

  # Weighted ridge regression (very light penalty to stabilize collinearity without shrinking signal)
  fit_g <- glmnet(Z, y_pert, weights = w, alpha = 0, lambda = 0.05, standardize = FALSE)
  cf <- as.numeric(coef(fit_g))
  intercept <- cf[1]
  beta <- cf[-1]
  names(beta) <- raw_attrs

  y_surr <- as.numeric(intercept + Z %*% beta)
  w_mean <- sum(w * y_pert) / sum(w)
  r2_local <- 1 - sum(w * (y_pert - y_surr)^2) / sum(w * (y_pert - w_mean)^2)
  # Also compute R² of top-8 sparse surrogate (classic LIME K=8)
  top8 <- names(sort(abs(beta), decreasing = TRUE))[1:8]
  fit_k8 <- lm(y_pert ~ ., data = as.data.frame(Z[, top8, drop = FALSE]), weights = w)
  y_k8 <- predict(fit_k8)
  r2_k8 <- 1 - sum(w * (y_pert - y_k8)^2) / sum(w * (y_pert - w_mean)^2)

  list(
    intercept = intercept,
    weights = beta,
    pred_true = y_pert[1],
    pred_lime = y_surr[1],
    r2_local = r2_local,
    r2_k8 = r2_k8,
    top8_weights = coef(fit_k8)
  )
}

case_results <- lapply(names(case_ids), function(nm) {
  i <- case_ids[[nm]]
  l1 <- run_lime_case(i, n_perm = 5000L, seed = 2026L + i)
  l2 <- run_lime_case(i, n_perm = 5000L, seed = 9026L + i)  # stability seed check
  stab_cor <- cor(l1$weights, l2$weights)
  cat(sprintf("LIME %s: pred=%.2f, lime_hat=%.2f, intercept=%.2f, R2_local=%.3f, R2_k8=%.3f, seed_stab_r=%.4f\n",
              nm, l1$pred_true, l1$pred_lime, l1$intercept, l1$r2_local, l1$r2_k8, stab_cor))

  tbl <- tibble(
    case = nm,
    row_id = i,
    attr = raw_attrs,
    block = unname(policy_blocks[raw_attrs]),
    raw_value = vapply(raw_attrs, function(a) as.character(test[[a]][i]), character(1)),
    shap = as.numeric(shap_34[i, raw_attrs]),
    lime = as.numeric(l1$weights[raw_attrs])
  ) |>
    arrange(desc(abs(shap)))

  list(
    case = nm, row_id = i, tramo = tramo_te[i], y_mid = y_te[i],
    y_hat = pred_lgb[i], base_val = base_val, cutoff_40 = cutoff_40,
    lime_intercept = l1$intercept, lime_hat = l1$pred_lime,
    lime_r2 = l1$r2_local, lime_r2_k8 = l1$r2_k8, lime_stab_r = stab_cor,
    table = tbl
  )
})
names(case_results) <- names(case_ids)

for (nm in names(case_results)) {
  cat("\n=== TITANIC-STYLE CONTRIBUTIONS:", nm, "===\n")
  print(as.data.frame(head(case_results[[nm]]$table, 12)), row.names = FALSE)
}

# Save outputs
glassbox <- list(
  design_hash = DESIGN_HASH,
  best_cfg = best_cfg,
  holdout_metrics = list(tau_b = tau_te, rmse = rmse_te, cutoff_40 = cutoff_40,
                         missed_per_1000 = missed_per_1000, n_holdout = nrow(test)),
  base_val = base_val,
  max_eff_err = max_eff_err,
  shap_global = shap_global,
  block_summary = block_summary,
  cases = case_results,
  # Store compact 2,000-row sample of holdout SHAP + raw values for beeswarm/directional plotting
  shap_sample = {
    set.seed(20261228L)
    s_idx <- sample.int(nrow(test), 2500L)
    list(
      idx = s_idx,
      shap_34 = shap_34[s_idx, , drop = FALSE],
      raw = test[s_idx, raw_attrs, drop = FALSE],
      tramo = tramo_te[s_idx],
      y_hat = pred_lgb[s_idx]
    )
  }
)
saveRDS(glassbox, "output/glassbox.rds")
dir.create("output/csv", recursive = TRUE, showWarnings = FALSE)
write.csv(shap_global, "output/csv/shap_global.csv", row.names = FALSE)
write.csv(bind_rows(lapply(case_results, `[[`, "table")), "output/csv/glassbox_cases.csv", row.names = FALSE)
cat("\nSaved output/glassbox.rds and CSVs.\n")
