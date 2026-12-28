# theme_3c.R — ggplot2 theme from the 3cucharadas data-viz tokens (DTCG 2025.10), light and dark.
# Colors copied from 3cucharadas-data.tokens.json; Fira Sans with system fallbacks.
library(ggplot2)
tokens <- list(
  light = list(canvas = "#faf7f0", surface = "#fffaf0", ink = "#26354c", muted = "#526176",
               grid = "#cbd3d9", accent = "#176b7b",
               series = c("#176b7b", "#6755c4", "#a83b55", "#9a5e00", "#3f7d3a", "#7b4f9d")),
  dark = list(canvas = "#161616", surface = "#262626", ink = "#f2f5f8", muted = "#b5beca",
              grid = "#586174", accent = "#64d8e9",
              series = c("#64d8e9", "#a79cff", "#f08ca3", "#f1c75b", "#72d6a4", "#d5a1ec"))
)
font_family <- local({
  fams <- tryCatch(unique(systemfonts::system_fonts()$family), error = function(e) character())
  if ("Fira Sans" %in% fams) "Fira Sans" else "sans"
})

theme_3c <- function(mode = c("light", "dark"), base_size = 16) {
  mode <- match.arg(mode); tk <- tokens[[mode]]
  theme_minimal(base_size = base_size, base_family = font_family) +
    theme(
      plot.background = element_rect(fill = tk$canvas, colour = NA),
      panel.background = element_rect(fill = tk$canvas, colour = NA),
      panel.grid.major = element_line(colour = tk$grid, linewidth = 0.35),
      panel.grid.minor = element_blank(),
      text = element_text(colour = tk$ink),
      axis.text = element_text(colour = tk$muted),
      axis.title = element_text(colour = tk$muted, size = rel(0.9)),
      plot.title = element_text(face = "bold", size = rel(1.35), colour = tk$ink, margin = margin(b = 6)),
      plot.subtitle = element_text(colour = tk$muted, size = rel(1.0), margin = margin(b = 12),
                                   lineheight = 1.15),
      plot.caption = element_text(colour = tk$muted, size = rel(0.72), hjust = 0, margin = margin(t = 12)),
      plot.title.position = "plot", plot.caption.position = "plot",
      strip.text = element_text(colour = tk$ink, face = "bold", hjust = 0),
      legend.position = "top", legend.justification = "left",
      legend.text = element_text(colour = tk$ink), legend.title = element_text(colour = tk$muted),
      plot.margin = margin(22, 28, 16, 22)
    )
}

# Strategy palette + shape + linetype: color is never the only channel.
strategy_style <- function(mode) {
  s <- tokens[[mode]]$series
  list(labels = c(random = "Random search", lhs = "Latin hypercube", bayes = "Bayesian optimisation (GP + EI)",
                  anneal = "Simulated annealing", mbo_rf = "mlr3mbo (random-forest surrogate)"),
       colour = c(random = s[4], lhs = s[2], bayes = s[1], anneal = s[3], mbo_rf = s[5]),
       linetype = c(random = "dotted", lhs = "dashed", bayes = "solid", anneal = "dotdash", mbo_rf = "longdash"),
       shape = c(random = 4, lhs = 15, bayes = 16, anneal = 17, mbo_rf = 18))
}
