# 06_figures.R — static figures (SVG + PNG; EN/ES; light/dark; desktop/mobile) and HD 1080p
# animations (MP4 + WebP posters) for the v2 clean experiment.
# Run after 05_analysis.R and 03b_surrogate_frames.R.
suppressPackageStartupMessages({
  library(dplyr); library(tidyr); library(ggplot2); library(scales); library(ragg); library(patchwork)
})
source("R/theme_3c.R")
OUT <- Sys.getenv("FIG_OUT", "output/figures"); dir.create(OUT, recursive = TRUE, showWarnings = FALSE)
ANIM <- as.logical(Sys.getenv("ANIM", "TRUE"))

res <- readRDS("output/analysis.rds")
ref_obj <- readRDS("output/cache/surface_reference.rds")
bo_obj  <- readRDS("output/cache/surface_bo_01.rds")
fr_obj  <- readRDS("output/cache/surface_frames_gaupro_01.rds")
stopifnot(identical(res$design_hash, ref_obj$design_hash),
          identical(res$design_hash, bo_obj$design_hash),
          identical(res$design_hash, fr_obj$design_hash))

ref    <- ref_obj$metrics |> filter(.metric == "rmse")
path   <- bo_obj$evals |> arrange(eval_id)
frames <- fr_obj$frames
SEED_ANIM <- 1L  # declared before looking at the runs

L <- list(
  en = list(
    race_t = "Five tuners, one wide plateau: all medians end within 0.007 RMSE",
    race_s = "Best 5-fold CV RMSE so far (lower = better; y-axis zoomed to 21.28). Thin lines: 10 seeds;\nthick line: median; shaded band: 1 single-CV SE (%s, descriptive tolerance)",
    race_x = "Configurations tested (each = 5 LightGBM fits)", race_y = "Best CV error so far (RMSE, lower = better)",
    race_init = "← Start phase (10 tests)\nBO and annealing share the same start",
    se_lab = "Within 1 single-CV SE (descriptive tolerance)",
    surf_t = "How Bayes explores: what it believes, where it is blind, and the hidden map",
    surf_s = "Approximate GauPro Matérn 3/2 surrogate (fixed nugget 1e-6) vs. 156-test brute-force map (5 folds each)",
    surf_gp = "1. What Bayes believes (yellow = better)", surf_sd = "2. Where it is still blind (bright = doubt)",
    surf_ref = "3. The hidden truth (156 tests)",
    surf_fill = "CV error (RMSE, lower = better)", surf_sd_fill = "Surrogate doubt (SD)",
    surf_x = "Learning rate (slow → fast, log scale)", surf_y = "Tree depth (shallow → deep)",
    surf_leg = "dot = tested · ring = latest · arrow + × = next actual test · ✳ = best of 156 grid tests",
    plat_t = "There is no single magic setting: the optimum sits on a wide plateau",
    plat_s = "All %s valid evaluations (5/5 folds); highlighted: %s within 1 single-CV SE of the best (18.3%% in random + LHS)",
    plat_y = "CV error (RMSE, lower = better)",
    imp_t = "Only one knob really moves the error (same with or without adaptive search)",
    imp_s = "Normalized permutation importance in a surrogate random forest:\nall 2,500 evaluations vs. 1,000 non-adaptive evaluations (random + Latin hypercube)",
    imp_x = "Share of permutation importance", imp_all = "All 2,500 evals", imp_na = "Random + LHS only (1,000)",
    mod_t = "Changing the model moves the ranking; changing the tuner barely does",
    mod_s = "Kendall's tau-b between predicted percentile and true CSE bracket (higher = better ordering). Tuned: median and 10-seed range",
    mod_x = "Ranking quality (Kendall's tau-b, higher = better)",
    grp_lin = "Linear econometrics (no tuning)", grp_ml = "Gradient boosting (untuned vs. 5 tuners)",
    grp_leak = "Leakage diagnostic (adds mechanical rule)",
    set_test = "Dec 2025 holdout (18,319 households)",
    set_jun  = "Jun 2026 wave (91,782 households)",
    caption  = "Source: MDSF, BIDAT public RSH samples (Dec 2025, Jun 2026), CC BY. Analysis: 3cucharadas.cl",
    strat    = c(random = "Random search", lhs = "Latin hypercube",
                 bayes = "Bayesian opt. (GP+EI)", anneal = "Simulated annealing",
                 mbo_rf = "mlr3mbo (RF+EI)")
  ),
  es = list(
    race_t = "Cinco afinadores, una meseta ancha: las medianas cierran en 0,007 RMSE",
    race_s = "Mejor error RMSE de CV 5 folds (menor = mejor; eje acotado a 21,28). Líneas finas: 10 semillas;\nlínea gruesa: mediana; banda: 1 EE individual de CV (%s, tolerancia descriptiva)",
    race_x = "Configuraciones probadas (cada una = 5 ajustes LightGBM)", race_y = "Mejor error de CV (RMSE, menor = mejor)",
    race_init = "← Fase inicial (10 pruebas)\nBO y recocido comparten el mismo inicio",
    se_lab = "A menos de 1 EE individual de CV (tolerancia descriptiva)",
    surf_t = "Cómo busca Bayes: qué cree, dónde aún no sabe y cuál es la verdad oculta",
    surf_s = "Reconstrucción aproximada del sustituto bayesiano (GauPro Matérn 3/2) frente al mapa real de 156 pruebas",
    surf_gp = "1. Lo que Bayes cree (amarillo = mejor)", surf_sd = "2. Dónde aún no sabe (brillante = duda)",
    surf_ref = "3. La verdad oculta (156 pruebas)",
    surf_fill = "Error de CV (RMSE, menor = mejor)", surf_sd_fill = "Nivel de duda (DE)",
    surf_x = "Velocidad de aprendizaje (lento → rápido)", surf_y = "Profundidad del árbol (simple → profundo)",
    surf_leg = "punto = probado · anillo = último · flecha + × = siguiente prueba · ✳ = mejor de 156 pruebas",
    plat_t = "No hay una perilla mágica única: el óptimo vive en una meseta ancha",
    plat_s = "Las %s evaluaciones válidas (5/5 folds); destacadas: %s a menos de 1 EE individual (18,3%% en aleatoria + LHS)",
    plat_y = "Error de CV (RMSE, menor = mejor)",
    imp_t = "Solo una perilla mueve de verdad el error (con o sin búsqueda adaptativa)",
    imp_s = "Importancia por permutación normalizada en un random forest sustituto:\ntodas las evaluaciones (2.500) frente a las 1.000 no adaptativas (aleatoria + hipercubo latino)",
    imp_x = "Proporción de importancia por permutación", imp_all = "Todas las evals (2.500)", imp_na = "Solo aleatoria + LHS (1.000)",
    mod_t = "Cambiar el modelo mueve el ranking; cambiar el afinador casi no",
    mod_s = "Tau-b de Kendall entre percentil predicho y tramo CSE real (mayor = mejor orden). Afinados: mediana y rango de 10 semillas",
    mod_x = "Calidad del ordenamiento (tau-b de Kendall, mayor = mejor)",
    grp_lin = "Econometría lineal (sin afinar)", grp_ml = "Árboles impulsados (sin afinar vs. 5 afinadores)",
    grp_leak = "Diagnóstico de fuga (agrega regla mecánica)",
    set_test = "Holdout dic. 2025 (18.319 hogares)",
    set_jun  = "Ola jun. 2026 (91.782 hogares)",
    caption  = "Fuente: MDSF, muestras públicas RSH en BIDAT (dic. 2025, jun. 2026), CC BY. Análisis: 3cucharadas.cl",
    strat    = c(random = "Búsqueda aleatoria", lhs = "Hipercubo latino",
                 bayes = "Opt. bayesiana (GP+EI)", anneal = "Recocido simulado",
                 mbo_rf = "mlr3mbo (RF+EI)")
  )
)

