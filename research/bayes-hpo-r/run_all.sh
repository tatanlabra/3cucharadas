#!/usr/bin/env bash
# run_all.sh — reproducible end-to-end pipeline (resumable, thread-safe).
# Usage:
#   ./run_all.sh                  # full pipeline: data -> baselines -> 2-D -> 6-D race -> analysis -> glassbox -> figures
#   PAR=4 ./run_all.sh            # override parallel workers for the 6-D race (default: 5)
#   RBIN=/path/to/Rscript ./run_all.sh
set -euo pipefail
cd "$(dirname "$0")"

export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 R_LIBS_USER=" "

if [[ -n "${RBIN:-}" ]]; then
  RSCRIPT="$RBIN"
elif [[ -x "/opt/entornos/bayes-hpo-r/bin/Rscript" ]]; then
  RSCRIPT="/opt/entornos/bayes-hpo-r/bin/Rscript"
else
  RSCRIPT="$(command -v Rscript)"
fi

PAR="${PAR:-5}"
SEEDS="${SEEDS:-$(seq 1 10)}"
mkdir -p output/cache output/logs output/csv output/figures output/hero

echo "[1/8] $(date -Iseconds) download & aggregate BIDAT RSH samples (Dec 2025 + Jun 2026)"
"$RSCRIPT" --vanilla R/01_data.R > output/logs/data.log 2>&1

echo "[2/8] $(date -Iseconds) econometric & untuned LightGBM baselines"
"$RSCRIPT" --vanilla R/04_baselines.R > output/logs/baselines.log 2>&1

echo "[3/8] $(date -Iseconds) 2-D surface (156 brute-force configs + 5-seed comparators)"
WORKERS="$PAR" "$RSCRIPT" --vanilla R/03_surface2d.R > output/logs/surface2d.log 2>&1

echo "[4/8] $(date -Iseconds) GauPro surrogate reconstruction frames"
"$RSCRIPT" --vanilla R/03b_surrogate_frames.R > output/logs/frames.log 2>&1

echo "[5/8] $(date -Iseconds) 6-D replicated race (5 strategies x 10 seeds x 50 evals x 5 folds)"
for st in random lhs bayes anneal; do
  for s in $SEEDS; do echo "$st $s"; done
done | RSCRIPT="$RSCRIPT" xargs -P "$PAR" -L 1 bash -c '"$RSCRIPT" --vanilla R/02_race.R "$0" "$1" > "output/logs/race_$0_$1.log" 2>&1'

for s in $SEEDS; do echo "$s"; done |
  RSCRIPT="$RSCRIPT" xargs -P "$PAR" -L 1 bash -c '"$RSCRIPT" --vanilla R/07_mlr3mbo.R "$0" > "output/logs/mbo_rf_$0.log" 2>&1'

echo "[6/8] $(date -Iseconds) statistical analysis, bootstraps & CSV/JSON exports"
"$RSCRIPT" --vanilla R/05_analysis.R > output/logs/analysis.log 2>&1

echo "[7/8] $(date -Iseconds) glassbox explainability (exact TreeSHAP + tabular LIME)"
"$RSCRIPT" --vanilla R/09_glassbox.R > output/logs/glassbox.log 2>&1

echo "[8/8] $(date -Iseconds) figures (Figs 1-7), 1080p HD MP4 videos & deterministic hero"
"$RSCRIPT" --vanilla R/06_figures.R > output/logs/figures.log 2>&1
"$RSCRIPT" --vanilla R/10_glassbox_figures.R > output/logs/glassbox_figures.log 2>&1
"$RSCRIPT" --vanilla R/08_hero.R > output/logs/hero.log 2>&1

echo "[DONE] $(date -Iseconds) outputs written under output/"
