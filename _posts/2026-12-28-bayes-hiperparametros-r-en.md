---
layout: single
classes: [post3-evidence]
title: "Bayesian hyperparameters in 3 spoonfuls (II): what happens when you race five tuners in R"
subtitle: "Five tuning strategies, 10 seeds each, 12,500 LightGBM fits on 91,578 Chilean households, a held-out December test set, and a new wave six months later"
date: 2026-12-28 10:00:00 -0300
last_modified_at: 2026-12-28 10:00:00 -0300
categories: [mlops, hpo, r]
tags: [rstats, tidymodels, mlr3mbo, bayesian-optimization, hyperparameter-optimization, lightgbm, proxy-means-test, rsh, chile, reproducibility]
description: "A replicated race in R: Bayesian optimisation vs random search, Latin hypercube, annealing and mlr3mbo on a proxy means test in Chile's Social Registry."
excerpt: "I put my own premise to the test in R: 5 strategies, 10 seeds, 12,500 LightGBM fits on Chile's Social Registry, plus a held-out test set and a second wave six months later."
author: clabra
lang: en
ref: bayes-hiperparametros-r
permalink: /mlops/bayes-hiperparametros-r/
toc: true
toc_sticky: true
math: false
comments: true
author_profile: true
published: true
entorno: "EndeavourOS (Arch) · Intel Core i7-8550U (4C/8T) · 23 GiB RAM · R 4.5.3 in a conda environment (tune 2.1.0, GauPro 0.2.18, finetune, bonsai + LightGBM 4.7.0, mlr3mbo 0.3.3)"
repo: https://github.com/tatanlabra/3cucharadas/tree/main/research/bayes-hpo-r
visual_id: bayes-hiperparametros-r
table_contract: explicit-v1
header:
  overlay_image: /assets/images/heroes-v2/bayes-hiperparametros-r/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/bayes-hiperparametros-r/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser: /assets/images/heroes-v2/bayes-hiperparametros-r/teaser-1280x720.webp
  teaser_mobile: /assets/images/heroes-v2/bayes-hiperparametros-r/teaser-mobile-640x360.webp
  og_image: /assets/images/heroes-v2/bayes-hiperparametros-r/og-1200x630.webp
  og_image_alt: "Topographic surface of the Gaussian-process surrogate (GauPro Matérn 3/2) over LightGBM learning rate and tree depth, with the 30-evaluation Bayesian optimisation path rendered in cyan, violet, and rose over deep navy."
ai_disclosure:
  level: some_ai
  components:
    text: assisted
    hero: human
distribution:
  social: false
  feeds: [r]
  republish: []
  skip_reason: "Candidata local: la difusión se habilita tras la revisión editorial humana y el commit canónico."
---

{% include post-takeaway.html
  lang="en"
  gloss_hint=true
  lead="I put my own conviction to the test—that Bayesian optimisation tunes models more robustly than random search—using Chile's public Social Registry of Households (RSH) sample. In R I raced five strategies across 12,500 LightGBM fits, scored the winners on a held-out December split and a wave six months later, and opened the winning model with exact TreeSHAP and LIME. Switching from linear econometrics to gradient-boosted trees moves the ranking substantially (+0.031 to +0.033 Kendall's tau-b in December, roughly 13 to 17 fewer bracket-40 households omitted per 1,000 under fixed coverage), while Bayesian optimisation earns a tiny cross-validation edge (0.005 to 0.007 RMSE) that does not yield a consistent winner across all 10 seeds out of sample."
  c1="**The dataset and equation:** I introduce Chile's open BIDAT RSH sample (labour, schooling, care/dependency, and housing modules), lay out the proxy-means-test equation, and show why a single administrative flag outweighs tuning (+0.041 tau-b)."
  c2="**The race in R:** 5 strategies × 10 seeds × 50 trials × 5 folds (2,500 valid evaluations, 12,500 fits). Bayes placed 67.0% of its trials inside the good zone versus 18.3% without adaptation, yet the plateau is so wide every method lands there quickly."
  c3="**Out-of-sample verdict & glassbox:** across all 10 seeds, no pair involving Bayes separates out of sample (Wilcoxon p ≥ 0.10). Opening the winning model with TreeSHAP and LIME shows labour and human capital (48.9%) plus demographics and care (33.9%) drive the signal, while two real households illustrate why a PMT succeeds or excludes."
%}

Imagine cooking an expensive broth when you can afford only 50 trials of salt, heat, time, and spices. Testing every combination in a table (a **full factorial grid**) burns the budget before you start. Throwing darts at random (**random search**) covers ground fast but forgets what just failed. {% include gloss-term.html lang="en" term="Bayesian optimisation" def="A sequential search strategy that uses past trials to build a probabilistic map of expected error and uncertainty, then picks the next setting most likely to improve on the best found so far." example="After 10 trials, it estimates where the error looks lowest and where it is still blind before training trial 11." %} offers a tidier path: after each trial it updates a mental map of where the best result seems to live and where it is still guessing, then uses that map to pick the next attempt.
{: .text-justify}

In June I published the [first instalment on Bayesian hyperparameters]({{ "/mlops/bayes-hiperparametros/" | relative_url }}) in Python and promised a second leg on real data. Here is that second leg, rebuilt from scratch in R with {% include gloss-term.html lang="en" term="tidymodels" def="A collection of R packages sharing one grammar for preprocessing, model specifications, resampling, hyperparameter tuning, and metrics." example="tune_bayes() runs Bayesian optimisation on any parsnip model with nearly the same syntax as tune_grid()." %} (tune 2.1.0, finetune, bonsai, and LightGBM) plus mlr3mbo as an independent check. I started convinced that Bayesian tuning was, by design, more robust than searching ranges or sampling at random. Testing that premise against five explicit hypotheses—with strict cross-validation integrity gates and zero dropped folds[^note-safeguard]—forced me to qualify it heavily. And opening the winning model afterward with glassbox explainability turned up something even more valuable than the race of {% include gloss-term.html lang="en" term="hyperparameter tuners" def="Automated search algorithms that evaluate combinations of hyperparameters—the external knobs governing how a model learns, such as learning rate or tree depth—to find the configuration with the lowest validation error." example="Here I race five tuners: random search, Latin hypercube sampling, Gaussian-process Bayesian optimisation, simulated annealing, and random-forest Bayesian optimisation." %}: a concrete look at how much public-policy insight Chile's open Social Registry sample puts within reach in R. Because whether Bayes pays off depends on each problem's geometry, consider this an open invitation to **test the same protocol on your own use cases** and add evidence on when Bayesian tuning genuinely pulls ahead.
{: .text-justify}