num_lab <- function(lang, acc = 0.01) {
  if (lang == "es") label_number(accuracy = acc, big.mark = ".", decimal.mark = ",")
  else label_number(accuracy = acc, big.mark = ",", decimal.mark = ".")
}
fmt_int <- function(n, lang) {
  if (lang == "es") format(n, big.mark = ".", decimal.mark = ",")
  else format(n, big.mark = ",", decimal.mark = ".")
}

save_variants <- function(plot_fun, id, w = 12, h = 7.2, wm = 7, hm = 9) {
  if (identical(Sys.getenv("ONLY_RACE", "FALSE"), "TRUE") ||
      identical(Sys.getenv("ONLY_ANIM", "FALSE"), "TRUE")) return(invisible(NULL))
  for (lang in c("en", "es")) for (mode in c("light", "dark")) {
    p <- plot_fun(lang, mode, mobile = FALSE)
    base <- file.path(OUT, sprintf("%s-%s-%s", id, lang, mode))
    ggsave(paste0(base, "-desktop.svg"), p, width = w, height = h, device = grDevices::svg, bg = tokens[[mode]]$canvas)
    ggsave(paste0(base, "-desktop.png"), p, width = w, height = h, dpi = 160, device = agg_png, bg = tokens[[mode]]$canvas)
    pm <- plot_fun(lang, mode, mobile = TRUE)
    ggsave(paste0(base, "-mobile.svg"), pm, width = wm, height = hm, device = grDevices::svg, bg = tokens[[mode]]$canvas)
    ggsave(paste0(base, "-mobile.png"), pm, width = wm, height = hm, dpi = 160, device = agg_png, bg = tokens[[mode]]$canvas)
  }
}

