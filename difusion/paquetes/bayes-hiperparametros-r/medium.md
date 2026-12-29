<!--
MEDIUM PUBLICATION NOTES (DO NOT PUBLISH THIS COMMENT BLOCK)
- Language: English only (required for General Distribution / Boost eligibility).
- Canonical URL: Set to https://3cucharadas.cl/en/mlops/bayes-hiperparametros-r/ via Medium's Import Story tool or Story Settings -> Advanced Settings -> Customize Canonical Link.
- Suggested timing: 10 days after canonical post is live and indexed on 3cucharadas.cl.
- Images: Upload PNG versions (fig1, fig2, fig5, fig6, fig7) directly in Medium editor with alt text and source captions; never link SVG.
- Do NOT add "read the full version on my blog" CTAs (disqualifies General Distribution).
-->

# I Raced Bayesian Optimisation Against Random Search Across 12,500 Tree Models—and My Premise Lost

*Testing a widely held ML belief in R on 91,578 real households from Chile's public Social Registry—and opening the winning model to see what it actually learned.*

For years, I treated Bayesian hyperparameter optimisation as the obvious upgrade over random search. Why throw darts blindfolded when a Gaussian process can remember every past run, map where the error looks lowest, and choose the next setting deliberately?

When I finally ran a clean, replicated experiment in R to verify that intuition on real public-policy data, the data did something better than confirming my bias: it showed me *exactly* why my intuition worked in cross-validation and still failed to produce a consistent winner out of sample.

## Why I Chose a Real Social-Policy Equation Instead of a Toy Benchmark

Hyperparameter benchmarks on tiny synthetic datasets rarely expose the mistakes that break real projects. Instead, I built the experiment around Chile's **Registro Social de Hogares (RSH)**—the administrative registry Chile's state uses to characterise millions of households and target social benefits. Through the Ministry of Social Development and Family's open portal [BIDAT](https://bidat.gob.cl/details/ficha/dataset/registro-social-de-hogares-muestra-diciembre-2025), researchers can download a 1% stratified microdata sample under a CC BY licence: 91,578 households in December 2025 and a second wave of 91,782 households six months later in [June 2026](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/f78246ba-c9ae-42a7-b4c0-94c36b41738e).

For privacy, the public sample strips out income while retaining schooling, employment, disability and care indicators, housing quality, household structure, region, and each household's official **Socioeconomic Classification (CSE)** tier (seven brackets from 40, the most vulnerable national group, up to 100). Estimating that tier from observables alone is a classic **proxy means test (PMT)**—a cornerstone of targeting debates in development economics from [Grosh and Baker (1995)](https://doi.org/10.1596/0-8213-3313-5) to [Brown, Ravallion, and van de Walle (2018)](https://doi.org/10.1016/j.jdeveco.2018.05.004) and [McBride and Nichols (2018)](https://doi.org/10.1093/wber/lhw056).