All code, the reproducible conda environment, and SHA-256 checksums for the public datasets live in the [project repository](https://github.com/tatanlabra/3cucharadas/tree/main/research/bayes-hpo-r).
{: .text-justify}

---

## Spoonful 1: Chile's public RSH sample and the equation we are estimating

Before picking a search algorithm comes a substantive question: **what economic and public-policy relationship are we actually trying to estimate?** If the equation is misspecified or circular, the cleverest tuner only learns to exploit a shortcut faster.
{: .text-justify}

### Introducing Chile's public Social Registry (RSH) sample on BIDAT

For readers outside Chile—or analysts who have not yet explored this open dataset—the **Registro Social de Hogares (RSH)** is the administrative backbone the Chilean state uses to characterise millions of households and target social transfers and care programmes. Through its open data portal [BIDAT](https://bidat.gob.cl/), the Ministry of Social Development and Family periodically releases a **1% stratified statistical microdata sample** under a CC BY licence: here I use the [December 2025 sample](https://bidat.gob.cl/details/ficha/dataset/registro-social-de-hogares-muestra-diciembre-2025) (171,032 people in 91,578 households, with its [updated official codebook](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/df71a718-d849-4c2b-8cb5-c69585b44a58/resource/bd0c4817-8fd3-43be-9d9e-388c7be99bda/download/diccionario_rsh_muestra_actualizada.csv)) and the [June 2026 sample](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/f78246ba-c9ae-42a7-b4c0-94c36b41738e) (170,842 people in 91,782 households[^mdsf2026]). Every row represents an individual linked by anonymous person and household IDs, letting anyone reconstruct full household structure and study intra-household dynamics without exposing personal identities.
{: .text-justify}

What makes this public sample a rare open-data asset is that it preserves **selected variables from core modules of the real RSH form**: **labour and education** (employment status, years of schooling from 0 to 21, educational attainment, and school attendance), an aggregate **care, disability, and dependency** indicator (presence of disability, dependency, or special educational needs, which can be crossed with young children, older adults 65+, and employment inside the same household), key **housing and basic services** fields (dwelling type—house, flat, room inside a dwelling, or precarious housing—land and dwelling tenure, main-occupant status, occupied bedrooms, water source and distribution, and sanitation), plus core demographics (eight age brackets, sex, relationship to head, nationality, indigenous identity) and territory (all 16 regions and urban/rural zone). For privacy, the sample omits addresses and income figures, while publishing each household's official {% include gloss-term.html lang="en" term="Socioeconomic Classification (CSE)" def="Chile's official targeting tier for social programmes: seven brackets (40, 50, 60, 70, 80, 90, and 100) from highest to lowest relative vulnerability, built from administrative and self-reported income, a needs index, and a means test." example="A household in bracket 40 sits in the most vulnerable national tier and qualifies for most cash transfers." %} bracket: 40, 50, 60, 70, 80, 90, and 100.
{: .text-justify}

### The functional form: from the official state rule to a proxy means test

The Ministry's official rule (MDSF 2024[^mdsf2024]) assigns brackets explicitly: sum labour, pension, and capital income across adults (subject to administrative rules and exceptions), divide by a household needs index (scaling with household size, age, disability, and dependency), and apply a **means test** that can set upper bracket floors or assign bracket 100 directly when two or more very-high-value assets are present. Reconstructing that income-based ranking solely from observable household traits—without seeing income—has an established name in development economics and social policy: a {% include gloss-term.html lang="en" term="proxy means test (PMT)" def="A targeting method that predicts household welfare or income from easily observed characteristics (housing, assets, schooling, demographics) when direct income cannot be verified." example="Many cash-transfer programmes in Latin America and Africa rank households with a PMT regression rather than declared income." %}.
{: .text-justify}

<div class="editorial-equation">
  <p><strong>Conceptual functional form and estimand (household level <em>h</em>):</strong></p>
  <p class="editorial-equation__formula">Official state formula: &nbsp; CSE<sub>h</sub> = T( Income<sub>h</sub> / Needs<sub>h</sub> ; Assets<sub>h</sub> )</p>
  <p class="editorial-equation__formula">PMT equation estimated without income: &nbsp; y<sub>h</sub> = f( D<sub>h</sub> , E<sub>h</sub> , V<sub>h</sub> , T<sub>h</sub> ) + ε<sub>h</sub></p>
  <ul>
    <li><strong>Target (y<sub>h</sub>):</strong> national percentile midpoint of the CSE bracket (20, 45, 55, 65, 75, 85, and 95), evaluated out of sample via rank concordance (tau-b) and bracket-40 exclusion.</li>
    <li><strong>Four observable policy blocks (34 attributes, excluding Assets<sub>h</sub>):</strong> demographics, gender, and care/dependency (<strong>D<sub>h</sub></strong>, 15 attributes), labour and human capital (<strong>E<sub>h</sub></strong>, 8 attributes), housing and basic services (<strong>V<sub>h</sub></strong>, 9 attributes), and territory (<strong>T<sub>h</sub></strong>, 2 attributes).</li>
    <li><strong>Three competing specifications for f(·):</strong> an additive linear equation—<strong>ŷ<sub>h</sub> = β<sub>0</sub> + β<sub>D</sub>′D<sub>h</sub> + β<sub>E</sub>′E<sub>h</sub> + β<sub>V</sub>′V<sub>h</sub> + β<sub>T</sub>′T<sub>h</sub></strong> (OLS and elastic net, imposing constant marginal weights)—, an <strong>ordered logit</strong> modelling cumulative log-odds across the seven brackets with non-linear probability effects (mapped to expected percentiles), and a gradient-boosted tree ensemble—<strong>ŷ<sub>h</sub> = φ<sub>0</sub> + Σ<sub>m=1..500</sub> η · g<sub>m</sub>(D<sub>h</sub>, E<sub>h</sub>, V<sub>h</sub>, T<sub>h</sub>)</strong>—, which captures non-linear thresholds and automatic interactions governed by its hyperparameters (such as learning rate <strong>η</strong> and tree depth of each <strong>g<sub>m</sub></strong>).</li>
    <li><strong>Public-policy meaning of the residual (ε<sub>h</sub>):</strong> combines unobserved income dynamics (informal work, low wages, recent income shocks), omitted factors, imperfect specification, and possible measurement error. No PMT removes ε<sub>h</sub>, driving the fixed-coverage omission of bracket-40 households measured in Spoonful 3 (note: actual programme eligibility varies by benefit).</li>
  </ul>
</div>

Framing the equation this way gives the benchmark policy meaning beyond pure prediction. It connects directly to decades of proxy-targeting research—linear regressions on household proxies (Grosh and Baker 1995[^grosh1995]), their documented exclusion errors (Brown, Ravallion, and van de Walle 2018[^brown2018]), and out-of-sample machine learning (McBride and Nichols 2018[^mcbride2018])—with a local policy twist: Chile moved away from an imputed-income proxy instrument (the Ficha de Protección Social) when it launched the RSH in January 2016 (Government of Chile 2015[^gobcl2015]). Above all, it draws a clear epistemic boundary up front: **this equation neither identifies causal effects nor measures "true vulnerability"**; it quantifies how much of an official income-based ordering is encoded in household labour, education, care, and housing traits.
{: .text-justify}

Two practical details help read every number below. Bracket 40 holds **50.9%** of sample households in December 2025 (53.4% in June 2026) because "40%" reflects a national calibration rather than an internal registry quantile, where lower-income households are over-represented. I also trained models under a smooth continuous loss—{% include gloss-term.html lang="en" term="root mean squared error (RMSE)" def="Average distance between predicted and observed values, penalising large misses more heavily; measured here in percentile points." example="An RMSE of 21 points means typical prediction errors sit around that scale." %} on bracket midpoints—while evaluating out of sample on three targeting-relevant metrics: {% include gloss-term.html lang="en" term="Kendall's tau-b" def="A rank correlation between -1 and 1 measuring how often a model orders pairs of households in the same direction as their true bracket (1 is perfect ordering; 0 denotes no net concordance)." example="A tau-b of 0.49 means concordant pairs far outnumber discordant ones." %}, area under the ROC curve (AUC) for bracket 40, and a direct diagnostic count: **how many households officially classified in bracket 40, out of every 1,000, are omitted** when selecting the exact same headcount (fixed coverage; actual benefit eligibility depends on each programme).
{: .text-justify}

```r
# One row per household (FOLIOF); bracket and dwelling attributes are constant within households
h <- p[, .(
  tramo = first(TRAMO_CSE), n_pers = .N,
  n_working = sum(TRABAJO == 1), n_disab = sum(DISC_DEP_NEE == 1),
  school_max = max(ESCOLARIDAD, na.rm = TRUE),
  school_head = ESCOLARIDAD[PARENTESCOID == 1][1],
  dwelling_type = first(TIPOVIVIENDA), sanitation = first(SISTEMABANO),
  bedrooms = first(DORMITORIOSOCUPADOS), region = first(C_REGION)
  # ... 34 observable attributes (64 predictors after dummies and lumping levels < 0.1%)
), by = FOLIOF]
h[, percentile_mid := c(`40` = 20, `50` = 45, `60` = 55, `70` = 65,
                        `80` = 75, `90` = 85, `100` = 95)[as.character(tramo)]]
```

### The administrative rule I excluded from the equation before turning a single knob

The public file includes a binary column flagging households with at least one high- or very-high-value asset (`MEDIOS_ACTIVOS`, the `Assets_h` component of the official formula). Cross-tabulated by bracket, its mean was **exactly 0.000 in brackets 40 and 60**, and positive in brackets 50, 70, 80, 90, and 100 (including 136 households in bracket 100 in December), consistent with the official means test setting upper floors and assigning bracket 100 directly when two or more very-high-value assets are present (MDSF 2024[^mdsf2024]). Although that flag exists when the state scores a household, keeping it inside a pure PMT equation feeds a mechanical piece of the target formula straight into the inputs. I removed it from all main models and kept it solely as an explicit diagnostic.
{: .text-justify}

{: .table-caption}
**Table 1** — Including the high-value-assets flag boosts ranking far more than any tuner (December 2025 holdout, 18,319 households)

| Model | Without assets flag (tau-b) | With assets flag (tau-b) | Rule-driven jump | Eligible missed per 1,000 |
| --- | ---: | ---: | ---: | ---: |
| Linear regression (OLS PMT) | 0.459 | 0.500 | +0.041 | drops from 256 to 234 |
| LightGBM defaults (100 trees) | 0.490 | 0.533 | +0.043 | drops from 240 to 220 |
{: .table--compact .table--scroll}

In December 2025, tuning LightGBM adds roughly 0.002 to 0.005 points of tau-b (and up to ~0.012 in June 2026 against an untuned 500-tree comparator). **One column tied to the official formula weighs four to ten times more than hyperparameter tuning.**
{: .text-justify}

{% include meme.html image_path="/assets/images/bayes-hiperparametros-r/xkcd-1838-machine-learning-742x877.png" ancho="742" alto="877" ancho_visible="371" alt="xkcd comic. One person asks: \"This is your machine learning system?\" Another, standing with a paddle on a pile of maths symbols, answers: \"Yup! You pour the data into this big pile of linear algebra, then collect the answers on the other side.\" \"What if the answers are wrong?\" \"Just stir the pile until they start looking right.\"" caption="Tuning is stirring the pile; no paddle warns you that the equation has a shortcut." obra="Machine Learning" credito="xkcd no. 1838, by Randall Munroe" fuente="https://xkcd.com/1838/" licencia="cc-by-nc-2.5" texto="No optimiser warns you about that shortcut: it optimises a clean equation and a circular one with equal enthusiasm." %}

### The econometric floor with no knobs

I split the 91,578 December 2025 households 80/20 (**73,259 training**, **18,319 holdout**), preserving exact proportions across all seven CSE brackets. Inside the 80% training set I fixed one {% include gloss-term.html lang="en" term="5-fold cross-validation" def="A resampling scheme that splits training data into five equal blocks, fitting five times with each block held out once and averaging the error without touching the final test set." example="Every single one of the 50 candidate trials in the race actually runs five full model fits." %} shared by every model and tuner. I also held back a second exam six months later: the **June 2026** public sample (91,782 households; lacking longitudinal household IDs, I treat it as an out-of-time check with possible partial household overlap).
{: .text-justify}

I estimated three econometric baselines: two additive linear models—ordinary least squares (OLS PMT) and elastic net tuned inside the same five folds across all 64 normalised predictors—plus an ordered logit (62 non-collinear predictors, like OLS, mapped to expected percentiles). Here elastic net picked a near-zero penalty (0.0038) and matched OLS to the third decimal (tau-b 0.4590 vs. 0.4589): with 73,259 households and 64 predictors, linear regularisation barely moved the fit. The natural next step is relaxing the functional form to gradient-boosted trees with interactions—and testing how much the tuning strategy matters.
{: .text-justify}

---

## Spoonful 2: five tuners on the same track

### Five strategies, one budget, ten repetitions

I fixed LightGBM (Ke et al. 2017[^ke2017]) at 500 trees and opened six hyperparameters governing the ensemble's functional form: **learning rate** (the step size *η* controlling how aggressively each tree corrects the previous ones), maximum **tree depth** (*g*<sub>m</sub>), minimum households per leaf, minimum split gain, row subsampling fraction, and candidate features per split (up to the uniform verified maximum of 64 across all five folds). Every strategy received **exactly 50 trials** (five CV fits per trial), repeated across **10 independent seeds** to separate repeatable edges from lucky draws. Total: **2,500 valid evaluations** (2,395 unique settings, as Bayes and {% include gloss-term.html lang="en" term="simulated annealing" def="An iterative search method inspired by metallurgy, where metal is heated and cooled slowly to relieve internal defects and settle into a low-energy state. Early on it accepts occasional worse moves to escape local traps; as the temperature cools, it tightens around improvements." example="In finetune::tune_sim_anneal(), early iterations explore bolder neighbours while later steps refine around the incumbent best." %} share the exact same 10 initial {% include gloss-term.html lang="en" term="Latin hypercube sampling (LHS)" def="A space-filling sampling design that divides each hyperparameter range into equal strata and places points in one shot so every margin is covered evenly without clumping." example="With 50 points across six dimensions, LHS covers the learning-rate range much more evenly than 50 independent random draws." %} points per seed) and 12,500 complete fits with zero dropped folds.
{: .text-justify}

{: .table-caption}
**Table 2** — The five contenders (fixed budget: 50 trials × 5 folds per run)

| Strategy | How it chooses what to test | R implementation |
| --- | --- | --- |
| Random search | Draws 50 independent settings inside the search ranges | `grid_random()` + `tune_grid()` |
| Latin hypercube (LHS) | Spreads 50 points in one shot so every margin is covered evenly | `grid_space_filling(type = "latin_hypercube")` |
| Bayesian optimisation (GP+EI) | Starts with 10 LHS points, then proposes 40 via a Gaussian process and expected improvement | `tune::tune_bayes()` |
| Simulated annealing | Starts from the exact same 10 LHS points, then walks locally with controlled exploration | `finetune::tune_sim_anneal()` |
| Bayesian optimisation with forest (RF+EI) | Same sequential surrogate logic, swapping the Gaussian process for a random forest | `mlr3mbo::bayesopt_ego` |
{: .table--compact .table--scroll}

I skipped a full factorial grid deliberately: with six knobs, even two levels per dimension require 64 points, exceeding the budget. Bergstra and Bengio (2012[^bergstra2012]) established random search—not an oversized grid—as the fair baseline. Adding mlr3mbo with a random-forest surrogate also contrasts two surrogate families rather than relying on one implementation.
{: .text-justify}

Here is the core tidymodels snippet (the full recipe, fixed folds, and integrity gates live in the repository):
{: .text-justify}

```r
# Excerpt from R/02_race.R (loads tidymodels, bonsai, rec, folds, and MTRY_MAX from R/00_setup.R)
spec <- boost_tree(trees = 500, learn_rate = tune(), tree_depth = tune(),
                   min_n = tune(), loss_reduction = tune(),
                   sample_size = tune(), mtry = tune()) |>
  set_engine("lightgbm", num_threads = 1, verbose = -1, seed = 1) |>
  set_mode("regression")
wf <- workflow(rec, spec)

params <- extract_parameter_set_dials(wf) |>
  update(learn_rate = learn_rate(c(-3, -0.5)), tree_depth = tree_depth(c(2L, 12L)),
         min_n = min_n(c(5L, 300L)), loss_reduction = loss_reduction(c(-6, 1)),
         sample_size = sample_prop(c(0.4, 1)), mtry = mtry(c(5L, MTRY_MAX)))

set.seed(seed)
lhs_10 <- grid_space_filling(params, size = 10, type = "latin_hypercube") |>
  mutate(across(c(tree_depth, min_n, mtry), ~ as.integer(round(.x)))) |>
  slice_sample(prop = 1)

init <- tune_grid(wf, folds, grid = lhs_10, metrics = metric_set(rmse))
bo <- tune_bayes(wf, folds, initial = init, iter = 40, param_info = params,
                 metrics = metric_set(rmse), objective = exp_improve(),
                 control = control_bayes(no_improve = Inf, seed = seed))
stopifnot(all(collect_metrics(bo)$n == 5L))  # hard gate: zero partial fold averages
```

Under the hood, tidymodels Bayesian optimisation (tune 2.1.0, which replaced GPfit with GauPro[^note-gaupro]) alternates two steps. First it fits a {% include gloss-term.html lang="en" term="Gaussian process" def="A probabilistic surrogate model that predicts both expected error and uncertainty for untested hyperparameter combinations based on past trials." example="After testing learning rates 0.01 and 0.1, it estimates the error at 0.04 along with a band of doubt." %} to past results. Next it scores 5,000 candidate combinations and picks the one maximising {% include gloss-term.html lang="en" term="expected improvement (EI)" def="An acquisition rule that scores each candidate by how much it is expected to beat the current best, balancing low predicted error against high uncertainty." example="An unexplored region with high uncertainty can beat a well-known point that only promises a tiny gain." %} (Jones, Schonlau, and Welch 1998[^jones1998]; Kuhn and Silge 2022[^kuhn2022]). When early points leave the surrogate unstable, the package temporarily jumps to a distant untested point to gather information.
{: .text-justify}

### What happened in the race: everyone reaches the same floor before trial 15

<div class="editorial-guide">
  <p><strong>What to watch in Figure 1 (and its cinema-mode animation):</strong></p>
  <ul>
    <li><strong>Lines only drop or stay flat:</strong> each curve tracks the <em>best</em> error found up to that trial (median of 10 seeds). Lower is better.</li>
    <li><strong>The green band is a descriptive closeness reference:</strong> one single-CV standard error (0.061 points). Entering it shows how tightly all five curves cluster near the best observed floor.</li>
    <li><strong>Watch the live scoreboard at top right when playing the animation:</strong> within the first 10 trials all five drop into the tie band together, and over the remaining 40 trials the gap from 1st to 5th shrinks to just <strong>0.007 points</strong>.</li>
  </ul>
</div>

{% include cinema-video.html
  id="fig1-race"
  lang="en"
  asset_dir="/assets/images/bayes-hiperparametros-r/"
  fig_base="fig1-race"
  video_base="anim-race"
  img_format="png"
  width="1200"
  height="720"
  alt="Line chart of the best 5-fold cross-validated RMSE found after each of 50 evaluations for five tuning strategies, 10 seeds each; the cumulative best error decreases or stays flat as evaluations accumulate. All five median curves finish within 0.007 points inside the shaded descriptive one-standard-error band."
  video_title="1080p animation of the five-tuner race from trial 1 to 50 with a live scoreboard: all five medians enter the tie band quickly and finish just 0.007 points apart."
  caption="<strong>Figure 1.</strong> Best cross-validated RMSE found so far (lower is better; vertical axis truncated at 21.28). Thick lines show medians across 10 seeds and thin lines show individual seeds. The shaded band marks one single-CV standard error (0.061) above the best median as a descriptive reference."
  source="MDSF, BIDAT public RSH sample (Dec 2025). 50 runs × 50 evaluations × 5 folds."
  csv_path="/assets/images/bayes-hiperparametros-r/race_evals.csv"
  rss_url="https://3cucharadas.cl/en/mlops/bayes-hiperparametros-r/#fig1-race"
%}

Figure 1 and its cinema-mode animation tell the same story at two speeds. By trial 10, all five strategies had already dropped into a narrow corridor (medians from 21.194 to 21.205 RMSE), inside the shaded band marking one standard error (0.061 points). At trial 50, all five finished bunched together: mlr3mbo at 21.1830, GP+EI Bayes at 21.1831, simulated annealing at 21.1868, Latin hypercube at 21.1882, and random search at 21.1899.
{: .text-justify}

Two pre-specified hypotheses were tested here. **H2** predicted an early Bayesian lead at trial 15; it was **not supported**, as every contrast crossed zero. At trial 50 (**CV half of H3**), comparing the 10 seeds via a non-parametric Wilcoxon test does reveal a real yet tiny CV edge for GP+EI Bayes over random search (0.0068 RMSE lower, p = 0.014) and Latin hypercube (0.0051 lower, p = 0.017), tied with mlr3mbo. Shaving five thousandths inside cross-validation is measurable, yet smaller than one-tenth of one standard error—raising an immediate question: **why is it so easy for every strategy to land on the same floor?**
{: .text-justify}

### How Bayes decides step by step (and why the terrain makes arrival easy)

Six knobs cannot be plotted at once. To watch Bayesian optimisation think, I repeated the test while moving only the two main knobs—learning rate and tree depth—holding the other four fixed. With only 13 × 12 = 156 combinations, I computed the **complete hidden brute-force map** (780 fits), something you never see in production. Across those 156 settings, RMSE and Kendall's tau-b ordered models almost identically (Spearman correlation −0.986).
{: .text-justify}

I then ran five seeds each of Bayes, Latin hypercube, and random search at budget 30, and rebuilt the step-by-step surrogate for seed 1 (declared before inspecting results)[^note-reconstruction]. To follow Figure 2 and its animation effortlessly, picture searching for the lowest valley under a blanket of fog with only 30 elevation measurements:
{: .text-justify}

<div class="editorial-guide">
  <p><strong>What each panel in Figure 2 (and its cinema-mode animation) shows:</strong></p>
  <ul>
    <li><strong>Panel 1 (left) — Your sketch of the valley:</strong> from the points measured so far, Bayes draws the error it expects across the board. <strong>Yellow</strong> means low predicted error; <strong>dark blue</strong> means high error.</li>
    <li><strong>Panel 2 (centre) — Where the fog is still thick:</strong> <strong>bright</strong> patches mark unexplored regions. Each new dot turns off the bright patch around it because doubt disappears where Bayes just measured.</li>
    <li><strong>Panel 3 (right) — The real terrain underneath:</strong> all 156 brute-force tests that Bayes <em>cannot see</em>. The dotted border outlines the <strong>good plateau</strong> (37 cells matching the optimal star). Follow the arrow from the latest dot (ring) to the actual next test (<strong>×</strong>).</li>
  </ul>
</div>

{% include cinema-video.html
  id="fig2-surrogate"
  lang="en"
  asset_dir="/assets/images/bayes-hiperparametros-r/"
  fig_base="fig2-surrogate-k30"
  video_base="anim-surrogate"
  img_format="png"
  width="1450"
  height="620"
  alt="Three-panel heat-map dashboard over learning rate (log scale) and tree depth: left, the Gaussian-process posterior mean after 30 evaluations; centre, the Gaussian-process standard deviation showing shrinking uncertainty around tested points; right, the 156-configuration brute-force reference surface with the 37-point plateau outlined and the best grid point marked by a star."
  video_title="1080p three-panel animation from trial 5 to 30 over learning rate and tree depth: what Bayes believes (left), where it is still uncertain (centre), and the hidden 156-test truth (right)."
  caption="<strong>Figure 2.</strong> What the Bayesian surrogate believes (left), where it is still uncertain (centre), and what brute force measured across 156 tests (right) when moving only learning rate and tree depth. Dots show tested settings, the ring marks the latest evaluation, and the star marks the best point on the real map."
  source="MDSF, BIDAT public RSH sample (Dec 2025). Seed 1 declared before inspecting runs; seeds 2 to 5 in the repository."
  rss_url="https://3cucharadas.cl/en/mlops/bayes-hiperparametros-r/#fig2-surrogate"
%}

Watching the three panels side by side removes all mystery from the race. On the right panel, the best brute-force point (21.233 RMSE) is not a hidden needle: it sits inside a **yellow plateau covering 37 of the 156 grid cells (23.7% of the board)**. Across the five seeds, the first trial to land on that plateau arrived at median trial **2** for Bayes (in every seed, during the 5-point initial Latin hypercube before the surrogate proposed anything), median **2** for Latin hypercube, and median **3** for random search. Notice the vertical stripes on the left panel too: colour changes sharply across learning rate from left to right and barely shifts across tree depth above 5. Bayes learns that shape cleanly, yet the good valley is wide enough that throwing darts lands there just as fast.
{: .text-justify}

### The protagonist is the plateau, not a magic knob

Back in the full six-dimensional race, the 2,500 valid evaluations repeat the same lesson (**H4 supported**), while giving Bayes fair credit. The global best setting in CV (21.1745 RMSE) is surrounded by **977 evaluations (39.1% of the pooled log)** within one standard error (0.0593 points). Splitting by strategy reveals an important contrast: **Bayes placed 67.0% of its trials inside the good zone** (335 of 500), versus 46.8% for annealing, 45.0% for mlr3mbo, 18.8% for Latin hypercube, and 17.8% for random search. The observed hit rate among memoryless strategies—**18.3%** (183 of 1,000)—measures how frequently non-adaptive sampling hits the good region in six dimensions. Bayes genuinely aims nearly four times more shots at the target, yet at a baseline hit rate near one in five trials, 50 random darts hit it repeatedly too.
{: .text-justify}

<figure class="post3-figure data-visualization" id="fig3-plateau">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-en-light-desktop.png' | relative_url }}" data-light-href="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-en-light-desktop.png' | relative_url }}" data-dark-href="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-en-dark-desktop.png' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" type="image/png" srcset="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-en-light-mobile.png' | relative_url }}" data-light-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-en-light-mobile.png' | relative_url }}" data-dark-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-en-dark-mobile.png' | relative_url }}">
      <img class="post3-theme-image" width="1200" height="720" src="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-en-light-desktop.png' | relative_url }}" data-light-src="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-en-light-desktop.png' | relative_url }}" data-dark-src="{{ '/assets/images/bayes-hiperparametros-r/fig3-plateau-en-dark-desktop.png' | relative_url }}" alt="Six scatter panels of cross-validated RMSE against each hyperparameter for all 2,500 valid evaluations (5/5 folds), highlighting the 977 evaluations within one single-CV standard error of the best (18.3% among the 1,000 non-adaptive trials)." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figure 3.</strong> All 2,500 valid evaluations in the race (2,395 unique configurations), highlighting those within one single-CV standard error of the best. The optimum sits on a wide plateau driven mainly by learning rate and tree depth.
    <span class="figure-source">Source: MDSF, BIDAT public RSH sample (Dec 2025). 2,500 valid evaluations (5/5 folds).</span>
  </figcaption>