# ---- Figure 1: the race ------------------------------------------------------------------------
race_plot <- function(lang, mode, mobile = FALSE, upto = 50L, live = FALSE) {
  tx <- L[[lang]]; st <- strategy_style(mode); tk <- tokens[[mode]]
  ev <- res$evals |> filter(eval_id <= upto)
  cv <- res$curves |> filter(eval_id <= upto)
  best_med <- min(res$curves$med[res$curves$eval_id == 50])
  ylim <- c(best_med - 0.02, 21.28)
  ends <- cv |> group_by(strategy) |> filter(eval_id == max(eval_id)) |> ungroup() |> arrange(med)
  se_str <- sprintf("%.3f", res$cv_se_best)
  if (lang == "es") se_str <- sub("\\.", ",", se_str)
  fmt3 <- function(x) { s <- sprintf("%.3f", x); if (lang == "es") sub("\\.", ",", s) else s }
  sub_txt <- sprintf(tx$race_s, se_str)
  if (live) {
    sub_txt <- if (lang == "es") {
      if (upto <= 10L) sprintf("Intento %d de 50 — Fase inicial: cada estrategia da sus primeros 10 pasos.\nTodas bajan rápido desde los errores altos hacia el mismo piso.", upto)
      else if (upto <= 19L) sprintf("Intento %d de 50 — Bayes ya usa su mapa para proponer combinaciones.\nPero las cinco estrategias ya entraron en la franja verde de empate.", upto)
      else if (upto < 50L) sprintf("Intento %d de 50 — Meseta plana: las curvas apenas se mueven.\nCada mejora nueva es solo de milésimas dentro de la misma zona buena.", upto)
      else "Cierre (intento 50 de 50) — Las cinco medianas quedan a solo 0,007 puntos.\nEso es casi un noveno de la franja verde (0,061): un empate práctico."
    } else {
      if (upto <= 10L) sprintf("Trial %d of 50 — Start phase: every strategy runs its first 10 trials.\nAll five drop quickly from high errors toward the same floor.", upto)
      else if (upto <= 19L) sprintf("Trial %d of 50 — Bayes now uses its map to propose trials.\nYet all five strategies are already inside the green tie band.", upto)
      else if (upto < 50L) sprintf("Trial %d of 50 — Flat plateau: the curves barely budge.\nEvery new gain is only a few thousandths inside the same good zone.", upto)
      else "Finish (trial 50 of 50) — All five medians end within 0.007 points.\nThat is roughly one-ninth of the green band (0.061): a practical tie."
    }
  }
  p <- ggplot() +
    annotate("rect", xmin = 0.5, xmax = 10.5, ymin = -Inf, ymax = Inf, fill = tk$grid, alpha = 0.22) +
    annotate("rect", xmin = 1, xmax = 50, ymin = best_med, ymax = best_med + res$cv_se_best,
             fill = tk$accent, alpha = 0.13) +
    annotate("text", x = if (live) 11.0 else 49.5, y = best_med + res$cv_se_best, label = tx$se_lab,
             hjust = if (live) 0 else 1, vjust = -0.4,
             colour = tk$accent, family = font_family, size = if (mobile) 3 else 4) +
    annotate("text", x = 10.8, y = ylim[1] + 0.003, label = tx$race_init, hjust = 0, vjust = 0, colour = tk$muted,
             family = font_family, size = if (mobile) 3 else 4, lineheight = 0.95) +
    geom_line(data = ev, aes(eval_id, best_so_far, group = interaction(strategy, seed), colour = strategy),
              alpha = 0.16, linewidth = 0.35) +
    geom_line(data = cv, aes(eval_id, med, colour = strategy, linetype = strategy), linewidth = 1.25) +
    geom_point(data = ends, aes(eval_id, med, colour = strategy, shape = strategy), size = 3.0) +
    scale_colour_manual(values = st$colour, labels = tx$strat, name = NULL) +
    scale_linetype_manual(values = st$linetype, labels = tx$strat, name = NULL) +
    scale_shape_manual(values = st$shape, labels = tx$strat, name = NULL) +
    scale_x_continuous(limits = c(1, 50), breaks = c(1, 10, 20, 30, 40, 50)) +
    scale_y_continuous(labels = num_lab(lang)) +
    coord_cartesian(ylim = ylim) +
    labs(title = tx$race_t, subtitle = if (mobile) NULL else sub_txt, x = tx$race_x, y = tx$race_y,
         caption = tx$caption) +
    theme_3c(mode, base_size = if (mobile) 11 else 15) +
    theme(legend.key.width = unit(1.6, "cm")) +
    guides(colour = guide_legend(nrow = if (mobile) 3 else 2),
           linetype = guide_legend(nrow = if (mobile) 3 else 2),
           shape = guide_legend(nrow = if (mobile) 3 else 2))
  if (live && !mobile) {
    gap <- max(ends$med) - min(ends$med)
    hdr <- if (lang == "es") sprintf("Marcador en intento %d (menor = mejor)", upto)
           else sprintf("Scoreboard at trial %d (lower = better)", upto)
    ftr <- if (lang == "es") sprintf("Brecha 1.º vs 5.º: %s RMSE", fmt3(gap))
           else sprintf("Gap 1st vs 5th: %s RMSE", fmt3(gap))
    rows <- sprintf("%d. %s: %s", seq_len(nrow(ends)), tx$strat[ends$strategy], vapply(ends$med, fmt3, character(1)))
    box_txt <- paste(c(hdr, rows, ftr), collapse = "\n")
    p <- p + annotate("label", x = 49.5, y = 21.279, label = box_txt, hjust = 1, vjust = 1,
                      family = font_family, size = 3.4, lineheight = 1.15,
                      fill = alpha(tk$canvas, 0.92), colour = tk$ink, label.size = 0.35,
                      label.padding = unit(0.45, "lines"))
  }
  p
}
save_variants(race_plot, "fig1-race")

