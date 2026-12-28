# 01_data.R — Download the public RSH samples (BIDAT/CKAN, CC BY) and build a household table.
# Run: /opt/entornos/bayes-hpo-r/bin/Rscript --vanilla R/01_data.R
suppressPackageStartupMessages({library(data.table); library(digest)})

dir.create("data/raw", recursive = TRUE, showWarnings = FALSE)
dir.create("data/derived", recursive = TRUE, showWarnings = FALSE)

ckan <- "https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset"
sources <- list(
  dec2025 = list(
    url = paste0(ckan, "/df71a718-d849-4c2b-8cb5-c69585b44a58/resource/",
                 "15ba35ba-356c-4089-aac1-cf936bd3632e/download/rsh_bidat_20251201_cor_reg171032.csv"),
    file = "data/raw/rsh_bidat_20251201_cor_reg171032.csv"),
  jun2026 = list(
    url = paste0(ckan, "/f78246ba-c9ae-42a7-b4c0-94c36b41738e/resource/",
                 "adef244d-efcd-48fc-859e-6167e3571f9b/download/rsh_muestra_junio2026_reg170842.csv"),
    file = "data/raw/rsh_muestra_junio2026_reg170842.csv")
)
sums_file <- "data/SHA256SUMS"
known <- if (file.exists(sums_file)) fread(sums_file, header = FALSE, col.names = c("sha", "file")) else
  data.table(sha = character(), file = character())

for (s in sources) {
  if (!file.exists(s$file)) download.file(s$url, s$file, mode = "wb", quiet = TRUE)
  sha <- digest(file = s$file, algo = "sha256")
  if (s$file %in% known$file) {
    stopifnot("checksum mismatch: the published file changed" = known[file == s$file, sha] == sha)
  } else known <- rbind(known, data.table(sha = sha, file = s$file))
}
fwrite(known, sums_file, col.names = FALSE, sep = " ")

age_levels <- c("0-3", "4-5", "6-13", "14-17", "18-24", "25-44", "45-64", "65+")
# CSE bracket -> midpoint of its national percentile band (used as an ordinal-cardinal target)
tramo_mid <- c(`40` = 20, `50` = 45, `60` = 55, `70` = 65, `80` = 75, `90` = 85, `100` = 95)

to_households <- function(path) {
  p <- fread(path, sep = ";", encoding = "UTF-8")
  setnames(p, toupper(names(p)))
  stopifnot(all(p[, uniqueN(TRAMO_CSE), FOLIOF]$V1 == 1))  # target is a household attribute
  p[, adult := RANGO_ETARIO %in% age_levels[5:8]]
  p[, school_age := RANGO_ETARIO %in% c("6-13", "14-17")]
  h <- p[, c(
    list(periodo = first(PERIODO_RSH), tramo = first(TRAMO_CSE), n_pers = .N),
    setNames(lapply(age_levels, function(a) sum(RANGO_ETARIO == a)),
             paste0("n_age_", gsub("[-+]", "_", age_levels))),
    list(
      n_women = sum(PER_SEXO_ID == 2),
      n_working = sum(TRABAJO == 1),
      n_adults_not_working = sum(adult & TRABAJO == 0),
      n_disab = sum(DISC_DEP_NEE == 1),
      any_foreign = as.integer(any(NACIONALIDAD_ID == 2)),
      any_indigenous = as.integer(any(FL_PPO == 1)),
      school_max = max(ESCOLARIDAD, na.rm = TRUE),
      school_mean_adults = if (any(adult)) mean(ESCOLARIDAD[adult], na.rm = TRUE) else NA_real_,
      school_head = ESCOLARIDAD[PARENTESCOID == 1][1],
      any_higher_ed = as.integer(any(TIPO_EDUC_CURSO %in% c(5, 6))),
      n_school_age_not_attending = sum(school_age & ASISTENCIA == 0),
      head_female = as.integer(PER_SEXO_ID[PARENTESCOID == 1][1] == 2),
      head_age = RANGO_ETARIO[PARENTESCOID == 1][1],
      head_working = as.integer(TRABAJO[PARENTESCOID == 1][1] == 1),
      assets_high_value = max(MEDIOS_ACTIVOS),          # mechanical CSE rule: leakage diagnostic only
      dwelling_type = first(TIPOVIVIENDA), site_tenure = first(SITUACIONSITIO),
      dwelling_tenure = first(SITUACIONVIVIENDA), water_source = first(FUENTEAGUA),
      water_distribution = first(DISTRIBUCIONAGUA), sanitation = first(SISTEMABANO),
      bedrooms = first(DORMITORIOSOCUPADOS), main_occupant = first(PRINCIPALOCUPANTE),
      region = first(C_REGION), rural = as.integer(first(GRUPFAMI_C_ZONA) == 2)
    )), by = FOLIOF]
  h[is.na(school_head), school_head := school_max]
  h[is.na(school_mean_adults), school_mean_adults := school_max]
  h[is.na(head_age), head_age := "unknown"]
  h[, crowding := n_pers / pmax(bedrooms, 1)]
  h[, percentile_mid := unname(tramo_mid[as.character(tramo)])]
  h[, bracket := as.integer(factor(tramo, levels = names(tramo_mid)))]  # 1 = most vulnerable
  h[, FOLIOF := NULL]
  h[]
}

for (nm in names(sources)) {
  h <- to_households(sources[[nm]]$file)
  cat(nm, ": households =", nrow(h), "| periodo =", unique(h$periodo), "\n")
  print(h[, .N, keyby = tramo][, share := round(N / sum(N), 3)][])
  arrow::write_parquet(h, sprintf("data/derived/households_%s.parquet", nm))
}
