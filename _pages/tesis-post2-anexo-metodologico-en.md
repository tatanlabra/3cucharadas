---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Part II annex: 2015–2026 EDA, computation check, and econometric notes"
description: "Methodological annex for Part II: harmonisation of the 21 Ñuble communes (346 balanced communes 2015–2026), cross-engine computation check in Python/R/Julia, staggered event study with t−2 and t−1 references, empirical Bayes, conditional logit of destinations, Fisher/WCB, and Synthetic DiD."
permalink: /datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/anexo-metodologico/
ref: tesis-post2-anexo-metodologico
lang: en
author: clabra
author_profile: true
math: true
toc: true
toc_sticky: true
table_contract: explicit-v1
last_modified_at: 2026-12-13 20:15:00 -0300
published: true
scientific_status: DESCRIPTIVE_ONLY
readiness: READY_FOR_PUBLICATION
---

{% include thesis-series-nav.html current=2 %}

The [main article]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/' | relative_url }}) synthesises the evidence on school turnover and its territorial limits in three spoonfuls. This annex documents the exploratory data audit (2015–2026 EDA), the cross-engine computation check in Python, R, and Julia, the full table of commune event-study horizons under *t*−2 and *t*−1 references, the plug-in relative magnitude diagnostic, the RCID v1 inferred closure rule, empirical Bayes shrinkage, the conditional logit of destinations, and the SLEP and SAE diagnostics. No estimate here identifies causal effects of school turnover.

## 1. Data-structure audit, time windows, and EDA (2015–2026)

Extending official school directories and student enrolment through **2026** (a 12-year panel, 2015–2026), the pre-estimation exploratory audit established five control foundations:

- **Key integrity:** zero duplicate school–year keys after consolidating the 2015–2026 directories and official student-level enrolment records.
- **Deterministic harmonisation of the Ñuble Region (21 communes):** when the Ñuble Region was created, the 21 communes coded 8401–8421 between 2015 and 2018 migrated to 16101–16305 from 2019 onward, fragmenting the commune panel into 367 codes (325 balanced and 42 half-panels). Through 1-to-1 linkage by official school identifier (RBD, *Rol Base de Datos*) between 2018 and 2019, all 21 communes were harmonised, yielding a **100% balanced panel of 346 communes across all 12 years** (4,152 commune-years).
- **2025–2026 breakdown without conflating denominators:** between 2025 and 2026, complete national enrolment declines by **74,816 students** (from 3,541,840 to 3,467,024; **74,762** in the active-directory panel). Independently, the **2025→2026** cohort confirms **29 closures** that meet both D1 and D2 (zero block absorptions filtered), whereas the preliminary 2026 directory cut records **63 provisional exits** of schools active in 2025 (46 with closure code 3, 12 with recess code 2, and 5 in other non-active states or absent; **58** when simultaneously requiring active 2025 student enrolment and presence in the 2026 directory), a separate group that can only be classified under D1/D2 in 2027. Over 2016–2025, **122 of the 346 communes** record at least one inferred D2 closure.
- **Pre-closure emptying in consistent units:** in the year prior to closure (*G*−1), schools closing under D2 display a standardised mean difference (SMD) of **−0.9763** in log enrolment relative to never-closed active schools. In the within-school study with establishment and year fixed effects relative to *t* = −4, enrolment at *t* = −1 stands at **−0.4695 on the log scale** accumulated over three years (exact: $$\exp(-0.4695) - 1 = -37.5\%$$, SE = 0.0465), of which **−0.3284 log** (exact: $$\exp(-0.3284) - 1 = -28.0\%$$, SE = 0.0484) occurs in the final active year alone (*t* = −2 to *t* = −1). In the series figures this is expressed on a log × 100 scale (−47.0 cumulative and −32.8 in the final year).
- **Map of time windows:** (a) base D1/D2 closures in 2016–2025 (plus confirmed 2025→2026 extension and preliminary 2026 cut); (b) balanced commune panel in 2015–2026; (c) operational openings in 2013–2025 (leaving 2024–2025 closures right-censored in the *t* to *t*+2 window); (d) individual transfers for the conditional logit in 2016–2024; (e) documented El Salvador case in 2004–2014 (prior to the main 2016–2025 window).

### RCID v1 rule and threshold sensitivity limit