# ---- Figure 3: plateau -------------------------------------------------------------------------
pmeta <- c("learn_rate", "tree_depth", "min_n", "loss_reduction", "sample_size", "mtry")
plateau_plot <- function(lang, mode, mobile = FALSE) {
  tx <- L[[lang]]; tk <- tokens[[mode]]
  best <- res$best_row
  lv <- c("log10(learn_rate)", "tree_depth", "min_n", "log10(loss_reduction)", "sample_size", "mtry")
  d <- res$evals |> mutate(in_plateau = mean <= best$mean + best$std_err,
                           learn_rate = log10(learn_rate), loss_reduction = log10(loss_reduction)) |>
    pivot_longer(all_of(pmeta), names_to = "param", values_to = "value") |>
    mutate(param = factor(lv[match(param, pmeta)], levels = lv))
  ytop <- best$mean + 1.2
  ggplot(d, aes(value, mean)) +
    geom_point(data = filter(d, !in_plateau), colour = tk$muted, alpha = 0.25, size = 1.2, shape = 1) +
    geom_point(data = filter(d, in_plateau), colour = tk$accent, alpha = 0.9, size = 2, shape = 16) +
    geom_hline(yintercept = best$mean + best$std_err, colour = tk$accent, linetype = "dashed", linewidth = 0.45) +
    facet_wrap(~param, scales = "free_x", ncol = if (mobile) 2 else 3) +
    scale_x_continuous(labels = num_lab(lang, 0.1), breaks = breaks_pretty(4)) +
    scale_y_continuous(labels = num_lab(lang, 0.5)) +
    coord_cartesian(ylim = c(best$mean - 0.05, ytop)) +
    labs(title = tx$plat_t,
         subtitle = sprintf(tx$plat_s, fmt_int(nrow(res$evals), lang), fmt_int(nrow(res$plateau), lang)),
         x = NULL, y = tx$plat_y, caption = tx$caption) +
    theme_3c(mode, base_size = if (mobile) 11 else 15)
}
save_variants(plateau_plot, "fig3-plateau")

# ---- Figure 4: importance (pooled vs non-adaptive) ---------------------------------------------
imp_plot <- function(lang, mode, mobile = FALSE) {
  tx <- L[[lang]]; tk <- tokens[[mode]]
  d <- bind_rows(res$importance, res$importance_non_adaptive) |>
    mutate(param = recode(param, log10_lr = "learn_rate (log10)", log10_gamma = "loss_reduction (log10)"),
           sub_lab = ifelse(subset == "all_2500", tx$imp_all, tx$imp_na))
  ord <- d |> filter(subset == "all_2500") |> arrange(share) |> pull(param)
  d$param <- factor(d$param, levels = ord)
  cols <- setNames(c(tk$accent, tokens[[mode]]$series[2]), c(tx$imp_all, tx$imp_na))
  shps <- setNames(c(16, 17), c(tx$imp_all, tx$imp_na))
  ggplot(d, aes(share, param, colour = sub_lab, shape = sub_lab)) +
    geom_segment(data = filter(d, subset == "all_2500"), aes(x = 0, xend = share, y = param, yend = param),
                 colour = tk$grid, linewidth = 0.9, inherit.aes = FALSE) +
    geom_point(size = 4, position = position_dodge(width = 0.35)) +
    geom_text(data = filter(d, subset == "all_2500"),
              aes(label = percent(share, accuracy = 0.1, decimal.mark = if (lang == "es") "," else ".")),
              nudge_x = 0.055, colour = tk$ink, family = font_family, size = 4, show.legend = FALSE) +
    scale_colour_manual(values = cols, name = NULL) +
    scale_shape_manual(values = shps, name = NULL) +
    scale_x_continuous(labels = percent, limits = c(0, max(d$share) + 0.11)) +
    labs(title = tx$imp_t, subtitle = if (mobile) NULL else tx$imp_s, x = tx$imp_x, y = NULL, caption = tx$caption) +
    theme_3c(mode, base_size = if (mobile) 11 else 15)
}
save_variants(imp_plot, "fig4-importance", h = 6.2)