</figure>

Figure 3 shows that imbalance at a glance: keeping learning rate between 0.014 and 0.136 and tree depth between 4 and 12 suffices to enter the good band, while the remaining four knobs span virtually their entire allowed ranges. A surrogate random forest fitted to the tuning log (following Hutter, Hoos, and Leyton-Brown 2014[^hutter2014]) confirms it in Figure 4: **learning rate accounts for 92.5% of normalised permutation importance** (94.3% on the 1,000 non-adaptive trials alone), tree depth accounts for 6.1% (5.3%), and each of the other four stays under 0.5%. Measured against LightGBM's 100-tree defaults, {% include gloss-term.html lang="en" term="tunability" def="Empirical gain from optimising hyperparameters relative to sensible library defaults (Probst, Boulesteix, and Bischl 2019)." example="Moving from 21.258 at LightGBM defaults to 21.183 tuned is a 0.075 RMSE gain." %} is low (Probst, Boulesteix, and Bischl 2019[^probst2019]): tuning trims 0.075 RMSE points in CV (from 21.258 to 21.183).
{: .text-justify}

<figure class="post3-figure data-visualization" id="fig4-importance">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-en-light-desktop.png' | relative_url }}" data-light-href="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-en-light-desktop.png' | relative_url }}" data-dark-href="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-en-dark-desktop.png' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" type="image/png" srcset="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-en-light-mobile.png' | relative_url }}" data-light-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-en-light-mobile.png' | relative_url }}" data-dark-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-en-dark-mobile.png' | relative_url }}">
      <img class="post3-theme-image" width="1200" height="620" src="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-en-light-desktop.png' | relative_url }}" data-light-src="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-en-light-desktop.png' | relative_url }}" data-dark-src="{{ '/assets/images/bayes-hiperparametros-r/fig4-importance-en-dark-desktop.png' | relative_url }}" alt="Horizontal lollipop chart comparing normalized permutation importance across the six hyperparameters in a surrogate random forest fitted to all 2,500 evaluations versus only the 1,000 non-adaptive evaluations (random search and Latin hypercube). Both subsets rank learning rate first by a wide margin." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figure 4.</strong> Normalized permutation importance of the six hyperparameters, comparing all 2,500 evaluations against the 1,000 non-adaptive evaluations (random search plus Latin hypercube) to rule out adaptive-sampling artefacts.
    <span class="figure-source">Source: MDSF, BIDAT public RSH sample (Dec 2025). Permutation importance via ranger (1,000 trees).</span>
  </figcaption>