The RCID v1 level D2 rule screens out block absorptions by requiring at least 10 students in the baseline cohort and 10 assigned the following year, ≥ 70% of transfers concentrated in a single receiving school stable in *t* and *t*+1, and a destination HHI ≥ 0.50 (5,000 on a 0–10,000 scale). As documented in Table A5 of [methodological annex I]({{ '/datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/anexo-metodologico/' | relative_url }}), when 70% converge on a single receiver, the HHI already reaches at least 0.49 ($$0.7^2$$), so the HHI ≥ 0.50 requirement acts as a confirmation filter in borderline cases. A full sensitivity grid over these thresholds (for example, 60/70/80% × 0.40/0.50/0.60) has not yet been run in this instalment, which is declared as an open limit for all D2 counts (296, 266, 122 communes, and 101 closures in the conditional logit).

## 2. Cross-engine computation check and commune event study (2015–2026)

On the balanced panel of **346 communes (2015–2026)**, commune enrolment (log enrolment) and active schools were tracked following the first commune-level D2 closure. The **cross-engine computation check** in `Python 3.12` (`pyfixest 0.70.1`), `R 4.6.2` (`fixest 0.14.2` and `didimputation 0.5.1`), and `Julia 1.10.12` (`FixedEffectModels.jl`) compares strictly the benchmark TWFE regressions and converges with a maximum difference **< 0.00005** in point estimates and clustered standard errors. Restricted six-point Webb *wild cluster bootstrap* (WCB) *p*-values were computed with seed 20261212 and *B* = 1,999 replications in Python and R, and *B* = 4,999 replications in Julia.

Modern staggered-adoption estimators in R—Sun and Abraham (2021), Borusyak, Jaravel, and Spiess (2024) imputation, and descriptive group-time DiD with never-treated controls and a 500-replication commune bootstrap—are compared in Table A1. By algebraic construction, Sun–Abraham with never-treated controls and descriptive group-time DiD yield **exactly the same point estimate (−0.0184)** at every horizon and in the aggregate under reference at *t*−1, differing only in their standard errors (analytical clustered vs. commune bootstrap).

{: .table-caption}
**Table A1.** Cross-engine computation check and staggered estimators on the commune panel (346 communes, 2015–2026)

| Estimator | Variable | Python | R | Julia | Uncertainty and diagnostic |
|---|---|---:|---:|---:|---|
| Diagnostic TWFE (baseline benchmark) | log(enrolment) | −0.0201 | −0.0201 | −0.0201 | SE = 0.0105; Webb WCB (seed 20261212): *p* = 0.046 (Py, *B*=1,999) / 0.054 (R, *B*=1,999) / 0.0524 (Jl, *B*=4,999). |
| Diagnostic TWFE (baseline benchmark) | Active schools | −2.581 | −2.581 | −2.581 | SE = 0.3124; Webb WCB *p* ≤ 0.0005 in all three engines (mechanical reflection of supply exit). |
| Sun and Abraham (2021, ref. *t*−1; 2016–2025 cohorts, 122 treated) | log(enrolment) | — | −0.0184 | — | Aggregate ATT: SE = 0.0102 (*p* = 0.072); *e* = 0..4 average = −0.0103 (*p* = 0.120). Wald pre *e* = −4..−2: *p* = 0.041. |
| Descriptive group-time DiD (ref. *t*−1, never-treated) | log(enrolment) | — | −0.0184 | — | Identical in point estimate by construction to Sun–Abraham ref. *t*−1; commune-bootstrap SE (*B*=500) = 0.0101; *e* = −2 of +0.0059. |
| Imputation DiD (Borusyak, Jaravel, and Spiess 2024) | log(enrolment) | — | −0.0200 | — | SE = 0.0108; 95% CI [−0.0411, +0.0012] (crosses zero). |
| Sun and Abraham (2021, ref. *t*−2; 2017–2025 cohorts, 83 treated) | log(enrolment) | — | −0.0313 | — | Aggregate ATT: SE = 0.0114 (*p* = 0.0064); *e* = 0..4 average = −0.0221 (*p* = 0.0165). Wald pre *e* = −4, −3: *p* = 0.744 (all ≤ −3: *p* = 0.647). |
{: .table--compact .table--scroll}

### Full commune event-study horizons (*e* = −4..+8)

Because panel A documents three years of pre-closure emptying, the primary specification with reference at *t*−2 excludes the 2016 cohort (39 communes whose *e* = −2 in 2014 is unobserved in the 2015–2026 panel) and aligns the anchor with part III. Table A2 publishes all horizons from *e* = −4 to *e* = +8 together with the number of identifying cohorts.