# ---- Figure 5: models ---------------------------------------------------------------------------
models_plot <- function(lang, mode, mobile = FALSE) {
  tx <- L[[lang]]; tk <- tokens[[mode]]
  es_base_map <- c(
    "OLS PMT" = "OLS PMT (econometría lineal)",
    "Ordered logit" = "Logit ordenado",
    "Elastic net (penalty & mixture by CV)" = "Elastic net (penalización y mezcla CV)",
    "LightGBM defaults (100 trees)" = "LightGBM por defecto (100 árboles)",
    "LightGBM defaults (500 trees)" = "LightGBM por defecto (500 árboles)",
    "OLS PMT + assets flag (rule leak)" = "OLS PMT + MEDIOS_ACTIVOS (fuga)",
    "LightGBM defaults + assets flag (rule leak)" = "LightGBM + MEDIOS_ACTIVOS (fuga)"
  )
  d <- res$summary_table |>
    mutate(set_lab = ifelse(set == "test_dec2025", tx$set_test, tx$set_jun),
           leak = grepl("leak", model), tuned = grepl("tuned", model),
           group = case_when(leak ~ tx$grp_leak,
                             grepl("LightGBM", model) ~ tx$grp_ml,
                             TRUE ~ tx$grp_lin),
           group = factor(group, levels = c(tx$grp_leak, tx$grp_ml, tx$grp_lin)),
           model_lab = sub("LightGBM tuned: ", "", model),
           model_lab = ifelse(tuned, paste0("LightGBM + ", tx$strat[model_lab]),
                              if (lang == "es") coalesce(unname(es_base_map[model_lab]), model_lab) else model_lab))
  ord <- d |> filter(set == "test_dec2025") |> arrange(tau_b_med) |> pull(model_lab)
  d$model_lab <- factor(d$model_lab, levels = unique(ord))
  # Color + shape encode the three conceptual blocks so the visual hierarchy is obvious in 2 seconds
  g_cols <- setNames(c(tokens[[mode]]$series[3], tk$accent, tokens[[mode]]$series[2]),
                     c(tx$grp_leak, tx$grp_ml, tx$grp_lin))
  g_shps <- setNames(c(4, 16, 15), c(tx$grp_leak, tx$grp_ml, tx$grp_lin))
  ggplot(d, aes(tau_b_med, model_lab, colour = group, shape = group)) +
    geom_segment(aes(x = tau_b_min, xend = tau_b_max, yend = model_lab), linewidth = 2.4, alpha = 0.45) +
    geom_point(size = 3.5) +
    geom_text(aes(label = sprintf(if (lang == "es") "%.3f" else "%.3f", tau_b_med) |>
                    (\(s) if (lang == "es") sub("\\.", ",", s) else s)()),
              nudge_x = 0.0085, size = if (mobile) 2.9 else 3.4, family = font_family,
              colour = tk$muted, show.legend = FALSE) +
    scale_colour_manual(values = g_cols, name = NULL) +
    scale_shape_manual(values = g_shps, name = NULL) +
    facet_grid(group ~ set_lab, scales = "free_y", space = "free_y") +
    scale_x_continuous(labels = num_lab(lang, 0.01), expand = expansion(mult = c(0.06, 0.14))) +
    labs(title = tx$mod_t, subtitle = if (mobile) NULL else tx$mod_s, x = tx$mod_x, y = NULL, caption = tx$caption) +
    theme_3c(mode, base_size = if (mobile) 10.5 else 14.5) +
    theme(strip.text.y = element_blank(), panel.spacing.y = unit(0.9, "lines")) +
    guides(colour = guide_legend(nrow = if (mobile) 3 else 2), shape = guide_legend(nrow = if (mobile) 3 else 2))
}
save_variants(models_plot, "fig5-models", h = 7.6, hm = 11)

