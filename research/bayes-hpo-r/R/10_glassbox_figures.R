# 10_glassbox_figures.R — Glassbox closing figures:
#   fig6-shap-global: Global TreeSHAP importance (top 12 RSH attributes + 4 conceptual policy blocks)
#   fig7-glassbox-cases: Titanic-style local contributions (exact TreeSHAP bars vs tabular LIME diamonds)
#                        for two rule-selected holdout households (Case A vs Case C)
# Run: /opt/entornos/bayes-hpo-r/bin/Rscript --vanilla R/10_glassbox_figures.R
suppressPackageStartupMessages({
  library(dplyr); library(tidyr); library(ggplot2); library(scales); library(ragg); library(patchwork)
})
source("R/theme_3c.R")

OUT <- Sys.getenv("FIG_OUT", "output/figures")
dir.create(OUT, recursive = TRUE, showWarnings = FALSE)
gb <- readRDS("output/glassbox.rds")

num_fmt <- function(x, lang, acc = 0.01, plus = FALSE) {
  fmt <- sprintf(paste0("%", if (plus) "+" else "", ".", -log10(acc), "f"), x)
  if (lang == "es") gsub("\\.", ",", fmt) else fmt
}

attr_labels <- list(
  es = c(
    school_mean_adults = "Escolaridad promedio adultos",
    n_working = "Personas ocupadas",
    n_adults_not_working = "Adultos no ocupados",
    head_female = "Jefatura femenina",
    n_pers = "Tamaño del hogar",
    head_working = "Jefatura ocupada",
    school_head = "Escolaridad de la jefatura",
    n_disab = "Discapacidad o dependencia",
    region = "Región",
    school_max = "Escolaridad máxima",
    crowding = "Hacinamiento (pers./dorm.)",
    any_higher_ed = "Educación superior",
    site_tenure = "Tenencia del sitio",
    any_foreign = "Integrante extranjero",
    n_women = "Mujeres en el hogar",
    dwelling_type = "Tipo de vivienda",
    dwelling_tenure = "Tenencia de la vivienda",
    head_age = "Edad de la jefatura",
    sanitation = "Sistema de baño",
    bedrooms = "Dormitorios ocupados"
  ),
  en = c(
    school_mean_adults = "Mean adult schooling (yrs)",
    n_working = "Employed household members",
    n_adults_not_working = "Non-working adults",
    head_female = "Female household head",
    n_pers = "Household size",
    head_working = "Employed household head",
    school_head = "Head schooling (yrs)",
    n_disab = "Disability or dependency",
    region = "Region",
    school_max = "Max household schooling",
    crowding = "Crowding (persons/bedroom)",
    any_higher_ed = "Any higher education",
    site_tenure = "Land/site tenure",
    any_foreign = "Foreign national in household",
    n_women = "Women in household",
    dwelling_type = "Dwelling type",
    dwelling_tenure = "Dwelling tenure",
    head_age = "Head age bracket",
    sanitation = "Sanitation system",
    bedrooms = "Occupied bedrooms"
  )
)

block_labels <- list(
  es = c(E = "Trabajo y capital humano", D = "Demografía y cuidados",
         V = "Vivienda y servicios", T = "Territorio"),
  en = c(E = "Labour & human capital", D = "Demographics & care",
         V = "Housing & services", T = "Territory")
)

# Value formatter for Titanic-style case labels
val_label <- function(attr, raw_val, lang) {
  if (attr == "dwelling_type") {
    m <- if (lang == "es") c(`1` = "casa", `2` = "depto.", `3` = "pieza en vivienda", `4` = "otra")
         else c(`1` = "house", `2` = "flat", `3` = "room in dwelling", `4` = "other")
    return(unname(m[raw_val]))
  }
  if (attr == "site_tenure") {
    m <- if (lang == "es") c(`1` = "propio", `2` = "arrendado", `3` = "cedido", `4` = "otro")
         else c(`1` = "owned", `2` = "rented", `3` = "lent", `4` = "other")
    return(unname(m[raw_val]))
  }
  if (attr %in% c("head_female", "head_working", "any_higher_ed", "any_foreign", "rural")) {
    if (lang == "es") return(ifelse(raw_val == "1", "sí", "no"))
    return(ifelse(raw_val == "1", "yes", "no"))
  }
  if (attr == "crowding") {
    x <- as.numeric(raw_val)
    return(if (lang == "es") gsub("\\.", ",", sprintf("%.2f", x)) else sprintf("%.2f", x))
  }
  if (attr %in% c("school_mean_adults", "school_head", "school_max")) {
    return(paste0(raw_val, if (lang == "es") " años" else " yrs"))
  }
  raw_val
}