{: .table-caption}
**Table A2.** Sun–Abraham commune event-study horizons (log × 100 scale; 2015–2026)

| Horizon (*e*) | Ref. *t*−2: est. | Ref. *t*−2: SE | Ref. *t*−2: 95% CI | Cohorts (ref. *t*−2) | Ref. *t*−1: est. | Ref. *t*−1: SE | Ref. *t*−1: 95% CI | Cohorts (ref. *t*−1) |
|---:|---:|---:|---|---:|---:|---:|---|---:|
| −4 | +0.34 | 0.67 | [−0.97, +1.64] | 7 | +0.43 | 0.94 | [−1.42, +2.27] | 7 |
| −3 | −0.04 | 0.36 | [−0.74, +0.67] | 8 | +0.43 | 0.58 | [−0.71, +1.57] | 8 |
| −2 | 0.00 | 0.00 | Reference | 9 | +0.59 | 0.29 | [+0.02, +1.15] | 9 |
| −1 | −0.59 | 0.29 | [−1.15, −0.02] | 9 | 0.00 | 0.00 | Reference | 10 |
| 0 | −1.79 | 0.52 | [−2.81, −0.76] | 9 | −0.97 | 0.28 | [−1.53, −0.42] | 10 |
| +1 | −1.64 | 0.73 | [−3.07, −0.21] | 9 | −0.81 | 0.45 | [−1.69, +0.07] | 10 |
| +2 | −1.90 | 0.98 | [−3.83, +0.03] | 8 | −1.08 | 0.68 | [−2.41, +0.26] | 9 |
| +3 | −2.48 | 1.19 | [−4.81, −0.15] | 7 | −0.88 | 0.94 | [−2.73, +0.97] | 8 |
| +4 | −3.26 | 1.44 | [−6.07, −0.44] | 6 | −1.40 | 1.14 | [−3.64, +0.84] | 7 |
| +5 | −4.36 | 1.57 | [−7.45, −1.28] | 5 | −2.56 | 1.27 | [−5.05, −0.08] | 6 |
| +6 | −3.83 | 1.79 | [−7.35, −0.31] | 4 | −2.63 | 1.46 | [−5.50, +0.23] | 5 |
| +7 | −5.62 | 1.86 | [−9.26, −1.97] | 3 | −3.27 | 1.62 | [−6.44, −0.10] | 4 |
| +8 | −6.40 | 2.07 | [−10.45, −2.35] | 2 | −3.75 | 1.77 | [−7.22, −0.29] | 3 |
{: .table--compact .table--scroll}

### Plug-in relative magnitude diagnostic and conditional mechanical order of magnitude

To assess sensitivity to parallel-trends violations, a **plug-in relative magnitude diagnostic (inspired by Rambachan and Roth 2023)** was applied, noting explicitly that it **does not replace full HonestDiD ARP/FLCI inference** for $$\bar{M} > 0$$. The evaluated estimand is the **equal-weighted average of horizons *e* = 0..3** (distinct from the global ATT that incorporates long horizons with few cohorts):

- **Under reference *t*−1** (estimand *e* = 0..3 = −0.0093 log, SE = 0.0055): even at $$\bar{M} = 0$$ (exact parallel trends, the least demanding case), the interval is **[−0.0202, +0.0015]** and already crosses zero; at $$\bar{M} = 1$$ the plug-in interval widens to **[−0.0348, +0.0161]** (and [−0.0543, +0.0356] with a +1 SE bound).
- **Under reference *t*−2** (estimand *e* = 0..3 = −0.0195 log, SE = 0.0081): the interval excludes zero at $$\bar{M} = 0$$ ([−0.0355, −0.0036]), yet crosses zero at $$\bar{M} = 0.5$$ (plug-in [−0.0420, +0.0030]) and at $$\bar{M} = 1$$ (plug-in [−0.0485, +0.0095]; +1 SE [−0.0706, +0.0316]).

**Conditional mechanical order of magnitude:** combining a median of 23 students at *t*−2 (and 1 at *t*−1), 26.6% of transfers leaving the commune, and ~2.4 D2 closures per treated commune (296/122), expected direct mechanical loss is around ~15 students per commune (~0.15% in a 10,000-student commune or ~0.75% in a 2,000-student commune). This is not a strict upper bound, yet it illustrates why widening commune declines from −1.79% to −6.40% in the *t*−2 event study (when only 2 to 4 early cohorts remain) are difficult to reconcile with the isolated impact of the first closure and point instead to differential demographic decline and accumulated subsequent closures.

