# 03b_surrogate_frames.R — approximate step-by-step reconstruction of the GauPro surrogate
# fitted internally by tune 2.1.0 (R/gp_helpers.R, tag v2.1.0): Matern 3/2 kernel, fixed
# nugget 1e-6 (nug.est = FALSE), 5 restarts, [0,1] transformed scale, raw resampled mean.
# Also evaluates tune's own check_gp() diagnostics (LOO R^2 > 0.1, coverage95 >= 0.1).
suppressPackageStartupMessages({library(dplyr); library(GauPro)})
lr_range <- c(-3, -0.5); depth_range <- c(1L, 12L); N_INIT2 <- 5L; SEEDS2 <- 1:5
encode <- function(lr, depth) data.frame(learn_rate = (log10(lr) - lr_range[1]) / diff(lr_range),
                                         tree_depth = (depth - depth_range[1]) / diff(depth_range))
gx <- expand.grid(learn_rate = seq(0, 1, length.out = 90), tree_depth = seq(0, 1, length.out = 90))

frames_for_seed <- function(ev, seed) {
  bind_rows(lapply(N_INIT2:nrow(ev), function(k) {
    e <- ev[seq_len(k), ]
    d <- encode(e$learn_rate, e$tree_depth); d$.outcome <- e$mean
    iter_i <- k - N_INIT2 + 1L
    set.seed(seed + iter_i)  # mirrors tune_bayes() seed progression per iteration
    gp <- tryCatch(
      gpkm(.outcome ~ ., data = d, kernel = k_Matern32(D = 2), verbose = 0, restarts = 5,
           nug.est = FALSE, parallel = FALSE),
      error = function(err) NULL
    )
    gp_ok <- FALSE; loo_r2 <- NA_real_; cov95 <- NA_real_
    if (!is.null(gp)) {
      sm <- tryCatch(summary(gp), error = function(err) NULL)
      if (!is.null(sm)) {
        r2v  <- sm$r.squaredLOO; covv <- sm$coverage95LOO
        loo_r2 <- if (length(r2v) == 1L) as.numeric(r2v) else NA_real_
        cov95  <- if (length(covv) == 1L) as.numeric(covv) else NA_real_
        gp_ok  <- isTRUE(is.finite(loo_r2) && loo_r2 > 0.1 && is.finite(cov95) && cov95 >= 0.1)
      }
      pr <- gp$pred(gx, se.fit = TRUE)
      best <- min(e$mean); s <- pmax(pr$se, .Machine$double.eps)
      z <- (best - pr$mean) / s
      tibble(k = k, u1 = gx$learn_rate, u2 = gx$tree_depth,
             learn_rate = 10^(lr_range[1] + gx$learn_rate * diff(lr_range)),
             tree_depth = depth_range[1] + gx$tree_depth * diff(depth_range),
             gp_mean = pr$mean, gp_sd = pr$se,
             ei = (best - pr$mean) * pnorm(z) + s * dnorm(z),
             gp_ok = gp_ok, loo_r2 = loo_r2, cov95 = cov95)
    } else {
      tibble(k = k, u1 = gx$learn_rate, u2 = gx$tree_depth,
             learn_rate = 10^(lr_range[1] + gx$learn_rate * diff(lr_range)),
             tree_depth = depth_range[1] + gx$tree_depth * diff(depth_range),
             gp_mean = NA_real_, gp_sd = NA_real_, ei = NA_real_,
             gp_ok = FALSE, loo_r2 = NA_real_, cov95 = NA_real_)
    }
  }))
}

for (s in SEEDS2) {
  bo_obj <- readRDS(sprintf("output/cache/surface_bo_%02d.rds", s))
  f <- sprintf("output/cache/surface_frames_gaupro_%02d.rds", s)
  if (file.exists(f) && identical(readRDS(f)$design_hash, bo_obj$design_hash)) next
  fr <- frames_for_seed(bo_obj$evals, s)
  saveRDS(list(design_hash = bo_obj$design_hash, frames = fr), f)
  diag_tbl <- fr |> distinct(k, gp_ok, loo_r2, cov95)
  cat(sprintf("frames seed %d done | gp_ok: %d/%d frames\n", s, sum(diag_tbl$gp_ok), nrow(diag_tbl)))
}