# ---- Figure 2: 3-panel surrogate dashboard (GP Mean | GP Uncertainty | Brute-force ref) ---------
lr_range <- c(-3, -0.5); depth_range <- c(1L, 12L)
u1 <- function(lr) (log10(lr) - lr_range[1]) / diff(lr_range)
u2 <- function(d)  (d - depth_range[1]) / diff(depth_range)
lr_breaks <- c(0.001, 0.003, 0.01, 0.03, 0.1, 0.3)
lr_vals <- sort(unique(ref$learn_rate))
tile_w <- diff(u1(lr_vals))[1]; tile_h <- 1 / diff(depth_range)
fill_lim <- c(min(ref$mean), quantile(ref$mean, 0.75))
sd_lim   <- c(0, max(frames$gp_sd, na.rm = TRUE))
ref_best <- ref |> slice_min(mean, n = 1, with_ties = FALSE) |>
  transmute(u1 = u1(learn_rate), u2 = u2(tree_depth), mean = mean, std_err = std_err)
ref_plateau_cut <- ref_best$mean + ref_best$std_err
ref_plateau_n   <- sum(ref$mean <= ref_plateau_cut)
ref_tiles <- ref |> transmute(u1 = u1(learn_rate), u2 = u2(tree_depth), value = mean,
                              in_plat = mean <= ref_plateau_cut, w = tile_w, h = tile_h)