## 3. Empirical Bayes shrinkage to recover support (Morris 1983)

Requiring simultaneous exact matching across six variables (year, commune, segment, sector, rurality, and size band) discards **76 of 97 closures with SIMCE** and **38 of 46 with admissions** whenever no identical school exists in the same commune. Note that these 76 closures discarded by matching are distinct from the 76 closures with complete three-year SIMCE trajectories (11.1% of the 684 closures from active status).

To avoid that sample loss, exact blocking was relaxed to **region, year, segment, sector, and rurality** (dropping size band—precisely the variable with SMD = −0.9763—and using a national fallback by segment and sector when a regional cell lacks controls) and empirical Bayes shrinkage was applied (Morris 1983, heir to the James and Stein 1961 estimator): each closing school and each control are shrunk toward the precision-weighted mean of the comparison group using the median precision of controls as the shrinkage hyperparameter, and 95% intervals are obtained via percentile bootstrap over the recovered closures (4,999 replications, seed 20261106).

- **SIMCE (95 of 97 closures):** raw weighted gap **−0.0751 SD** versus shrunk gap **+0.0061 SD** (95% CI [−0.1467, +0.1715]; approximate MDE ~0.23 SD).
- **Admissions (44 of 46 closures):** raw weighted gap **−0.0987 SD** versus shrunk gap **−0.0420 SD** (95% CI [−0.1352, +0.0616]).

Two cautions are essential. First, **support is recovered by relaxing matching to the regional level (without size band); shrinkage only weights by precision**, placing greater weight on larger schools and explaining the sign flip in SIMCE. Second, standard percentile bootstrap intervals on shrunken estimators can understate shrinkage bias; a future methodological extension should employ robust empirical Bayes confidence intervals (EBCI, Armstrong, Kolesár, and Plagborg-Møller 2022) and explicitly control for school size.

## 4. Conditional logit of school relocation destinations (McFadden 1974)

Observing that a school opens within 10 km does not show where displaced pupils actually go. In the conditional discrete-choice model of McFadden (1974), each displaced student $$i$$ faces the choice set $$C_i$$ of active schools within 15 km and relocates to an alternative $$j \in C_i$$ according to geodesic distance, commune boundary, sector, SIMCE score, and size.

**Sample selection (266 → 101 closures):** out of the 266 clean D2 closures with observed *t*+1, the analytical sample simultaneously requires belonging to 2016–2024 cohorts with observed individual transfers at *t* = 0, having valid geographic coordinates and observed SIMCE scores at both the closing school and alternatives, and having at least two candidate schools within 15 km with at least one effective transfer within that radius. These conditions are met by **101 closures** and **9,093 individual transfers**.

Estimating by conditional maximum likelihood with standard errors clustered by closure event (101 clusters):
- Each additional kilometre reduces the relative odds of a destination by one-third ($$\hat{\beta}_{\text{dist}} = -0.4029$$ per km, SE = 0.0754, OR = 0.668, *z* = −5.34).
- Remaining in the same commune more than triples those odds ($$\hat{\beta} = +1.2229$$, SE = 0.2333, OR = 3.397, *z* = +5.24), and **73.4%** stay within their commune (median distance **1.83 km**; mean 2.89 km).
- Staying in the same administrative sector more than doubles them ($$\hat{\beta} = +0.7715$$, SE = 0.1618, OR = 2.163, *z* = +4.77), and larger schools draw more transfers ($$\hat{\beta} = +0.6751$$ per unit of log enrolment, SE = 0.0835, OR = 1.964, *z* = +8.08).
- Receiver SIMCE score shows no positive pull ($$\hat{\beta}_{\text{SIMCE}} = -0.2311$$, SE = 0.1355, OR = 0.794, *z* = −1.71, pointing slightly toward lower scores without 5% significance); the descriptive mean realised change is **−0.035 SD** (sample mean across transfers, with no formal interval reported in this note).

The conditional logit assumes independence of irrelevant alternatives (IIA), a questionable assumption among nearby receiving schools. Moreover, after SAE implementation, observed destinations combine family preferences, available vacancies, and the assignment algorithm, and the D2 sample excludes block absorptions by construction: it describes observed relocation patterns, not pure preferences.

