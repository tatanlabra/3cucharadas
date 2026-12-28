# 08_hero.R — deterministic data-art hero (no AI pixels): the Gaussian-process surface that
# tune_bayes() believed after 30 evaluations on the 2-D slice, drawn as a glowing topographic
# map, plus the path of the 30 configurations it evaluated. Left 45% kept calm for the HTML title.
suppressPackageStartupMessages({library(dplyr); library(ggplot2); library(ragg)})
dir.create("output/hero", recursive = TRUE, showWarnings = FALSE)
fr_obj <- readRDS("output/cache/surface_frames_gaupro_01.rds")
bo_obj <- readRDS("output/cache/surface_bo_01.rds")
stopifnot(identical(fr_obj$design_hash, bo_obj$design_hash))
fr <- fr_obj$frames |> filter(k == max(k))
path <- bo_obj$evals |> arrange(eval_id) |>
  mutate(u1 = (log10(learn_rate) + 3) / 2.5, u2 = (tree_depth - 1) / 11)
X <- function(u) 0.50 + u * 0.46; Y <- function(u) 0.06 + u * 0.88
smooth <- function(d, w) { t <- pmin(1, pmax(0, d / w)); t^2 * (3 - 2 * t) }
fr <- fr |> mutate(x = X(u1), y = Y(u2),
                   z = -pmin(gp_mean, quantile(gp_mean, 0.85)),
                   edge = pmin(u1, 1 - u1, u2, 1 - u2),
                   a = smooth(edge, 0.22) * smooth(u1, 0.45))
navy <- "#0b1026"
pal <- c("#0b1026", "#1d2257", "#3b2f7a", "#6755c4", "#8f7fff", "#4fc3dc", "#7fe3f0")
p <- ggplot() +
  geom_raster(data = fr, aes(x, y, fill = z, alpha = a), interpolate = TRUE) +
  geom_contour(data = fr, aes(x, y, z = z, colour = after_stat(level)), bins = 34, linewidth = 1.6, alpha = 0.10) +
  geom_contour(data = fr, aes(x, y, z = z, colour = after_stat(level)), bins = 34, linewidth = 0.45, alpha = 0.55) +
  geom_path(data = path, aes(X(u1), Y(u2)), colour = "#f08ca3", alpha = 0.35, linewidth = 0.45) +
  geom_point(data = path, aes(X(u1), Y(u2)), colour = "#f08ca3", alpha = 0.10, size = 14) +
  geom_point(data = path, aes(X(u1), Y(u2)), colour = "#f08ca3", alpha = 0.25, size = 6) +
  geom_point(data = path, aes(X(u1), Y(u2)), colour = "#fff1f5", size = 2.2) +
  lapply(seq(0, 1, length.out = 140), function(t) list(
    annotate("rect", xmin = -Inf, xmax = Inf, ymin = 0.94 - t * 0.22, ymax = 0.94 - (t - 1 / 140) * 0.22,
             fill = navy, alpha = (1 - t)^2 * 0.9),
    annotate("rect", xmin = -Inf, xmax = Inf, ymin = 0.06 + (t - 1 / 140) * 0.22, ymax = 0.06 + t * 0.22,
             fill = navy, alpha = (1 - t)^2 * 0.9),
    annotate("rect", xmin = 0.96 - t * 0.12, xmax = 0.96 - (t - 1 / 140) * 0.12, ymin = -Inf, ymax = Inf,
             fill = navy, alpha = (1 - t)^2 * 0.9),
    annotate("rect", xmin = 0.50 + (t - 1 / 140) * 0.16, xmax = 0.50 + t * 0.16, ymin = -Inf, ymax = Inf,
             fill = navy, alpha = (1 - t)^2 * 0.9))) +
  annotate("rect", xmin = -Inf, xmax = 0.50, ymin = -Inf, ymax = Inf, fill = navy) +
  annotate("rect", xmin = -Inf, xmax = Inf, ymin = 0.94, ymax = Inf, fill = navy) +
  annotate("rect", xmin = -Inf, xmax = Inf, ymin = -Inf, ymax = 0.06, fill = navy) +
  annotate("rect", xmin = 0.96, xmax = Inf, ymin = -Inf, ymax = Inf, fill = navy) +
  geom_point(data = path, aes(X(u1), Y(u2)), colour = "#f08ca3", alpha = 0.18, size = 6) +
  geom_point(data = path, aes(X(u1), Y(u2)), colour = "#fff1f5", size = 1.8) +
  scale_fill_gradientn(colours = pal, guide = "none") +
  scale_colour_gradientn(colours = c("#3b2f7a", "#6755c4", "#a79cff", "#64d8e9"), guide = "none") +
  scale_alpha_identity() +
  coord_cartesian(xlim = c(0, 1), ylim = c(0, 1), expand = FALSE) +
  theme_void() + theme(plot.background = element_rect(fill = navy, colour = NA),
                       panel.background = element_rect(fill = navy, colour = NA))
agg_png("output/hero/hero-master-3200x1800.png", width = 3200, height = 1800, background = navy, res = 200)
print(p); invisible(dev.off())
cat("hero master v2 written\n")