</figure>

<details class="editorial-details" markdown="1">
<summary>Technical CV audit: bootstrap intervals, across-seed Wilcoxon tests, and 6-D plateau bounds</summary>

- **H2 (trial 15):** median difference of `tune_bayes` vs. random search = −0.0059 (95% bootstrap CI: −0.0274 to +0.0005), vs. LHS = −0.0009, vs. seed-paired annealing = −0.0004, and vs. `mlr3mbo` = −0.0028; all four intervals cross zero.
- **H3 in CV (trial 50):** all four median bootstrap intervals vs. `tune_bayes` touch or cross zero (upper bound vs. random is +0.00002, sensitive to bootstrap seed). Across the 10 seeds (unadjusted Wilcoxon), `tune_bayes` edges out random search (p = 0.014) and LHS (p = 0.017), sits on the border vs. paired annealing (p = 0.053), and ties `mlr3mbo` (p = 0.910). Subtracting fold by fold across the exact five folds—descriptive only, since training folds overlap—yields mean differences of −0.0057 to +0.0014 against paired SEs of 0.0048 to 0.0082.
- **6-D plateau geometry:** the global CV best (21.1745) came from `mlr3mbo` seed 4 (`learn_rate` = 0.040, `tree_depth` = 12, `min_n` = 118, `mtry` = 12). Inside the 6-D marginal box, 325 non-adaptive trials fell in bounds and **183 (56.3%)** truly met the 1 single-CV SE cut (worst point inside the box degraded to 21.4682 at `learn_rate` = 0.0158 and `tree_depth` = 4). Under a tighter descriptive paired fold-level 1-SE cut, **8 configurations** qualify, spanning three strategies (`bayes`, `mlr3mbo`, and `random`).

</details>

A five-thousandths gain inside cross-validation still leaves the two decisive questions unanswered: **how many more eligible households are placed accurately out of sample, and what does the winning model actually reveal about Chile's Social Registry?**
{: .text-justify}

---

## Spoonful 3: out-of-sample verdict and glassbox anatomy of the RSH

I refitted the winner of each of the 50 runs on all 73,259 training households and scored them on both held-out exams excluded from training and search: the **December 2025** holdout (18,319 households) and the **June 2026** wave (91,782 households). I also re-scored every winning setting on a fresh 5-fold split of the training set as a partition-sensitivity diagnostic.
{: .text-justify}