save_variants <- function(plot_fun, id, w = 12.5, h = 6.8, wm = 7, hm = 10.5) {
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

# ---- Figure 6: Global TreeSHAP + Policy Block Decomposition ------------------------------------
fig6_plot <- function(lang, mode, mobile = FALSE) {
  tk <- tokens[[mode]]
  bl <- block_labels[[lang]]
  b_cols <- setNames(c(tk$accent, tk$series[2], tk$series[4], tk$series[3]), unname(bl[c("E", "D", "V", "T")]))
  b_shps <- setNames(c(16, 17, 15, 18), unname(bl[c("E", "D", "V", "T")]))

  top12 <- gb$shap_global |>
    slice_head(n = 12) |>
    mutate(
      lbl = coalesce(unname(attr_labels[[lang]][attr]), attr),
      blk = factor(unname(bl[block]), levels = unname(bl[c("E", "D", "V", "T")])),
      dir_sym = case_when(is.na(dir_cor) ~ "", dir_cor > 0.2 ~ "  ↑", dir_cor < -0.2 ~ "  ↓", TRUE ~ ""),
      val_txt = paste0(num_fmt(mean_abs_shap, lang, 0.01), if (lang == "es") " pts" else " pts", dir_sym)
    ) |>
    arrange(mean_abs_shap) |>
    mutate(lbl = factor(lbl, levels = lbl))

  blk_df <- gb$block_summary |>
    mutate(
      blk = factor(unname(bl[block]), levels = rev(unname(bl[c("E", "D", "V", "T")]))),
      pct_txt = paste0(num_fmt(share * 100, lang, 0.1), if (lang == "es") " %" else "%")
    )

  p_left <- ggplot(top12, aes(mean_abs_shap, lbl, colour = blk, shape = blk)) +
    geom_segment(aes(x = 0, xend = mean_abs_shap, yend = lbl), linewidth = 1.05, alpha = 0.55) +
    geom_point(size = 3.8) +
    geom_text(aes(label = val_txt), hjust = 0, nudge_x = 0.14, size = if (mobile) 3.1 else 3.6,
              family = font_family, colour = tk$ink, show.legend = FALSE) +
    scale_colour_manual(values = b_cols, name = NULL) +
    scale_shape_manual(values = b_shps, name = NULL) +
    scale_x_continuous(limits = c(0, max(top12$mean_abs_shap) * 1.32),
                       labels = function(x) if (lang == "es") gsub("\\.", ",", as.character(x)) else as.character(x)) +
    labs(
      title = if (lang == "es") "12 atributos con mayor peso en el modelo" else "Top 12 attributes driving predictions",
      x = if (lang == "es") "Impacto medio absoluto |SHAP| (puntos de percentil)" else "Mean absolute |SHAP| (percentile points)",
      y = NULL
    ) +
    theme_3c(mode, base_size = if (mobile) 11 else 13.5) +
    theme(legend.position = "bottom",
          plot.title = element_text(size = rel(0.95), face = "bold", margin = margin(b = 6))) +
    guides(colour = guide_legend(nrow = 2), shape = guide_legend(nrow = 2))

  p_right <- ggplot(blk_df, aes(share, blk, fill = blk)) +
    geom_col(width = 0.56, alpha = 0.88, show.legend = FALSE) +
    geom_text(aes(label = pct_txt), hjust = 0, nudge_x = 0.02, size = if (mobile) 3.2 else 3.7,
              family = font_family, fontface = "bold", colour = tk$ink) +
    scale_fill_manual(values = b_cols) +
    scale_x_continuous(limits = c(0, 0.68), labels = percent_format(accuracy = 1)) +
    labs(
      title = if (lang == "es") "Peso por bloque de la ecuación" else "Share by equation block",
      x = if (lang == "es") "Proporción de |SHAP| total" else "Share of total |SHAP|",
      y = NULL
    ) +
    theme_3c(mode, base_size = if (mobile) 11 else 13.5) +
    theme(plot.title = element_text(size = rel(0.95), face = "bold", margin = margin(b = 6)))

  t_txt <- if (lang == "es") "Qué mueve las predicciones en la muestra del RSH (TreeSHAP exacto)"
           else "What drives predictions in Chile's RSH sample (exact TreeSHAP)"
  s_txt <- if (lang == "es") "Descomposición exacta del mejor LightGBM en los 18.319 hogares del holdout de dic. 2025 (error de aditividad < 10⁻¹²).\n↑ = valores mayores suben el puntaje predicho (menor vulnerabilidad); ↓ = lo empujan hacia tramos más bajos."
           else "Exact TreeSHAP decomposition of the winning LightGBM across 18,319 Dec 2025 holdout households (efficiency error < 10⁻¹²).\n↑ = higher values push predictions upward (less vulnerable); ↓ = push predictions toward lower tiers."
  cap_txt <- if (lang == "es") "Fuente: MDSF, muestra pública RSH en BIDAT (dic. 2025). TreeSHAP agrupado por atributo real del hogar; asociaciones predictivas, no efectos causales."
             else "Source: MDSF, BIDAT public RSH sample (Dec 2025). TreeSHAP grouped by household attribute; predictive attributions, not causal effects."

  comb <- if (mobile) (p_left / p_right + plot_layout(heights = c(2.2, 1)))
          else (p_left + p_right + plot_layout(widths = c(1.65, 1)))
  comb + plot_annotation(
    title = t_txt,
    subtitle = if (mobile) NULL else s_txt,
    caption = cap_txt,
    theme = theme_3c(mode, base_size = if (mobile) 11 else 14.5) +
      theme(plot.margin = margin(14, 16, 12, 16))
  )
}
save_variants(fig6_plot, "fig6-shap-global", w = 13, h = 6.8, wm = 7, hm = 10.5)

# ---- Figure 7: Titanic-style Local Contributions (Case A vs Case C, TreeSHAP vs LIME) ----------
fig7_plot <- function(lang, mode, mobile = FALSE) {
  tk <- tokens[[mode]]
  col_down <- tk$accent      # pushes toward lower bracket (vulnerability)
  col_up   <- tk$series[3]   # pushes toward higher bracket (less vulnerability)
  lime_col <- tk$ink

  prep_case <- function(case_key, n_top = 8L) {
    cc <- gb$cases[[case_key]]
    t <- cc$table
    top <- slice_head(t, n = n_top)
    rest_shap <- sum(t$shap[-seq_len(n_top)])
    rest_lime <- sum(t$lime[-seq_len(n_top)])
    other_lbl <- if (lang == "es") sprintf("Otros %d atributos", nrow(t) - n_top)
                 else sprintf("Other %d attributes", nrow(t) - n_top)
    top_df <- top |>
      mutate(
        item = paste0(
          coalesce(unname(attr_labels[[lang]][attr]), attr),
          " = ",
          mapply(val_label, attr, raw_value, MoreArgs = list(lang = lang))
        )
      ) |>
      select(item, shap, lime)
    bind_rows(top_df, tibble(item = other_lbl, shap = rest_shap, lime = NA_real_)) |>
      mutate(
        dir = ifelse(shap < 0, "down", "up"),
        item = factor(item, levels = rev(item)),
        shap_lbl = num_fmt(shap, lang, 0.01, plus = TRUE)
      )
  }

  dA <- prep_case("A_tramo40_ok", 8L)
  dC <- prep_case("C_tramo40_excluido", 8L)
  cA <- gb$cases[["A_tramo40_ok"]]
  cC <- gb$cases[["C_tramo40_excluido"]]
  xlim_all <- c(-12.2, 11.4)

  mk_case_panel <- function(df, title_txt, sub_txt) {
    ggplot(df, aes(shap, item)) +
      geom_vline(xintercept = 0, colour = tk$muted, linewidth = 0.55) +
      geom_vline(xintercept = 7.6, colour = tk$grid, linewidth = 0.45, linetype = "dotted") +
      geom_col(aes(fill = dir), width = 0.56, alpha = 0.86, show.legend = FALSE) +
      geom_point(data = filter(df, !is.na(lime)), aes(x = lime, shape = "LIME"),
                 size = 3.1, stroke = 1.15, fill = tk$canvas, colour = lime_col) +
      geom_text(aes(x = 11.2, label = shap_lbl), hjust = 1,
                size = if (mobile) 2.9 else 3.3, family = font_family, fontface = "bold", colour = tk$ink) +
      annotate("text", x = 11.2, y = 9.48, label = "SHAP", hjust = 1, vjust = 0,
               size = if (mobile) 2.6 else 2.9, family = font_family, fontface = "bold", colour = tk$muted) +
      scale_fill_manual(values = c(down = col_down, up = col_up)) +
      scale_shape_manual(
        values = c(LIME = 23),
        labels = if (lang == "es") "Diamante = peso local LIME (ver nota sobre personas ocupadas)"
                 else "Diamond = local LIME weight (see note on employed members)",
        name = NULL
      ) +
      scale_x_continuous(limits = xlim_all, breaks = c(-10, -5, 0, 5),
                         labels = function(x) ifelse(x == 0, "0", num_fmt(x, lang, 1, plus = TRUE))) +
      coord_cartesian(ylim = c(0.5, 9.75), clip = "off") +
      labs(
        title = title_txt,
        subtitle = sub_txt,
        x = if (lang == "es") "Contribución (puntos de percentil desde la base 44,62)"
            else "Contribution (percentile points from base 44.62)",
        y = NULL
      ) +
      theme_3c(mode, base_size = if (mobile) 10.5 else 12.8) +
      theme(
        legend.position = "bottom",
        plot.title = element_text(size = rel(0.95), face = "bold", margin = margin(b = 3)),
        plot.subtitle = element_text(size = rel(0.80), colour = tk$muted, margin = margin(b = 8))
      )
  }

  pA <- mk_case_panel(
    dA,
    if (lang == "es") sprintf("Caso A · Tramo 40 bien ubicado (predicho %s)", num_fmt(cA$y_hat, lang, 0.01))
    else sprintf("Case A · Bracket 40 correctly placed (pred. %s)", num_fmt(cA$y_hat, lang, 0.01)),
    if (lang == "es") sprintf("Adulto 65+ solo en la RM, sin empleo, 6 años de escolaridad (corte tramo 40 = %s · R² LIME = %s)",
                              num_fmt(cA$cutoff_40, lang, 0.1), num_fmt(cA$lime_r2, lang, 0.01))
    else sprintf("Single adult 65+ in RM, not working, 6 yrs schooling (bracket-40 cut = %s · LIME R² = %s)",
                 num_fmt(cA$cutoff_40, lang, 0.1), num_fmt(cA$lime_r2, lang, 0.01))
  )
  pC <- mk_case_panel(
    dC,
    if (lang == "es") sprintf("Caso C · Tramo 40 excluido por el modelo (predicho %s)", num_fmt(cC$y_hat, lang, 0.01))
    else sprintf("Case C · Bracket 40 missed by model (pred. %s)", num_fmt(cC$y_hat, lang, 0.01)),
    if (lang == "es") sprintf("Hombre extranjero 25–44 solo en la RM, ocupado, pieza arrendada (corte = %s · R² LIME = %s)",
                              num_fmt(cC$cutoff_40, lang, 0.1), num_fmt(cC$lime_r2, lang, 0.01))
    else sprintf("Single foreign man 25–44 in RM, working, rented room (cut = %s · LIME R² = %s)",
                 num_fmt(cC$cutoff_40, lang, 0.1), num_fmt(cC$lime_r2, lang, 0.01))
  )

  t_txt <- if (lang == "es") "Dos hogares reales del holdout por dentro: TreeSHAP exacto frente a LIME"
           else "Inside two real holdout households: exact TreeSHAP versus local LIME"
  s_txt <- if (lang == "es") "Barras = contribución exacta TreeSHAP desde la media base (44,62 puntos); diamantes = peso local LIME.\nVerde/azul empuja hacia mayor vulnerabilidad (tramo 40); rojo/ocre empuja hacia tramos superiores."
           else "Bars = exact TreeSHAP contribution from baseline mean (44.62 points); diamonds = local LIME weight.\nTeal pushes toward lower brackets (bracket 40); warm tone pushes toward upper brackets."
  cap_txt <- if (lang == "es") "Fuente: MDSF, muestra pública RSH en BIDAT (dic. 2025). Casos elegidos por mediana predicha en su grupo (cero selección manual)."
             else "Source: MDSF, BIDAT public RSH sample (Dec 2025). Households selected by group median prediction (zero cherry-picking)."

  comb <- if (mobile) (pA / pC + plot_layout(guides = "collect"))
          else (pA + pC + plot_layout(guides = "collect"))
  comb + plot_annotation(
    title = t_txt,
    subtitle = if (mobile) NULL else s_txt,
    caption = cap_txt,
    theme = theme_3c(mode, base_size = if (mobile) 10.5 else 14) +
      theme(legend.position = "bottom", plot.margin = margin(14, 16, 12, 16))
  )
}
save_variants(fig7_plot, "fig7-glassbox-cases", w = 13.8, h = 6.9, wm = 7.2, hm = 11.5)
cat("Glassbox figures written to", OUT, "\n")