surface_dashboard <- function(lang, mode, k, mobile = FALSE, live_sub = FALSE) {
  tx <- L[[lang]]; tk <- tokens[[mode]]
  fk <- frames |> filter(k == !!k)
  pts <- path |> filter(eval_id <= k) |> mutate(u1 = u1(learn_rate), u2 = u2(tree_depth))
  last_pt <- filter(pts, eval_id == max(eval_id))
  # Actual recorded next evaluation (NOT argmax EI on a fractional-depth raster!)
  nxt <- if (k < max(path$eval_id)) path |> filter(eval_id == k + 1L) |>
    mutate(u1 = u1(learn_rate), u2 = u2(tree_depth)) else NULL
  jump_seg <- if (!is.null(nxt)) tibble(x = last_pt$u1, y = last_pt$u2, xend = nxt$u1, yend = nxt$u2) else NULL
  best_k <- min(pts$mean)
  base_sz <- if (mobile) 10.5 else 13.5

  mk_panel <- function(body, title_txt, show_y = TRUE) {
    halo_col <- if (mode == "dark") "#0e1117" else "#ffffff"
    mark_col <- if (mode == "dark") "#ffffff" else "#161616"
    body +
      geom_point(data = pts, aes(u1, u2), shape = 21, fill = tk$canvas, colour = tk$ink, size = 2.4, stroke = 0.7) +
      { if (!is.null(jump_seg)) list(
          geom_segment(data = jump_seg, aes(x = x, y = y, xend = xend, yend = yend),
                       colour = halo_col, linewidth = 1.6, alpha = 0.75,
                       arrow = arrow(length = unit(0.22, "cm"), type = "closed")),
          geom_segment(data = jump_seg, aes(x = x, y = y, xend = xend, yend = yend),
                       colour = mark_col, linewidth = 0.85,
                       arrow = arrow(length = unit(0.20, "cm"), type = "closed"))) } +
      geom_point(data = last_pt, aes(u1, u2), shape = 21, fill = NA,
                 colour = halo_col, size = 6.2, stroke = 2.2) +
      geom_point(data = last_pt, aes(u1, u2), shape = 21, fill = NA,
                 colour = mark_col, size = 5.6, stroke = 1.1) +
      { if (!is.null(nxt)) list(
          geom_point(data = nxt, aes(u1, u2), shape = 4, colour = halo_col, size = 5.2, stroke = 2.6),
          geom_point(data = nxt, aes(u1, u2), shape = 4, colour = mark_col, size = 4.6, stroke = 1.4)) } +
      scale_x_continuous(breaks = u1(lr_breaks),
                         labels = if (lang == "es") c("0,001", "", "0,01", "", "0,1", "0,3") else c("0.001", "", "0.01", "", "0.1", "0.3")) +
      scale_y_continuous(breaks = u2(c(1, 3, 6, 9, 12)), labels = c(1, 3, 6, 9, 12)) +
      coord_cartesian(xlim = c(-tile_w / 2, 1 + tile_w / 2), ylim = c(-tile_h / 2, 1 + tile_h / 2), expand = FALSE) +
      labs(title = title_txt, x = tx$surf_x, y = if (show_y) tx$surf_y else NULL) +
      theme_3c(mode, base_size = base_sz) +
      theme(panel.grid = element_blank(), legend.position = "bottom",
            legend.margin = margin(t = 6),
            plot.title = element_text(size = rel(0.95), face = "bold", margin = margin(b = 4)),
            plot.margin = margin(6, 10, 6, 6))
  }

  cb_guide <- guide_colorbar(title.position = "top", title.hjust = 0.5,
                             barwidth = unit(if (mobile) 4.5 else 5.2, "cm"),
                             barheight = unit(0.28, "cm"))
  p1 <- mk_panel(
    ggplot() + geom_raster(data = fk, aes(u1, u2, fill = gp_mean), interpolate = TRUE) +
      scale_fill_viridis_c(option = "cividis", direction = -1, limits = fill_lim, oob = squish,
                           breaks = c(21.4, 21.8, 22.2), labels = num_lab(lang, 0.1),
                           name = tx$surf_fill, guide = cb_guide),
    sprintf("%s (k = %d)", tx$surf_gp, k), show_y = TRUE
  )
  p2 <- mk_panel(
    ggplot() + geom_raster(data = fk, aes(u1, u2, fill = gp_sd), interpolate = TRUE) +
      scale_fill_viridis_c(option = "magma", direction = 1, limits = sd_lim, oob = squish,
                           breaks = c(0.0, 0.2, 0.4), labels = num_lab(lang, 0.1),
                           name = tx$surf_sd_fill, guide = cb_guide),
    tx$surf_sd, show_y = mobile
  )
  plat_lab <- if (lang == "es") sprintf("Meseta buena\n(%d / 156)", ref_plateau_n)
              else sprintf("Good plateau\n(%d / 156)", ref_plateau_n)
  p3 <- mk_panel(
    ggplot() + geom_tile(data = ref_tiles, aes(u1, u2, fill = value, width = w, height = h)) +
      geom_tile(data = filter(ref_tiles, in_plat), aes(u1, u2, width = w, height = h),
                fill = NA, colour = "#0e1117", linewidth = 0.45, linetype = "dotted") +
      annotate("label", x = 0.62, y = 0.28, label = plat_lab, size = if (mobile) 2.7 else 3.2,
               family = font_family, fill = alpha(tk$canvas, 0.88), colour = tk$ink,
               label.size = 0.25, lineheight = 0.95) +
      geom_point(data = ref_best, aes(u1, u2), shape = 8, colour = "#0e1117", size = 4.6, stroke = 1.8) +
      geom_point(data = ref_best, aes(u1, u2), shape = 8, colour = "#ffffff", size = 4.2, stroke = 0.9) +
      scale_fill_viridis_c(option = "cividis", direction = -1, limits = fill_lim, oob = squish,
                           breaks = c(21.4, 21.8, 22.2), labels = num_lab(lang, 0.1),
                           name = tx$surf_fill, guide = cb_guide),
    tx$surf_ref, show_y = mobile
  )

  fmt3 <- function(x) {
    s <- sprintf("%.3f", x)
    if (lang == "es") sub("\\.", ",", s) else s
  }
  gp_pass <- isTRUE(fk$gp_ok[1])
  phase_txt <- if (lang == "es") {
    if (k == 5L) "Arranque: 5 pruebas iniciales repartidas antes de que Bayes decida nada."
    else if (!gp_pass) "Aún con pocos puntos, el mapa es inestable: salta a una zona alejada."
    else if (best_k > ref_plateau_cut) "Evita la franja azul de error alto y apunta hacia terreno prometedor."
    else if (k <= 12L) "Ya tocó la franja amarilla buena; ahora afina su mapa alrededor de esa zona."
    else if (k < 30L) "Concentra los intentos dentro de la meseta amarilla y apaga la duda cercana."
    else "Fin: Bayes aprendió el mapa y metió casi todos sus intentos en la zona buena."
  } else {
    if (k == 5L) "Start: 5 initial spread-out trials before Bayes proposes anything."
    else if (!gp_pass) "With few points the map is still unstable: jumps to an untested area."
    else if (best_k > ref_plateau_cut) "Avoids the dark high-error zone and moves toward promising ground."
    else if (k <= 12L) "Already hit the yellow good band; now sharpens its map around that valley."
    else if (k < 30L) "Focuses trials inside the yellow plateau and turns off nearby doubt."
    else "Finish: Bayes learned the map and placed almost every trial in the good zone."
  }
  sub_txt <- if (live_sub) {
    if (lang == "es") sprintf("Paso %d de 30  ·  Mejor error hallado: %s  (óptimo real: %s)\n%s",
                              k, fmt3(best_k), fmt3(ref_best$mean), phase_txt)
    else sprintf("Step %d of 30  ·  Best error found: %s  (hidden optimum: %s)\n%s",
                 k, fmt3(best_k), fmt3(ref_best$mean), phase_txt)
  } else tx$surf_s

  ncol_p <- if (mobile) 1 else 3
  (p1 + p2 + p3 + plot_layout(ncol = ncol_p)) +
    plot_annotation(
      title = tx$surf_t,
      subtitle = if (mobile) NULL else sub_txt,
      caption = paste0(tx$caption, "\n", tx$surf_leg),
      theme = theme_3c(mode, base_size = if (mobile) 11 else 15) +
        theme(plot.margin = margin(14, 18, 12, 18))
    )
}