<figure class="post3-figure data-visualization" id="fig5-models">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-en-light-desktop.png' | relative_url }}" data-light-href="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-en-light-desktop.png' | relative_url }}" data-dark-href="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-en-dark-desktop.png' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" type="image/png" srcset="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-en-light-mobile.png' | relative_url }}" data-light-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-en-light-mobile.png' | relative_url }}" data-dark-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-en-dark-mobile.png' | relative_url }}">
      <img class="post3-theme-image" width="1200" height="760" src="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-en-light-desktop.png' | relative_url }}" data-light-src="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-en-light-desktop.png' | relative_url }}" data-dark-src="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-en-dark-desktop.png' | relative_url }}" alt="Grouped dot plot of Kendall's tau-b on the December 2025 holdout (18,319 households) and the June 2026 wave (91,782 households) across three model groups: linear econometric baselines, untuned and tuned LightGBM models, and two diagnostic models that include the leaked high-value-assets rule. The large jump occurs between linear models and boosting, while all five tuners sit virtually on top of one another." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figure 5.</strong> Out-of-sample ranking quality (Kendall's tau-b, higher is better) on both evaluation sets, grouped into linear econometrics, gradient boosting (untuned and tuned by five strategies), and the mechanical-rule leakage diagnostic.
    <span class="figure-source">Source: MDSF, BIDAT public RSH samples (Dec 2025 and Jun 2026).</span>
    <span class="figure-data"><a href="{{ '/assets/images/bayes-hiperparametros-r/model_metrics.csv' | relative_url }}">CSV</a> · <a href="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-en-light-desktop.png' | relative_url }}">PNG light</a> · <a href="{{ '/assets/images/bayes-hiperparametros-r/fig5-models-en-dark-desktop.png' | relative_url }}">PNG dark</a></span>
  </figcaption>
</figure>

{: .table-caption}
**Table 3** — Out-of-sample performance (tuned models: median over 10 seeds and min–max range from full-precision CSV)

| Model | Tau-b Dec 2025 | Tau-b Jun 2026 | RMSE Dec 2025 | AUC bracket 40 | Eligible missed per 1,000 (Dec / Jun) |
| --- | ---: | ---: | ---: | ---: | ---: |
| OLS PMT (linear econometrics) | 0.4589 | 0.4499 | 22.46 | 0.815 | 256 / 247 |
| Ordered logit | 0.4617 | 0.4362 | 21.99 | 0.816 | 252 / 254 |
| Elastic net (penalty & mixture in CV) | 0.4590 | 0.4499 | 22.46 | 0.815 | 256 / 247 |
| LightGBM defaults (100 trees) | 0.4900 | 0.4879 | 21.27 | 0.833 | 240 / 225 |
| LightGBM defaults (500 trees) | 0.4876 | 0.4783 | 21.34 | 0.832 | 240 / 227 |
| LightGBM + random search | 0.4917 [0.4914–0.4921] | 0.4899 [0.4885–0.4919] | 21.23 | 0.834 | 239 / 224 |
| LightGBM + Latin hypercube | 0.4919 [0.4916–0.4923] | 0.4905 [0.4888–0.4912] | 21.22 | 0.835 | 238 / 224 |
| LightGBM + Bayes GP+EI | 0.4918 [0.4914–0.4923] | 0.4906 [0.4899–0.4912] | 21.22 | 0.835 | 239 / 224 |
| LightGBM + simulated annealing | 0.4919 [0.4917–0.4924] | 0.4904 [0.4885–0.4915] | 21.22 | 0.835 | 238 / 224 |
| LightGBM + Bayes RF+EI (mlr3mbo) | 0.4919 [0.4915–0.4923] | 0.4904 [0.4887–0.4918] | 21.22 | 0.835 | 239 / 224 |
| *Diagnostic: OLS + assets flag* | *0.5002* | *0.4975* | *21.50* | *0.843* | *234 / 225* |
| *Diagnostic: LightGBM + assets flag* | *0.5330* | *0.5346* | *20.00* | *0.862* | *220 / 205* |
{: .table--compact .table--scroll}

Figure 5 and Table 3 break into three clear steps from bottom to top:
{: .text-justify}

**First, relaxing the functional form from linear to boosted trees moves the needle (H1 supported).** Out of every 1,000 households officially classified in bracket 40, under fixed coverage linear OLS omits **256** in December (247 in June) and ordered logit omits **252** (254 in June). Tuned LightGBM brings that down to **238–239 households** in December (224 in June)—roughly **13 to 17 fewer bracket-40 households omitted per 1,000** in December (and 23 to 30 in June). In tau-b, the representative Bayesian finalist gains +0.0306 to +0.0333 over all three linear baselines in December (and up to +0.0546 over ordered logit in June), matching the direction of McBride and Nichols (2018[^mcbride2018]).
{: .text-justify}

**Second, tuning protects a 500-tree model from {% include gloss-term.html lang="en" term="overfitting" def="When a model memorises training-set noise or quirks, lowering training error while hurting accuracy on unseen observations." example="Stacking 500 trees at LightGBM's default learning rate (0.1) drops June 2026 tau-b from 0.488 to 0.478." %}, yet no tuner consistently dominates out of sample.** Look at the untuned 500-tree row: it slips to 0.4876 in December and **0.4783 in June 2026**, classic overfitting from stacking 500 trees at the default learning rate (0.1). Every tuner fixes that and recovers up to +0.012 tau-b in June. Comparing all five tuners across their 10 seeds, however, does not sustain Bayes's tiny CV edge as a detectable out-of-sample win: **in December no pair involving Bayes reaches significance (Wilcoxon p ≥ 0.21), and in June none of the 10 pairs does (p ≥ 0.10 in both tau-b and RMSE)**—though failing to detect a difference across 10 seeds does not prove formal equivalence under H3's strict 0.002 threshold, which remains rejected in its two-wave single-finalist form. Concretely, all five tuners omit virtually the same count in June—about **224 bracket-40 households per 1,000** (under one household per thousand apart).
{: .text-justify}

**Third, re-scoring on a fresh partition cautions against over-reading thousandths (H5 supported as a diagnostic).** Evaluating all 50 winners on a fresh 5-fold split of training data produced small shifts across every method (+0.0027 for Latin hypercube up to +0.0084 for Bayes). Yet running the exact same check on **unselected baseline models** moved OLS by +0.0030 and 100-tree LightGBM by +0.0054. A single fresh split therefore blends possible selection bias (Cawley and Talbot 2010[^cawley2010]) with ordinary fold-repartition noise (Bates, Hastie, and Tibshirani 2024[^bates2024]). Separating those two cleanly requires nested cross-validation; here it is enough to see that gaps between tuners sit at the same scale as partition noise itself.
{: .text-justify}

<details class="editorial-details" markdown="1">
<summary>Technical out-of-sample audit: H1 contrasts, all 10 strategy pairs, and fresh-partition calibration</summary>

- **H1 (stratified paired bootstrap conditional on trained finalists, representative `tune_bayes` seed 2):** +0.0333 tau-b over OLS (95% CI: 0.0299 to 0.0367; +0.0410 in June), +0.0332 over elastic net (0.0298 to 0.0366), and +0.0306 over ordered logit (0.0272 to 0.0339; +0.0546 in June).
- **H3 across all 10 seeds (pairwise Wilcoxon):** in December 2025 no pair involving `tune_bayes` is statistically distinguishable (p = 0.21 to 0.91; random trails annealing and `mlr3mbo` by 0.0002–0.0003). In June 2026 all 10 pairs have p ≥ 0.10 in both tau-b and RMSE (median Bayes − `mlr3mbo` = +0.00023, p = 0.52; Bayes − random = +0.00075, p = 0.10).
- **H3 on single representative finalists:** in December all 10 pairs cross zero with \|Δtau-b\| < 0.0008. On the 91,782-household June wave, tiny seed-specific gaps appear: the LHS finalist beats `mlr3mbo` by +0.00259 tau-b and beats Bayes by −0.0176 RMSE, while the Bayes finalist beats random by +0.00108 tau-b (−0.040 RMSE) and `mlr3mbo` by +0.00219 tau-b. That breaks H3's strict single-finalist rule even though the operational gap stays under 1 eligible household per 1,000.
- **Fresh-partition sensitivity (`fresh CV − search CV`, median RMSE):** LHS +0.0027, random +0.0043, annealing +0.0052, `mlr3mbo` +0.0056, and `tune_bayes` +0.0084 (range +0.0028 to +0.0132). Unselected baseline calibration on the same split: OLS +0.0030, LightGBM 100 trees +0.0054, LightGBM 500 trees −0.0007. Descriptively, December holdout RMSE sat +0.033 to +0.042 above CV across all strategies. One open hypothesis—not tested here—is whether `tune` 2.1.0's fixed 10⁻⁶ nugget accounts for part of `tune_bayes`'s slightly larger shift.

</details>

{: .table-caption}
**Table 4** — Balance sheet of the five pre-specified hypotheses

| ID | Hypothesis | Decision rule | Empirical verdict |
| --- | --- | --- | --- |
| H1 | Tuned LightGBM beats linear PMTs out of sample | Δtau-b ≥ 0.010 and 95% CI excludes 0 in Dec 2025 | **Supported:** +0.0333 vs OLS, +0.0332 vs elastic net, +0.0306 vs ordered logit (all CIs > 0) |
| H2 | GP+EI Bayes pulls ahead early at trial 15 | Strictly lower than random and LHS, CIs exclude 0 | **Not supported:** −0.0059 vs random and −0.0009 vs LHS (all CIs cross 0) |
| H3 | By trial 50 all five converge in CV and out of sample | CV diff < 2 SE and all 10 out-of-sample pairs \|Δtau-b\| < 0.002 | **Partial support (rejected in strict two-wave form):** holds on all 10 Dec pairs (\|Δtau-b\| < 0.0008) and all 10 June seeds (Wilcoxon p ≥ 0.10), but two single-finalist June pairs exceed 0.002. In CV, Wilcoxon gives Bayes a tiny edge over random and LHS |
| H4 | Optimum sits on a wide plateau driven by 1–2 knobs | ≥ 10% non-adaptive rate in 1 single-CV SE and ≥ 3 knobs > 75% of range | **Supported:** 18.3% non-adaptive rate (67.0% in Bayes); 4 knobs span ~100% of range; learning rate carries 92.5% of importance |
| H5 | Shift on a fresh 5-fold partition is small | Median shift ≤ 0.015 RMSE | **Supported as a sensitivity diagnostic:** +0.0027 (LHS) to +0.0084 (Bayes), matching partition noise on unselected baselines |
{: .table--compact .table--scroll}

### Opening the black box: what Chile's RSH sample reveals under TreeSHAP and LIME

Stopping at Table 4 would tell us that gradient boosting outperforms a linear regression and that tuners nearly tie out of sample, without ever showing **which concrete household traits drive the ranking** or why roughly 239 of every 1,000 bracket-40 households are still missed. To answer that policy question I opened the best overall model from the race (the global CV winner found by mlr3mbo in seed 4, scoring 0.4923 tau-b and 21.21 RMSE on the December holdout) using two complementary glassbox tools: exact {% include gloss-term.html lang="en" term="Shapley values (TreeSHAP)" def="An exact game-theoretic decomposition splitting the gap between a household's prediction and the global mean across all model attributes so contributions sum exactly to the final prediction." example="If the baseline mean is 44.62 and the model predicts 27.18, TreeSHAP allocates those −17.44 points exactly across schooling, employment, housing, and other traits." %} (Lundberg and Lee 2017[^lundberg2017]; Lundberg et al. 2020[^lundberg2020]) and {% include gloss-term.html lang="en" term="LIME" def="Local Interpretable Model-agnostic Explanations: perturbs attributes around one specific household and fits a proximity-weighted linear surrogate to approximate how the black box behaves locally." example="For one household, LIME estimates how much each local trait pushes the predicted score up or down." %} (Ribeiro, Singh, and Guestrin 2016[^ribeiro2016]), presented in the additive contribution-table style popularised by Biecek and Burzykowski (2021[^biecek2021]) with the classic Titanic passenger example.
{: .text-justify}

One epistemic guardrail up front: **neither TreeSHAP nor LIME estimates causal effects**. Both decompose how the fitted model combines observable traits to approximate the RSH bracket; a positive attribution for schooling reflects predictive signal inside the PMT equation, not the causal return to an extra year of education.
{: .text-justify}

<figure class="post3-figure data-visualization" id="fig6-shap-global">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-en-light-desktop.png' | relative_url }}" data-light-href="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-en-light-desktop.png' | relative_url }}" data-dark-href="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-en-dark-desktop.png' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" type="image/png" srcset="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-en-light-mobile.png' | relative_url }}" data-light-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-en-light-mobile.png' | relative_url }}" data-dark-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-en-dark-mobile.png' | relative_url }}">
      <img class="post3-theme-image" width="1300" height="680" src="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-en-light-desktop.png' | relative_url }}" data-light-src="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-en-light-desktop.png' | relative_url }}" data-dark-src="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-en-dark-desktop.png' | relative_url }}" alt="Two-panel chart of the exact TreeSHAP decomposition of the winning LightGBM model across 18,319 December 2025 holdout households: left, the top 12 attributes ranked by mean absolute SHAP led by mean adult schooling (4.84 points), employed members (2.93), non-working adults (2.30), female household head (2.01), household size (1.99), and disability or dependency (1.31); right, total attribution share by conceptual equation block (labour and human capital 48.9%, demographics and care 33.9%, housing and services 13.0%, territory 4.3%)." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figure 6.</strong> Global exact TreeSHAP attribution of the winning LightGBM model on the December 2025 holdout (18,319 households; efficiency error < 10⁻¹²). Left: top 12 household attributes and dominant direction (↑ pushes toward higher brackets; ↓ pushes toward bracket 40). Right: combined share of each block in the conceptual equation.
    <span class="figure-source">Source: MDSF, BIDAT public RSH sample (Dec 2025). Grouped TreeSHAP across 18,319 holdout households.</span>
    <span class="figure-data"><a href="{{ '/assets/images/bayes-hiperparametros-r/shap_global.csv' | relative_url }}">CSV</a> · <a href="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-en-light-desktop.png' | relative_url }}">PNG light</a> · <a href="{{ '/assets/images/bayes-hiperparametros-r/fig6-shap-global-en-dark-desktop.png' | relative_url }}">PNG dark</a></span>
  </figcaption>