Before turning a single hyperparameter knob, inspecting the predictors caught a textbook trap. One column (`MEDIOS_ACTIVOS`) flags high-value assets that enter the state's official scoring rule directly, creating an exact 0.000 mean in brackets 40 and 60. Leaving it inside the equation boosted Kendall's tau-b by **+0.041 to +0.043**—four to ten times more than tuning LightGBM ever added. Every optimiser happily exploits a circular feature with the same enthusiasm as a clean one (a real-world echo of [xkcd #1838](https://xkcd.com/1838/)). I pulled that flag out of every main model and kept it strictly as a diagnostic.

## What Happened When Five Tuners Shared One Budget

On an 80/20 stratified split (73,259 training households, 18,319 held out) and one shared 5-fold cross-validation scheme, I fixed LightGBM at 500 trees and opened six hyperparameters: learning rate, tree depth, minimum leaf size, minimum split gain, row subsampling, and features per split.

Five strategies raced under the exact same budget—**50 trials × 5 folds**—repeated across **10 independent seeds** (2,500 valid evaluations, 12,500 full fits, verified with zero dropped folds):

- **Random search** (`tidymodels`)
- **Latin hypercube sampling** (`tidymodels`)
- **Gaussian-process Bayesian optimisation with expected improvement** (`tune::tune_bayes()` on `tune` 2.1.0 + `GauPro`)
- **Simulated annealing** (`finetune::tune_sim_anneal()`, starting from the same 10 initial points as Bayes)
- **Random-forest Bayesian optimisation** (`mlr3mbo`, testing a second surrogate family)

Bayes did exactly what the textbooks promise inside the search log. By trial 50, it concentrated **67.0% of its trials inside the one-standard-error good zone**, compared with **18.3%** for memoryless sampling, and posted a statistically detectable cross-validation edge over random search (0.0068 RMSE, Wilcoxon p = 0.014) and Latin hypercube (0.0051, p = 0.017).

So why did all five strategies land inside the same narrow corridor before trial 15?

To see the hidden terrain, I computed a brute-force 2-D surface of all 156 combinations of learning rate and tree depth. The optimum was not a needle in a haystack: **37 of the 156 grid cells (23.7%) formed a broad yellow plateau** statistically indistinguishable from the best point. Across all 2,500 six-dimensional trials, permutation importance showed **learning rate alone drove 92.5% of the variance**, tree depth accounted for 6.1%, and the remaining four knobs stayed under 0.5% each. Against 100-tree defaults, total tunability was just 0.075 RMSE. When almost one in five blind darts hits the good plateau, even 50 random draws hit it roughly ten times.

## The Out-of-Sample Reality Check

Refitting all 50 run winners on the full training set and scoring them on December 2025 and June 2026 made the hierarchy unmistakable:

1. **Changing the model family did the heavy lifting.** Moving from linear econometrics (OLS, elastic net, ordered logit) to tuned LightGBM lifted Kendall's tau-b by **+0.0306 to +0.0333** in December (95% bootstrap CIs well above zero), reducing fixed-coverage omissions of bracket-40 households from 252–256 down to **238–239 per 1,000** (and cutting 23 to 30 omissions per 1,000 in June).
2. **Tuning prevented overfitting—regardless of which tuner you picked.** Untuned 500-tree LightGBM overfit and fell to 0.4783 tau-b in June 2026; every tuner recovered up to +0.012. Yet across the 10 seeds, **no pairwise contrast involving Bayes reached statistical significance in December (Wilcoxon p ≥ 0.21) or June (all 10 pairs p ≥ 0.10 in both tau-b and RMSE)**. In June, all five strategies omitted virtually the same count: roughly **224 bracket-40 households per 1,000**, less than one household per thousand apart.
3. **Partition noise matched the gap between tuners.** Re-scoring winners on a fresh 5-fold split shifted median RMSE by +0.0027 (LHS) to +0.0084 (Bayes)—the same order of magnitude as shifting untuned OLS (+0.0030) or 100-tree LightGBM (+0.0054) on the exact same split.

## Opening the Winning Model: What the Data Actually Said About Chilean Households

Accuracy tables hide what matters most in a social-policy model: *which signals move a household's score, and who gets missed?*

I opened the global best CV model (`mlr3mbo` seed 4; 0.4923 tau-b on December holdout) using exact native **TreeSHAP** across all 18,319 holdout households (verified additivity error 2.7 × 10⁻¹³) alongside local **tabular LIME**. Neither method estimates causal effects—they expose how the fitted model combines correlated observables:

- **Labour and human capital** accounted for **48.9%** of total mean `|SHAP|` attribution, led by mean adult schooling (4.84 points) and employed household members (2.93).
- **Demographics, gender, and care** accounted for **33.9%**, with **female household headship** ranking 4th overall (2.01 points pulling toward greater vulnerability) and **disability, dependency, or special educational needs** ranking 8th (1.31 points).
- **Housing and basic services** contributed **13.0%** and **territory** **4.3%**.

Pulling two real bracket-40 households by a fixed median rule (no cherry-picking; fixed-coverage cutoff = 43.10) showed both the strength and the blind spot of proxy targeting. A single 65+ adult with 6 years of schooling and no employment was scored at **27.18**—well below the cutoff. By contrast, a foreign man aged 25–44 living alone, employed, with 12 years of schooling, renting a room in a shared dwelling was scored at **53.16** and missed completely: living alone, working, and an apparent low crowding ratio (persons per total bedrooms in the house) outweighed foreign nationality and rented-room status because the model never sees wages or job informality.

Comparing TreeSHAP against LIME on that exact household revealed a bonus lesson: on `employed members = 1`, TreeSHAP gave **+1.06**, while tabular LIME flipped sign to **−6.93**. Sampling features independently from marginal distributions can generate impossible synthetic neighbours (two or three workers inside a one-person household), warning against treating off-the-shelf LIME as an oracle when structural constraints bind features together.

## Where This Leaves Bayesian Optimisation—and What I Didn't Prove

This experiment does not refute large benchmarks where Bayesian optimisation beats random search decisively ([Turner et al. 2021](https://proceedings.mlr.press/v133/turner21a.html)). It marks the boundary conditions:

- **Reach for Bayes** when each fit takes long minutes or hours, the model has high tunability with narrow valleys, and evaluations run sequentially.
- **Reach for a Latin hypercube or random search** when fits take seconds, cores are free to run in parallel, and a few knobs dominate a broad plateau.
- **Always audit the equation first.** A single rule-leaking feature outweighed tuning by 4× to 10×.

Key boundaries remain: this is one 73,259-household training tabular dataset, one gradient-boosted tree family, and a 50-trial budget; both test sets were evaluated once during early pipeline debugging prior to the locked run; June 2026 may partially overlap December 2025; and an observables-only PMT still omits roughly 239 bracket-40 households per 1,000, underscoring why proxy models never substitute for administrative income records.

All R scripts, exact `conda-lock.txt` versions, SHA-256 data checksums, and interactive figures are archived openly in the [project repository](https://github.com/tatanlabra/3cucharadas/tree/main/research/bayes-hpo-r) and documented alongside the [original bilingual write-up](https://3cucharadas.cl/en/mlops/bayes-hiperparametros-r/). Because the payoff of Bayesian tuning depends heavily on each problem's geometry, I'd love to see readers run the same protocol on slower models or narrower search spaces and compare where Bayes truly pulls away.
