{% include post-takeaway.html
  lang="en"
  gloss_hint=true
  lead="I put my own conviction to the test—that Bayesian optimisation tunes models more robustly than random search—using Chile's public Social Registry of Households (RSH) sample. In R I raced five strategies across 12,500 LightGBM fits, scored the winners on a held-out December split and a wave six months later, and opened the winning model with exact TreeSHAP and LIME. Switching from linear econometrics to gradient-boosted trees moves the ranking substantially (+0.031 to +0.033 Kendall's tau-b in December, roughly 13 to 17 fewer bracket-40 households omitted per 1,000 under fixed coverage), while Bayesian optimisation earns a tiny cross-validation edge (0.005 to 0.007 RMSE) that does not yield a consistent winner across all 10 seeds out of sample."
  c1="**The dataset and equation:** I introduce Chile's open BIDAT RSH sample (labour, schooling, care/dependency, and housing modules), lay out the proxy-means-test equation, and show why a single administrative flag outweighs tuning (+0.041 tau-b)."
  c2="**The race in R:** 5 strategies × 10 seeds × 50 trials × 5 folds (2,500 valid evaluations, 12,500 fits). Bayes placed 67.0% of its trials inside the good zone versus 18.3% without adaptation, yet the plateau is so wide every method lands there quickly."
  c3="**Out-of-sample verdict & glassbox:** across all 10 seeds, no pair involving Bayes separates out of sample (Wilcoxon p ≥ 0.10). Opening the winning model with TreeSHAP and LIME shows labour and human capital (48.9%) plus demographics and care (33.9%) drive the signal, while two real households illustrate why a PMT succeeds or excludes."
%}

Imagine cooking an expensive *cazuela* (broth) when you can afford only 50 trials of salt, heat, time, and spices. Testing every combination in a table (a **full factorial grid**) burns the budget before you start. Throwing darts at random (**random search**) covers ground fast but forgets what just failed. {% include gloss-term.html lang="en" term="Bayesian optimisation" def="A sequential search strategy that uses past trials to build a probabilistic map of expected error and uncertainty, then picks the next setting most likely to improve on the best found so far." example="After 10 trials, it estimates where the error looks lowest and where it is still blind before training trial 11." %} offers a tidier path: after each trial it updates a mental map of where the best result seems to live and where it is still guessing, then uses that map to pick the next attempt.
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

⟦RACE_CINEMA⟧

BODY CONTINUES