</figure>

Figure 6 loops straight back to the conceptual equation in Spoonful 1. I summed exact TreeSHAP contributions across the 64 encoded columns to group them back into the 34 real household attributes—preserving exact additive efficiency (*base* + Σ *φ* = ŷ checked within < 10⁻⁷, with 2.7 × 10⁻¹³ max error on the 64 model columns, while noting this is not necessarily identical to recomputing Shapley values from scratch over 34 grouped players). Expressed as a **share of total summed mean absolute `|SHAP|` attribution** (not percent of variance explained), **labour and human capital accounts for 48.9%**: mean adult schooling (4.84 average absolute points), employed members (2.93), non-working adults (2.30), and an employed head (1.82). The second-largest block is **demographics, gender, and care (33.9%)**, featuring three salient social-policy signals: **female household headship** ranks fourth overall (2.01 points pulling downward toward higher vulnerability), followed by **household size** (1.99) and **disability, dependency, or special educational needs** (1.31 points, eighth overall). **Housing and basic services** accounts for 13.0% (led by crowding and site tenure) and **territory** 4.3% (region).
{: .text-justify}

To ground those averages in concrete households without cherry-picking, I applied a **fixed rule in code** (the observation closest to each group's median prediction) on the December holdout (where the fixed-coverage cutoff for bracket 40 sits at 43.10 points). I extracted two contrasting real households: **Case A**, closest to the median among correctly placed bracket-40 households (27.18 points), and **Case C**, closest to the median among true bracket-40 households omitted by the model (53.16 points). Figure 7 and Table 5 walk step by step—mirroring the Titanic contribution table—from TreeSHAP's global baseline mean (44.62 points) to each exact prediction, alongside the approximate local linear LIME surrogate (starting from its own local intercept).
{: .text-justify}

<figure class="post3-figure data-visualization" id="fig7-glassbox-cases">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-en-light-desktop.png' | relative_url }}" data-light-href="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-en-light-desktop.png' | relative_url }}" data-dark-href="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-en-dark-desktop.png' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" type="image/png" srcset="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-en-light-mobile.png' | relative_url }}" data-light-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-en-light-mobile.png' | relative_url }}" data-dark-srcset="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-en-dark-mobile.png' | relative_url }}">
      <img class="post3-theme-image" width="1380" height="690" src="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-en-light-desktop.png' | relative_url }}" data-light-src="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-en-light-desktop.png' | relative_url }}" data-dark-src="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-en-dark-desktop.png' | relative_url }}" alt="Two-panel comparison of exact TreeSHAP local contributions (bars) and tabular LIME weights (diamonds) for two rule-selected real holdout households: left, Case A (bracket 40 correctly placed, predicted 27.18 vs. cutoff 43.10) pulled downward by 6 years of schooling and zero employed members; right, Case C (bracket 40 missed by the model, predicted 53.16) where living alone, being employed, and an apparent crowding ratio of 0.25 outweigh foreign nationality and renting a room inside a shared dwelling." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figure 7.</strong> Titanic-style breakdown of two real holdout households chosen by a pre-declared median rule (zero cherry-picking): Case A (bracket 40 correctly placed, left) versus Case C (bracket 40 missed by the model, right). Bars show exact TreeSHAP contributions from the baseline mean (44.62 points) and diamonds show the local linear LIME surrogate.
    <span class="figure-source">Source: MDSF, BIDAT public RSH sample (Dec 2025). Exact TreeSHAP and tabular LIME (5,000 perturbations).</span>
    <span class="figure-data"><a href="{{ '/assets/images/bayes-hiperparametros-r/glassbox_cases.csv' | relative_url }}">CSV</a> · <a href="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-en-light-desktop.png' | relative_url }}">PNG light</a> · <a href="{{ '/assets/images/bayes-hiperparametros-r/fig7-glassbox-cases-en-dark-desktop.png' | relative_url }}">PNG dark</a></span>
  </figcaption>
</figure>

{: .table-caption}
**Table 5** — Step-by-step contributions (Titanic style, Biecek and Burzykowski 2021) for two real bracket-40 households selected by median rule (bracket-40 cutoff = 43.10 points)

| Step / household attribute | Case A · Bracket 40 hit (value) | TreeSHAP A (pts) | Cumul. A | LIME A (pts) | Case C · Bracket 40 missed (value) | TreeSHAP C (pts) | Cumul. C | LIME C (pts) |
| --- | --- | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| **TreeSHAP base / LIME intercept** | *Global mean / LIME local base* | **44.62** | **44.62** | *35.01* | *Global mean / LIME local base* | **44.62** | **44.62** | *26.45* |
| 1st largest push | Mean adult schooling = 6 yrs | −6.81 | 37.81 | −7.29 | Foreign national = yes | −3.03 | 41.59 | −3.70 |
| 2nd largest push | Employed members = 0 | −6.09 | 31.72 | −10.85 | Household size = 1 | +3.03 | 44.62 | +6.65 |
| 3rd largest push | Employed head = no | −3.60 | 28.12 | −3.24 | Non-working adults = 0 | +2.59 | 47.20 | +5.24 |
| 4th largest push | Non-working adults = 1 | −2.72 | 25.40 | +1.52 | Female head = no | +2.01 | 49.21 | +2.83 |
| 5th largest push | Head schooling = 6 yrs | −2.37 | 23.03 | −2.46 | Employed head = yes | +1.82 | 51.03 | +5.06 |
| 6th largest push | Max schooling = 6 yrs | −1.24 | 21.79 | −2.09 | Crowding = 0.25 (4+ bdrms) | +1.59 | 52.62 | +3.42 |
| 7th largest push | Female head = no | +1.19 | 22.97 | +0.85 | Women in household = 0 | +1.07 | 53.69 | +2.07 |
| 8th largest push | Higher education = no | −1.09 | 21.89 | −1.80 | Employed members = 1 | +1.06 | 54.75 | −6.93 |
| Remaining 26 attributes | Owned house, 1 bdrm, RM, etc. | +5.29 | 27.18 | — | Rented room (−0.88), 12 yrs sch., etc. | −1.59 | 53.16 | — |
| **Final prediction (LightGBM / LIME)** | **Placed in bracket 40 (< 43.10)** | **27.18** | **27.18** | *27.80* | **Omitted (> 43.10 · miss)** | **53.16** | **53.16** | *49.26* |
{: .table--compact .table--scroll}

Reading Figure 7 and Table 5 together exposes two findings hidden behind aggregate accuracy:
{: .text-justify}

- **Why a PMT succeeds on a classic profile yet omits a single worker renting a room:** in **Case A** (a single adult aged 65+ in the Metropolitan Region, not working, 6 years of schooling), almost every signal aligns and pulls the prediction from 44.62 down to **27.18** (well below the 43.10 cutoff). **Case C** shows the contrast: the record shows a foreign man aged 25–44 living alone, employed, with 12 years of schooling, dwelling type coded as a room inside a dwelling under rented tenure, and occupied bedrooms coded as 4+. Although foreign nationality (−3.03) and dwelling type (−0.88) pull downward, living alone (+3.03), zero non-working adults (+2.59), male headship (+2.01), employment (+1.82 and +1.06), and the derived ratio `persons / bedrooms = 0.25` (+1.59)—a potentially problematic proxy when a household occupies one room in a 4+-bedroom house, whose exact interpretation requires further validation—push the prediction to **53.16**, leaving him outside the bracket-40 quota. Because the public file omits income and job formality, Case C illustrates how profiles compatible with low real income despite employment slip through an observables-only PMT.
- **Where TreeSHAP and LIME agree—and a practical caveat on tabular LIME:** local LIME achieves solid weighted fit over its own local perturbations (local R² = 0.70; cross-seed stability r > 0.995) and matches TreeSHAP's sign on nearly every trait. Yet look at **employed members = 1** in Case C: TreeSHAP assigns **+1.06**, whereas LIME flips the sign to **−6.93** (with an analogous flip on non-working adults = 1 in Case A). One testable hypothesis for that reversal—alongside distinct baseline references and local linear approximation—is that independent marginal perturbation replaces "1 worker" with synthetic draws of 2 or 3 workers while holding household size = 1 fixed, generating impossible households (isolating that mechanism would require constrained perturbations enforcing `employed ≤ size`). Comparing both tools warns against treating tabular LIME as an automatic oracle when structural constraints link household counts.

<details class="editorial-details" markdown="1">
<summary>Technical glassbox audit: tabular LIME protocol and reference Case B (bracket 100 above cutoff)</summary>