for (kk in c(5L, 10L, 20L, 30L)) {
  save_variants(function(lang, mode, mobile) surface_dashboard(lang, mode, kk, mobile, live_sub = FALSE),
                sprintf("fig2-surrogate-k%02d", kk), w = 14.5, h = 6.2, wm = 6.5, hm = 15)
}

# ---- HD 1080p animations (MP4 H.264 yuv420p + PNG posters) -------------------------------------
if (ANIM) {
  suppressPackageStartupMessages(library(av))
  render_sequence <- function(slides, file, fps, poster_idx, mode) {
    tmp <- tempfile("frames"); dir.create(tmp)
    i <- 0L
    poster_src <- NULL
    for (s_idx in seq_along(slides)) {
      sl <- slides[[s_idx]]
      p <- sl$plot()
      reps <- as.integer(sl$reps)
      png_j <- file.path(tmp, sprintf("f%05d.png", i + 1L))
      agg_png(png_j, width = 1920, height = 1080, res = 144, background = tokens[[mode]]$canvas)
      print(p); dev.off()
      if (s_idx == poster_idx) poster_src <- png_j
      if (reps > 1L) for (r in 2:reps) file.copy(png_j, file.path(tmp, sprintf("f%05d.png", i + r)))
      i <- i + reps
    }
    av_encode_video(sort(list.files(tmp, full.names = TRUE)), output = file, framerate = fps,
                    vfilter = "format=yuv420p", codec = "libx264", verbose = FALSE)
    # Normalizar a H.264 Main@L4.0, 12 fps y moov al inicio (+faststart) < 1 MB para compatibilidad web/móvil y repo-governance
    if (nzchar(Sys.which("ffmpeg"))) {
      web_tmp <- paste0(file, ".web.mp4")
      crf_val <- if (grepl("surrogate", basename(file))) "27" else "25"
      rc <- system2("ffmpeg", c(
        "-y", "-v", "error", "-i", file,
        "-c:v", "libx264", "-profile:v", "main", "-level:v", "4.0",
        "-pix_fmt", "yuv420p", "-r", "12", "-g", "120", "-crf", crf_val,
        "-preset", "slow", "-movflags", "+faststart", "-an", web_tmp
      ))
      if (rc == 0L && file.exists(web_tmp)) file.rename(web_tmp, file)
    }
    file.copy(poster_src, sub("\\.mp4$", "-poster.png", file), overwrite = TRUE)
    unlink(tmp, recursive = TRUE)
    cat("encoded", file, "\n")
  }

  only_race <- identical(Sys.getenv("ONLY_RACE", "FALSE"), "TRUE")
  for (lang in c("en", "es")) for (mode in c("light", "dark")) {
    # Video 1: The race — direct to trial 1 (zero intro/outro text cards; 2.5 s hold on final chart)
    race_slides <- lapply(seq_len(50L), function(j) {
      r <- if (j <= 20L) 2L else if (j < 50L) 1L else 15L
      force(j)
      list(reps = r, plot = function() race_plot(lang, mode, upto = j, live = TRUE))
    })
    render_sequence(race_slides, file.path(OUT, sprintf("anim-race-%s-%s.mp4", lang, mode)),
                    fps = 6, poster_idx = 50L, mode = mode)
    if (only_race) next

    # Video 2: Surrogate dashboard — direct to k = 5 (zero intro/outro text cards; 2.5 s hold on k = 30)
    ks <- 5:max(path$eval_id)
    key_ks <- c(5L, 6L, 7L, 8L, 10L, 15L, 20L)
    surr_slides <- lapply(seq_along(ks), function(j) {
      kk <- ks[j]
      r <- if (kk == 30L) 5L else if (kk %in% key_ks) 3L else 2L
      force(kk)
      list(reps = r, plot = function() surface_dashboard(lang, mode, kk, mobile = FALSE, live_sub = TRUE))
    })
    render_sequence(surr_slides, file.path(OUT, sprintf("anim-surrogate-%s-%s.mp4", lang, mode)),
                    fps = 2, poster_idx = length(ks), mode = mode)
  }
}
cat("figures written to", OUT, "\n")