## 5. SLEP and SAE diagnostics: Fisher permutation, *wild bootstrap*, and *Synthetic DiD*

When a policy rolls out across very few treated clusters—four treated regions out of fourteen in the early 2018 SAE entry—both asymptotic approximations and the *wild cluster bootstrap* lose reliability (MacKinnon and Webb 2017). The primary inference test is therefore **exact Fisher permutation** over all $$\binom{14}{4} = 1{,}001$$ possible assignments (*p* = 0.7133 for HHI; *p* = 0.6703 for log effective number of schools), while the six-point *wild cluster bootstrap* of Webb (2023) remains a secondary diagnostic (WCB CI [−0.0160, +0.0267] for HHI and [−0.0580, +0.0292] for effective schools). Under both approaches, uncertainty is wide and pre-treatment placebos fail under the alternative regional weighting.

For Local Public Education Services (SLEPs), none of the 25 territory-horizon combinations achieved pure convex synthetic support. Applying synthetic difference-in-differences (*Synthetic DiD*, Arkhangelsky et al. 2021) across those 25 combinations yielded a mean change of **−0.0004** in log public enrolment (with the 2.5 and 97.5 percentiles of the empirical distribution across the 25 combinations at **[−0.0526, +0.0966]**, not a formal confidence interval) and **+0.0041** in log active schools (2.5–97.5 percentiles **[−0.0289, +0.0431]**), with a centred pre-transfer fit error (RMSPE = 0.0140) that does not improve on synthetic control (0.0134). The [RBD coordinate audit]({{ '/datos/educacion/auditoria-coordenadas-rbd/' | relative_url }}) preserves the GeoJSON and manifest for the El Salvador territorial contrast.

---

## References

- Arkhangelsky, Dmitry, Susan Athey, David A. Hirshberg, Guido W. Imbens, and Stefan Wager. 2021. "[Synthetic Difference-in-Differences](https://doi.org/10.1257/aer.20190159)." *American Economic Review* 111 (12): 4088–4118.
- Armstrong, Timothy B., Michal Kolesár, and Mikkel Plagborg-Møller. 2022. "[Robust Empirical Bayes Confidence Intervals](https://doi.org/10.3982/ECTA18597)." *Econometrica* 90 (6): 2567–2602.
- Borusyak, Kirill, Xavier Jaravel, and Jann Spiess. 2024. "[Revisiting Event-Study Designs: Robust and Efficient Estimation](https://doi.org/10.1093/restud/rdae007)." *Review of Economic Studies* 91 (6): 3253–3285.
- James, William, and Charles Stein. 1961. "[Estimation with Quadratic Loss](https://projecteuclid.org/ebooks/berkeley-symposium-on-mathematical-statistics-and-probability/Proceedings-of-the-Fourth-Berkeley-Symposium-on-Mathematical-Statistics-and/chapter/Estimation-with-Quadratic-Loss/bsmsp/1200512173)." In *Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability*, vol. 1, 361–379. Berkeley: University of California Press.
- MacKinnon, James G., and Matthew D. Webb. 2017. "[Wild bootstrap inference for wildly different cluster sizes](https://doi.org/10.1002/jae.2508)." *Journal of Applied Econometrics* 32 (2): 233–254.
- McFadden, Daniel. 1974. "[Conditional logit analysis of qualitative choice behavior](https://eml.berkeley.edu/reprints/mcfadden/zarembka.pdf)." In *Frontiers in Econometrics*, edited by Paul Zarembka, 105–142. New York: Academic Press.
- Morris, Carl N. 1983. "[Parametric empirical Bayes inference: Theory and applications](https://doi.org/10.1080/01621459.1983.10477920)." *Journal of the American Statistical Association* 78 (381): 47–55.
- Rambachan, Ashesh, and Jonathan Roth. 2023. "[A More Credible Approach to Parallel Trends](https://doi.org/10.1093/restud/rdad018)." *Review of Economic Studies* 90 (5): 2555–2591.
- Sun, Liyang, and Sarah Abraham. 2021. "[Estimating dynamic treatment effects in event studies with heterogeneous treatment effects](https://doi.org/10.1016/j.jeconom.2020.09.006)." *Journal of Econometrics* 225 (2): 175–199.
- Webb, Matthew D. 2023. "[Reworking wild bootstrap-based inference for clustered errors](https://doi.org/10.1111/caje.12661)." *Canadian Journal of Economics* 56 (3): 839–858.