- **TreeSHAP verification (`R/09_glassbox.R`):** computed natively via `lightgbm::predict(..., type = "contrib")` across all 18,319 holdout households; maximum recorded error on the 64 model columns `|base_val + sum(phi_64) - y_hat|` was 2.70 × 10⁻¹³, and the 34-attribute grouped sum passed the < 10⁻⁷ hard gate.
- **Tabular LIME protocol:** 5,000 perturbations per household across the 34 raw attributes (discretising continuous variables into training quartiles while keeping exact factor levels), weighted by an exponential kernel (*σ* = 0.75 × √34) and fitted with weighted ridge regression (`glmnet`, *α* = 0, *λ* = 0.05). Local weighted R² measures surrogate fidelity **over the generated perturbations**: Case A `R² = 0.696` (two-seed stability `r = 0.9975`), Case B `R² = 0.764` (`r = 0.9938`), and Case C `R² = 0.699` (`r = 0.9959`).
- **Case B (upper-pole reference, closest to median among bracket 90–100 households):** a single working adult aged 25–44 in Biobío (`tramo = 100`), owned two-bedroom house, 12 years of schooling (`ŷ = 64.64`, placed cleanly outside the bracket-40 quota; `LIME = 58.55`). Its largest upward TreeSHAP pushes are household size = 1 (+2.90), male head (+2.86), zero non-working adults (+2.58), low crowding 0.50 (+2.29), employed head (+1.90), owned site (+1.36), and no disability (+1.13)—a remarkably similar observable silhouette to Case C, explaining why the model groups them closely without seeing income.

</details>

### An honest verdict on my premise: when does Bayes actually pay off?

My opening premise—that Bayesian optimisation is a more robust way to tune models—leaves this test in sharper focus. Across 10 repetitions, Bayes never landed in a bad corner, placed **67.0% of its trials inside the good zone** (nearly four times random search), and earned a tiny repeatable edge inside cross-validation. Yet on unseen households—and six months later—that extra precision neither produced a consistent winner nor moved even one eligible household per 1,000.
{: .text-justify}

That does not contradict large benchmarks where Bayesian optimisation decisively beats random search (Turner et al. 2021[^turner2021]); it marks the practical boundary of when its machinery pays off (Snoek, Larochelle, and Adams 2012[^snoek2012]; Shahriari et al. 2016[^shahriari2016]; Bischl et al. 2023[^bischl2023]):
{: .text-justify}

- **Use Bayesian optimisation** when several conditions line up: each fit takes long minutes or hours, the model has **high tunability** with narrow valleys worth exploiting, validation noise is small relative to the signal, the surrogate matches the search space (Gaussian process for few continuous knobs; forest or TPE for mixed/conditional spaces), and evaluations run sequentially or in small batches.
- **Use a Latin hypercube or random search** when fits take seconds and spare cores let you evaluate settings in parallel: on wide plateaus you reach the same out-of-sample performance without sequential bottlenecks.
- **Audit the equation and predictors before tuning.** Here one column tied to the administrative rule weighed four to ten times more than tuning, and switching from linear econometrics to gradient boosting weighed three to fourteen times more depending on wave and comparator.
- **Report the plateau and open the winning model.** Publishing "the optimal learning rate is 0.0402" sells false precision; pairing the plateau with TreeSHAP and real household breakdowns reveals what the model actually measures and where it fails.

**An open invitation to build cumulative evidence:** no single benchmark settles when Bayesian optimisation is worth its overhead, because the answer hinges on each problem's tunability, plateau width, and fit cost. If you work on other tabular datasets, time series, spatial models, or neural pipelines where each fit takes long minutes or hours, **I invite you to reuse this repository's reproducible protocol on your own use case** and compare where Bayes genuinely pulls ahead versus where a Latin hypercube gets you there just as well.
{: .text-justify}

<div class="editorial-callout">
  <p><strong>How to start exploring Chile's public RSH sample in R today (in 10 minutes):</strong></p>
  <p>Beyond hyperparameter tuning, the open RSH microdata sample on <a href="https://bidat.gob.cl/details/ficha/dataset/registro-social-de-hogares-muestra-diciembre-2025">BIDAT</a> (CC BY licence, official codebook, and semi-annual waves) opens concrete public-policy questions in a few lines of R:</p>
  <ul>
    <li><strong>Care, dependency, and intra-household labour:</strong> cross the indicator of disability, dependency, or special educational needs (<code>DISC_DEP_NEE</code>), young children (0–5), and older adults (65+) with women's employment inside the same household (<code>FOLIOF</code>).</li>
    <li><strong>Female headship and socioeconomic gaps:</strong> explore why female headship carries the fourth-largest predictive weight in the sample and how it interacts with schooling and household composition.</li>
    <li><strong>Shared housing and crowding proxies:</strong> cross rooms inside a dwelling (<code>TIPOVIVIENDA = 3</code>, regardless of tenure) and non-primary or missing-info occupants (<code>PRINCIPALOCUPANTE = 2</code>) to audit bedroom-count biases.</li>
    <li><strong>Semi-annual wave tracking (Dec 2025 → Jun 2026):</strong> compare regional shifts in brackets, schooling, nationality, and employment with the exact same reproducible R script.</li>
  </ul>
</div>

```r
# Direct download of the public RSH sample (Dec 2025, CC BY) and minimal household aggregation
library(data.table)
url_rsh <- "https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/df71a718-d849-4c2b-8cb5-c69585b44a58/resource/15ba35ba-356c-4089-aac1-cf936bd3632e/download/rsh_bidat_20251201_cor_reg171032.csv"
rsh <- fread(url_rsh, sep = ";", encoding = "UTF-8")
hh <- rsh[, .(tramo = first(TRAMO_CSE), n_pers = .N, employed = sum(TRABAJO == 1),
              care_dep = sum(DISC_DEP_NEE == 1), school_max = max(ESCOLARIDAD, na.rm = TRUE)),
          by = FOLIOF]
```

---

## Limits and reproducibility

Six boundaries define what this experiment can and cannot claim:

- **One dataset, one tree family, one budget.** Tuning conclusions apply to this ~73,000-household tabular problem with low tunability and 50 evaluations; deep networks, conditional pipelines, or different budgets can reverse the ranking.
- **RMSE versus ordinal ranking.** Although RMSE and tau-b correlated at Spearman −0.986 on the two-knob slice, I did not run the full six-knob race directly on tau-b.
- **Prior debugging check and temporal validation.** Both evaluation sets were scored once during initial pipeline debugging before locking the final run, and June 2026 may partially overlap December 2025 households. The Ministry also collapsed rare categories for privacy and chose December as the best of 1,000 draws (MDSF 2026[^mdsf2026]).
- **Fresh partition versus nested CV.** H5 uses a single additional partition of training data rather than full nested cross-validation.
- **Predictive interpretability, not causality.** TreeSHAP and LIME decompose the fitted model across correlated observables; they do not identify causal effects of schooling, gender, or housing on true income.
- **Indirect proxy versus administrative classification.** Omitting roughly 239 bracket-40 households per 1,000 under fixed coverage in December—vividly illustrated by Case C—underscores why the PMT literature (Brown, Ravallion, and van de Walle 2018[^brown2018]) warns against treating observable proxies as substitutes for administrative income records.

Everything is reproducible from [`research/bayes-hpo-r`](https://github.com/tatanlabra/3cucharadas/tree/main/research/bayes-hpo-r): `R/01_data.R` fetches the official BIDAT CSV files directly for [December 2025](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/df71a718-d849-4c2b-8cb5-c69585b44a58/resource/15ba35ba-356c-4089-aac1-cf936bd3632e/download/rsh_bidat_20251201_cor_reg171032.csv) and [June 2026](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/f78246ba-c9ae-42a7-b4c0-94c36b41738e/resource/adef244d-efcd-48fc-859e-6167e3571f9b/download/rsh_muestra_junio2026_reg170842.csv) (alongside the [updated official codebook](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/df71a718-d849-4c2b-8cb5-c69585b44a58/resource/bd0c4817-8fd3-43be-9d9e-388c7be99bda/download/diccionario_rsh_muestra_actualizada.csv)) and checks SHA-256 sums; `run_all.sh` executes the full end-to-end pipeline—baselines, two-dimensional slice, full tuner race, analysis, exact TreeSHAP and tabular LIME, and rendering of all seven figures, 1080p videos, and the deterministic zero-AI-pixel hero. Exact package versions are pinned in `environment.yml` and `conda-lock.txt` (R 4.5.3, tune 2.1.0, GauPro 0.2.18, LightGBM 4.7.0, glmnet, and mlr3mbo 0.3.3).
{: .text-justify}

*More R from the community at [R-bloggers](https://www.r-bloggers.com/) and [R Weekly](https://rweekly.org/).*

[^note-safeguard]: **A practical `tidymodels` + LightGBM safeguard.** When a rare category appears in a single training household (for instance, an extreme household-head age bracket), its dummy column can vanish inside one CV fold and make LightGBM abort that fold whenever `mtry` hits the global column count; if a tuner averages the four surviving folds, it can silently exploit the crash. I prevented that trap with three explicit guards: stratifying on `factor(tramo)` with `pool = 0` in `rsample` (preserving all seven exact brackets), lumping ultra-rare levels inside the recipe with `step_other(..., threshold = 0.001)`, and enforcing `stopifnot(all(collect_metrics(...)$n == 5L))` after every run.

[^note-gaupro]: Through `tune` 2.0.1, Gaussian processes were fitted with `GPfit::GP_fit()`. Starting with `tune` 2.1.0 (installed here), `tune` migrated to `GauPro::gpkm()` with a Matérn 3/2 kernel, five optimiser restarts, `nug.est = FALSE` (`nug = 1e-6`), and an internal gate (`check_gp()`) requiring leave-one-out R² > 0.1 and 95% coverage ≥ 0.1 before trusting the surrogate; if it fails, `pred_gp()` falls back to distance-based sampling farthest from tested points (which `tune` calls an *uncertainty sample*).

[^note-reconstruction]: The surrogate visualised in Video 2 and Figure 2 is an **approximate reconstruction**: it mirrors `tune` 2.1.0's `GauPro::gpkm()` call and `seed + iter` progression, passing `check_gp()` on 126 of 130 reconstructed frames (24 of 26 in seed 1; on the two early frames below threshold, the subtitle notes that the map is still unstable and jumps to an untested area). The `×` next-test marker is plotted directly at the real configuration `tune_bayes()` evaluated at step `k + 1`.

## References

[^bates2024]: Bates, Stephen, Trevor Hastie, and Robert Tibshirani. 2024. ["Cross-Validation: What Does It Estimate and How Well Does It Do It?"](https://doi.org/10.1080/01621459.2023.2197686) *Journal of the American Statistical Association* 119 (546): 1434–1445. [Scholar](https://scholar.google.com/scholar_lookup?title=Cross-Validation%3A+What+Does+It+Estimate+and+How+Well+Does+It+Do+It%3F&doi=10.1080%2F01621459.2023.2197686)

[^bergstra2012]: Bergstra, James, and Yoshua Bengio. 2012. ["Random Search for Hyper-Parameter Optimization."](http://jmlr.org/papers/v13/bergstra12a.html) *Journal of Machine Learning Research* 13 (10): 281–305. [Scholar](https://scholar.google.com/scholar_lookup?title=Random+Search+for+Hyper-Parameter+Optimization&author=Bergstra&publication_year=2012)

[^biecek2021]: Biecek, Przemysław, and Tomasz Burzykowski. 2021. [*Explanatory Model Analysis: Explore, Explain, and Examine Predictive Models*.](https://doi.org/10.1201/9780429027192) Boca Raton, FL: CRC Press. [Scholar](https://scholar.google.com/scholar_lookup?title=Explanatory+Model+Analysis%3A+Explore%2C+Explain%2C+and+Examine+Predictive+Models&doi=10.1201%2F9780429027192)

[^bischl2023]: Bischl, Bernd, Martin Binder, Michel Lang, Tobias Pielok, Jakob Richter, Stefan Coors, Janek Thomas, et al. 2023. ["Hyperparameter Optimization: Foundations, Algorithms, Best Practices, and Open Challenges."](https://doi.org/10.1002/widm.1484) *WIREs Data Mining and Knowledge Discovery* 13 (2): e1484. [Scholar](https://scholar.google.com/scholar_lookup?title=Hyperparameter+Optimization%3A+Foundations%2C+Algorithms%2C+Best+Practices%2C+and+Open+Challenges&doi=10.1002%2Fwidm.1484)

[^brown2018]: Brown, Caitlin, Martin Ravallion, and Dominique van de Walle. 2018. ["A Poor Means Test? Econometric Targeting in Africa."](https://doi.org/10.1016/j.jdeveco.2018.05.004) *Journal of Development Economics* 134: 109–124. [Scholar](https://scholar.google.com/scholar_lookup?title=A+Poor+Means+Test%3F+Econometric+Targeting+in+Africa&doi=10.1016%2Fj.jdeveco.2018.05.004)

[^cawley2010]: Cawley, Gavin C., and Nicola L. C. Talbot. 2010. ["On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation."](http://jmlr.org/papers/v11/cawley10a.html) *Journal of Machine Learning Research* 11 (70): 2079–2107. [Scholar](https://scholar.google.com/scholar_lookup?title=On+Over-fitting+in+Model+Selection+and+Subsequent+Selection+Bias+in+Performance+Evaluation&author=Cawley&publication_year=2010)

[^gobcl2015]: Government of Chile. 2015. ["Conoce el Registro Social de Hogares que desde enero de 2016 reemplazará a la Ficha de Protección Social."](https://www.gob.cl/noticias/conoce-el-registro-social-de-hogares-que-desde-enero-de-2016-reemplazara-a-la-ficha-de-proteccion-social/) gob.cl. Official announcement.

[^grosh1995]: Grosh, Margaret E., and Judy L. Baker. 1995. [*Proxy Means Tests for Targeting Social Programs: Simulations and Speculation*.](https://doi.org/10.1596/0-8213-3313-5) Living Standards Measurement Study Working Paper 118. Washington, DC: World Bank. [Scholar](https://scholar.google.com/scholar_lookup?title=Proxy+Means+Tests+for+Targeting+Social+Programs%3A+Simulations+and+Speculation&doi=10.1596%2F0-8213-3313-5)

[^hutter2014]: Hutter, Frank, Holger Hoos, and Kevin Leyton-Brown. 2014. ["An Efficient Approach for Assessing Hyperparameter Importance."](https://proceedings.mlr.press/v32/hutter14.html) In *Proceedings of the 31st International Conference on Machine Learning*, 754–762. PMLR 32 (1). [Scholar](https://scholar.google.com/scholar_lookup?title=An+Efficient+Approach+for+Assessing+Hyperparameter+Importance&author=Hutter&publication_year=2014)

[^jones1998]: Jones, Donald R., Matthias Schonlau, and William J. Welch. 1998. ["Efficient Global Optimization of Expensive Black-Box Functions."](https://doi.org/10.1023/A:1008306431147) *Journal of Global Optimization* 13 (4): 455–492. [Scholar](https://scholar.google.com/scholar_lookup?title=Efficient+Global+Optimization+of+Expensive+Black-Box+Functions&doi=10.1023%2FA%3A1008306431147)

[^ke2017]: Ke, Guolin, Qi Meng, Thomas Finley, Taifeng Wang, Wei Chen, Weidong Ma, Qiwei Ye, and Tie-Yan Liu. 2017. ["LightGBM: A Highly Efficient Gradient Boosting Decision Tree."](https://papers.nips.cc/paper_files/paper/2017/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html) In *Advances in Neural Information Processing Systems 30*. [Scholar](https://scholar.google.com/scholar_lookup?title=LightGBM%3A+A+Highly+Efficient+Gradient+Boosting+Decision+Tree&author=Ke&publication_year=2017)

[^kuhn2022]: Kuhn, Max, and Julia Silge. 2022. ["Iterative Search."](https://www.tmwr.org/iterative-search.html) Chap. 14 in *Tidy Modeling with R*. Sebastopol, CA: O'Reilly Media. [Scholar](https://scholar.google.com/scholar_lookup?title=Tidy+Modeling+with+R&author=Kuhn&publication_year=2022)

[^lundberg2017]: Lundberg, Scott M., and Su-In Lee. 2017. ["A Unified Approach to Interpreting Model Predictions."](https://proceedings.neurips.cc/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html) In *Advances in Neural Information Processing Systems 30*. [Scholar](https://scholar.google.com/scholar_lookup?title=A+Unified+Approach+to+Interpreting+Model+Predictions&author=Lundberg&publication_year=2017)

[^lundberg2020]: Lundberg, Scott M., Gabriel Erion, Hugh Chen, Alex J. DeGrave, Jordan M. Prutkin, Bala G. Nair, Ronit Katz, Jonathan Himmelfarb, Nisha Bansal, and Su-In Lee. 2020. ["From Local Explanations to Global Understanding with Explainable AI for Trees."](https://doi.org/10.1038/s42256-019-0138-9) *Nature Machine Intelligence* 2 (1): 56–67. [Scholar](https://scholar.google.com/scholar_lookup?title=From+local+explanations+to+global+understanding+with+explainable+AI+for+trees&doi=10.1038%2Fs42256-019-0138-9)

[^mcbride2018]: McBride, Linden, and Austin Nichols. 2018. ["Retooling Poverty Targeting Using Out-of-Sample Validation and Machine Learning."](https://doi.org/10.1093/wber/lhw056) *World Bank Economic Review* 32 (3): 531–550. [Scholar](https://scholar.google.com/scholar_lookup?title=Retooling+Poverty+Targeting+Using+Out-of-Sample+Validation+and+Machine+Learning&doi=10.1093%2Fwber%2Flhw056)

[^mdsf2024]: Ministry of Social Development and Family (MDSF), Targeting Division. 2024. ["Orientaciones para el Cálculo de la Calificación Socioeconómica."](https://www.registrosocial.gob.cl/docs/Orientaciones_para_el_calculo_de_la_Calificacion_Socieconomica.pdf) June 2024. Based on Exempt Resolution 082 of November 15, 2023. Official technical document.

[^mdsf2026]: Ministry of Social Development and Family (MDSF), BIDAT. 2026. ["Registro Social de Hogares – Muestra diciembre 2025"](https://bidat.gob.cl/details/ficha/dataset/registro-social-de-hogares-muestra-diciembre-2025) (updated sample, official codebook, and methodological document) and ["Muestra junio 2026"](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/f78246ba-c9ae-42a7-b4c0-94c36b41738e). CC BY. Accessed December 26, 2026.

[^probst2019]: Probst, Philipp, Anne-Laure Boulesteix, and Bernd Bischl. 2019. ["Tunability: Importance of Hyperparameters of Machine Learning Algorithms."](http://jmlr.org/papers/v20/18-444.html) *Journal of Machine Learning Research* 20 (53): 1–32. [Scholar](https://scholar.google.com/scholar_lookup?title=Tunability%3A+Importance+of+Hyperparameters+of+Machine+Learning+Algorithms&author=Probst&publication_year=2019)

[^ribeiro2016]: Ribeiro, Marco Tulio, Sameer Singh, and Carlos Guestrin. 2016. ["\"Why Should I Trust You?\": Explaining the Predictions of Any Classifier."](https://doi.org/10.1145/2939672.2939778) In *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, 1135–1144. [Scholar](https://scholar.google.com/scholar_lookup?title=Why+Should+I+Trust+You%3F+Explaining+the+Predictions+of+Any+Classifier&doi=10.1145%2F2939672.2939778)

[^shahriari2016]: Shahriari, Bobak, Kevin Swersky, Ziyu Wang, Ryan P. Adams, and Nando de Freitas. 2016. ["Taking the Human Out of the Loop: A Review of Bayesian Optimization."](https://doi.org/10.1109/JPROC.2015.2494218) *Proceedings of the IEEE* 104 (1): 148–175. [Scholar](https://scholar.google.com/scholar_lookup?title=Taking+the+Human+Out+of+the+Loop%3A+A+Review+of+Bayesian+Optimization&doi=10.1109%2FJPROC.2015.2494218)

[^snoek2012]: Snoek, Jasper, Hugo Larochelle, and Ryan P. Adams. 2012. ["Practical Bayesian Optimization of Machine Learning Algorithms."](https://papers.nips.cc/paper_files/paper/2012/hash/05311655a15b75fab86956663e1819cd-Abstract.html) In *Advances in Neural Information Processing Systems 25*. [Scholar](https://scholar.google.com/scholar_lookup?title=Practical+Bayesian+Optimization+of+Machine+Learning+Algorithms&author=Snoek&publication_year=2012)

[^turner2021]: Turner, Ryan, David Eriksson, Michael McCourt, Juha Kiili, Eero Laaksonen, Zhen Xu, and Isabelle Guyon. 2021. ["Bayesian Optimization Is Superior to Random Search for Machine Learning Hyperparameter Tuning: Analysis of the Black-Box Optimization Challenge 2020."](https://proceedings.mlr.press/v133/turner21a.html) In *Proceedings of the NeurIPS 2020 Competition and Demonstration Track*, 3–26. PMLR 133. [Scholar](https://scholar.google.com/scholar_lookup?title=Bayesian+Optimization+Is+Superior+to+Random+Search+for+Machine+Learning+Hyperparameter+Tuning&author=Turner&publication_year=2021)
