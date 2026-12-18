---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Part IV annex: school cohorts, SIES verification through 2026, and support diagnostics"
description: "Calendars, denominators, sample-size ledger, Python/R/Julia cross-engine verification, event study, and DML/IPW support diagnostics."
permalink: /datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/anexo-metodologico/
ref: tesis-post4-anexo-metodologico
lang: en
author: clabra
author_profile: true
math: true
toc: true
toc_sticky: true
table_contract: explicit-v1
last_modified_at: 2026-12-12 13:35:00 -0300
published: true
f2_complete: true
publication_authorized: true
scientific_status: DESCRIPTIVE_ONLY
readiness: READY_FOR_PUBLICATION
---

<!-- SCIENTIFIC_STATUS: DESCRIPTIVE_ONLY; READINESS: READY_FOR_PUBLICATION; F2_COMPLETE: true; PUBLICATION_AUTHORIZED: true. -->
<!-- scientific-state: DESCRIPTIVE_ONLY -->
<!-- publication-readiness: READY_FOR_PUBLICATION -->

{% include thesis-series-nav.html current=4 %}

The [main article]({{ '/datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/' | relative_url }}) presents the three questions and conclusions in plain language. This annex documents the calendar, the D1 and D2 definitions, the sample-size ledger, exploratory verification of SIES 2007–2026, cross-engine verification across Python, R, and Julia, the within-school event study, and the algebraic support diagnostic for propensity-based estimators. The design compares school cohorts; it does not track the same individuals before and after or identify causal effects.

## Two cohorts and a common calendar

I call **G** the event calendar year and **g** the baseline secondary-school grade: first, second, or third year (ninth, tenth, or eleventh grade). I distinguish two exposure definitions used in the series: **D1** flags any strict loss of school provision in the registry, whereas **D2** retains only confirmed real closures after filtering out mergers, code changes, and reappearances via longitudinal reconstruction. The earlier cohort was enrolled in G−5; the later cohort in G−1. If **B** is the baseline year, the first year after expected school completion is B+5−g under regular progression:

| Cohort | Baseline year | First year after expected completion |
|---|---|---|
| Earlier | G−5 | G−g |
| Later | G−1 | G+4−g |
{: .table--compact .table--scroll}

For example, first-year secondary (ninth grade) in 2015 leads to fourth-year secondary in 2018 and to the first post-completion year in 2019; the access window spans 2019 and 2020. The label earlier cohort does not guarantee that its outcome strictly precedes G: with G = 2016 and first-year secondary at baseline in 2011, access falls in 2015–2016, persistence in 2015–2017, and qualification in 2015–2020. The expected calendar is not recalculated from each student's actual graduation, so it blends possible school delays with postsecondary decisions.

The primary repeated-cohort design covers events from 2009 through 2024 (and through 2025 in the one-year access early warning). The series starts in 2009 because the G−5 cohort requires school enrollment starting in 2004. The historical (2009–2015) and modern (2016–2024/2025) eras are kept separate because documentary sources change and because the 2016 boundary coincides with the launch of universal free tuition (*Gratuidad*), alongside the School Inclusion Law No. 20,845 and the COVID-19 pandemic (2020–2021) as structural shocks affecting attendance, composition, and SIES enrollment.

## What each outcome counts

The denominator is the eligible baseline school cohort, with valid identification and complete follow-up inside comparable cells; it is never restricted to entrants. Exact student counts are published only for pooled primary two-year access in each era (later cohort); school counts span both cohorts. All other contrasts omit person counts under combined privacy review.

| Outcome | Record required from the first year after expected completion |
|---|---|
| Observed access | At least one SIES undergraduate enrollment within two years. Does not verify a person's first-ever entry. |
| Destinations | Within those same two years: university only, professional institute or technical training center only, both types, or none recorded. An unknown type is treated as incomplete information. |
| Recorded persistence | Enrollment in at least two distinct years of a three-year window; not necessarily consecutive. |
| Observed qualification | At least one undergraduate award within six inclusive calendar years. |
{: .table--compact .table--scroll}

SIES stands for Chile's Higher Education Information Service (*Servicio de Información de Educación Superior*). The enrollment extract covers 2007–2026 and the awards extract covers 2007–2025. Modern follow-up supports pooled two-year access for 2016–2024 (with the 2025 cohort right-censored until SIES 2027), one-year early-warning access for 2016–2025, persistence for 2016–2023, and qualifications for 2016–2019. Nor do all years contribute the same grades: for persistence and qualifications, eleventh grade is the only grade contributing at their modern endpoints of 2023 and 2019; exclusions reflect incomplete follow-up or lack of an eligible comparator—tenth grade in 2023 has a complete window, but insufficient controls—and upper primary remains outside this installment. Incomplete follow-up, lack of comparators, and privacy suppression are distinct states, and none is replaced by zero.

## How the contrast and uncertainty are built

Main matching requires the same event year, region, administrative sector, rurality, education code, and baseline grade, with all four combinations present in each cell (event and control schools in both the earlier and later cohorts). Main controls record no D1 event in the 2005–2024 inventory; this selects surviving schools and may bias the comparison. Retaining same-municipality controls favors local support but allows possible student transfers into them.

Within each cell, I compute the between-cohort change at event schools and subtract the control change; cells are then pooled using later-cohort treated student counts as weights. Subtracting changes does not guarantee parallel trends in the absence of the event (Roth et al. 2023).

School-level multiplier resampling in the primary design uses 9,999 replications and delivers 97.5% intervals for access across the two eras, 98.75% for the destination family, and 95% for follow-up outcomes. Heterogeneity applies Holm (1979) within prespecified families. Comparing the statistical significance of two rows does not constitute a formal test that their effects differ (Gelman and Stern 2006). The two-way variance diagnostic (school and repeated student) keeps point estimates unchanged and yields variance ratios of 0.99861 to 1.00519 relative to school-level CR0 clustering across all 16 pooled outcomes, without resolving the fragility of few treated schools.

An invalid identifier excludes a person from the valid-identification estimand; a valid identifier with no SIES record reflects absence from the extract, not necessarily true absence of higher education. National linkage-capacity bounds run from −80.95 to +74.03 points in the historical era and −71.70 to +66.18 in the modern era: too wide to fix a direction on their own.

## Results and coverage for all eight primary outcomes

The table is expressed in percentage points (97.5% intervals for two-year access, 98.75% for destinations, and 95% for exact nominal year, persistence, and qualifications).

| Outcome | 2009–2015: contrast [interval] | 2016–2024: contrast [interval] |
|---|---:|---:|
| Observed enrollment within two years | −2.31 [−5.26; +0.29] | −2.43 [−5.67; +1.27] |
| Enrollment in the exact nominal year | −1.71 [−4.04; +0.17] | −2.10 [−5.56; +1.57] |
| University only within two years | −2.07 [−4.18; −0.23] | +0.83 [−2.59; +3.88] |
| IP/CFT only within two years | −0.31 [−2.97; +2.40] | −2.61 [−5.51; +1.00] |
| Both types within two years | +0.07 [−0.33; +0.43] | −0.64 [−1.93; +0.18] |
| No higher-education record within two years | +2.31 [−0.61; +5.58] | +2.43 [−1.68; +6.05] |
| Enrollment in at least two of three years | −3.13 [−5.30; −1.20] | −1.90 [−5.01; +1.31] |
| Undergraduate award within six years | −1.47 [−2.69; −0.28] | −2.28 [−5.56; +0.71] |
{: .table--compact .table--scroll}

In the modern column, persistence covers 2016–2023 and qualifications cover 2016–2019; for two-year access, 2023 and 2024 contribute only eleventh grade. The common-year variant retains only years with simultaneous support in first-, second-, and third-year secondary (2010–2015 and 2016–2022 for access; 2016–2021 for persistence; 2016–2017 for qualifications). *No record* is the arithmetic complement of two-year access, not an independent signal.

## Matched-design sensitivities and DR-DiD feasibility

| Prespecified comparison | Observed result | Limit |
|---|---|---|
| Stable school attributes, out-of-municipality controls, and three-grade years | All 16 pooled rows per variant are estimated; access retains a negative point estimate in both eras. | Population or comparator changes; sign agreement proves neither equivalence nor absence of interference. |
| Baseline age and gender standardization | All 16 pooled rows are estimated; modern access moves from −2.43 to −1.59 points. | Requires support across categories present among treated students; does not attribute the shift to an individual mechanism. |
| Fixed-effects diagnostic | All 16 pooled rows are estimated; historical access is −2.47 [95% CI: −4.85; −0.21] versus primary −2.31 [97.5% CI: −5.26; +0.29]. | Uses different weights, estimand, and confidence level; differing zero crossings do not prove a formal difference. |
| Controls with no observed D1 plus future D1, two horizons | All 16 pooled rows per horizon are estimated and access stays close to primary. | In 180 eligible rows combined (76 and 104), no future-D1 control contributed; similarity there does not test robustness. |
| Future-D1 controls only, two horizons | 15 of 16 pooled rows under the outcome horizon and 16 of 16 under school exposure; modern qualifications under the outcome horizon lose support. | Sample and comparator change; several modern outcomes have fewer than ten treated schools and weak school-level precision. |
| Two-way school-by-student variance | Point estimates match primary; school variance ratios are 0.99861–1.00519. | CR0 approximation neither resolves few treated clusters nor identifies effects. |
| Earlier cohorts A and strictly prior B | A keeps G−6/G−5 and G−7/G−6 even when windows reach G; B requires both to end before G. In modern access G−6/G−5: A −3.12 [−5.24; −0.68] and B −2.28 [−5.09; +0.70]. | B drops first-year secondary and recomputes support and weights; for qualifications, all 96 B rows (48 per variant) remain non-estimable due to temporal overlap, never zero. |
| Heterogeneity by grade, sector, rurality, and region | 800 prespecified pairs: 388 estimable and 412 unsupported or privacy-withheld; 34 have Holm p below 0.05. | Holm acts within outcome-by-era families (65 or 35 tests), not jointly across all 800; access and absence duplicate signals. |
{: .table--compact .table--scroll}

For modern persistence, late contrast A gives −2.41 [95% CI: −4.50; −0.07] in 2016–2024; with future-only controls under the outcome horizon it gives −10.02 [−19.51; −0.81] in 2016–2017 (four schools), and historical qualifications with that comparator yield +4.05 [−0.64; +8.80] in 2009–2014 (27 schools). For historical access with future-only controls, the point estimate shifts to +0.73 (school exposure) and +1.03 (outcome horizon), both crossing zero. The exhaustive inventory records 4,992 coverage statuses, 2,200 sensitivity statuses, 144 primary keys, and 800 heterogeneity pairs.

{% assign reset_figure = site.data.tesis_reset_figures["post4-sensitivity-comparison-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset/sensitivity" csv="post4-sensitivity-comparison-all.csv" %}

{% assign reset_figure = site.data.tesis_reset_figures["post4-sensitivity-comparison-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset/sensitivity" csv="post4-sensitivity-comparison-all.csv" %}

[Accessible comparison table]({{ '/assets/images/tesis-post4/scientific-reset/sensitivity/post4-sensitivity-comparison-table-en.html' | relative_url }})

<details class="post3-methods">
<summary>View all 22 comparison contrasts and their intervals</summary>
<div class="tabla-desliza" role="region" tabindex="0" aria-label="Comparison sensitivities. Person counts are omitted to protect privacy.">
{% include tesis-reset-tables/post4-sensitivity-comparison-table-en.html %}
</div>
</details>

In checks between earlier cohorts at the 2016–2024 cutoff, the historical G−6/G−5 counterpart lands at −0.35 [97.5% CI: −1.55; +0.82] and the earlier G−7/G−6 check yields −1.17 [−3.15; +1.13] in 2016–2024 (with wholly prior windows in that era; in the historical era the calendar limits support to 2010–2015 and 2011–2015):

{% assign reset_figure = site.data.tesis_reset_figures["post4-sensitivity-calendar-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset/sensitivity" csv="post4-sensitivity-calendar-all.csv" %}

{% assign reset_figure = site.data.tesis_reset_figures["post4-sensitivity-calendar-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset/sensitivity" csv="post4-sensitivity-calendar-all.csv" %}

[Accessible calendar table]({{ '/assets/images/tesis-post4/scientific-reset/sensitivity/post4-sensitivity-calendar-table-en.html' | relative_url }}) · [Accessible window matrix]({{ '/assets/images/tesis-post4/scientific-reset/sensitivity/post4-sensitivity-calendar-window-matrix-en.html' | relative_url }})

<div class="tabla-desliza" role="region" tabindex="0" aria-label="A/B calendar. Person counts are omitted to protect privacy.">
{% include tesis-reset-tables/post4-sensitivity-calendar-table-en.html %}
</div>

<details class="post3-methods">
<summary>View complete outcome windows by baseline grade</summary>
<div class="tabla-desliza" role="region" tabindex="0" aria-label="Window ends relative to event year G; G is not strictly before the event. B requires both generations to end before G, plus observed support.">
{% include tesis-reset-tables/post4-sensitivity-calendar-window-matrix-en.html %}
</div>
</details>

The feasibility check for the repeated-cross-section DR-DiD estimator of Sant’Anna and Zhao (2020) inspected 152 historical and 72 modern strata; 39 and 29 failed respectively due to separation or insufficient support, leaving all eight outcomes in each era non-estimable without dropping strata.

## Sample-size ledger and baseline balance (2016–2025)

Because window, covariate, and matching requirements vary across designs, the number of treated schools shifts with the specification. The table below reconciles all modern-era counts and explicitly distinguishes the two meanings of the number 29:

| Modern specification or universe | Treated (schools or school-cohorts) | Controls / total observations | Reason for sample difference |
|---|---:|---:|---|
| Confirmed closures in cohort G = 2025 (all levels) | 29 schools (D1 and D2) | — | National total across primary and secondary in 2025; not to be confused with the 29 eleventh-grade D2 school-cohorts in 2016–2024. |
| Exploratory eleventh-grade D2 panel (2016–2025) | 35 unique schools (36 school-cohorts, 25 municipalities) | 27,750 school-cohorts (total 27,786) | Full universe before requiring baseline grades and attendance. |
| Cross-sectional FE 1-year regression and DML diagnostic (2016–2025) | 35 D2 school-cohorts (34 unique schools) | 27,731 school-cohorts (total 27,766) | Excludes 20 school-cohorts lacking complete G−1 grades or attendance (1 treated and 19 controls); totals 1,096 treated students among 2,099,080. |
| Cross-sectional FE common sample 1 and 2 years (2016–2024) | 29 D2 school-cohorts (28 unique schools) | 24,816 school-cohorts (total 24,845) | Restricts to G ≤ 2024 (excludes the 6 D2 school-cohorts from 2025 censored at 2 years until SIES 2027). |
| Within-school DiD G vs. G−5 (1-year access, 2016–2025) | 32 D2 school-cohorts | 25,412 school-cohorts (total 25,444) | Requires observing the 1-year SIES rate lagged five years (G−5) in the same school. |
| Matched repeated cohorts 2-year access (primary 2016–2024) | 27 schools (both cohorts) | 806,153 later student-cohort obs. | Exact matching in six-variable cells for ninth, tenth, and eleventh grades with complete 2-year follow-up. |
| Matched repeated cohorts 1-year access (2016–2025 extension) | 33 schools (74 strata) | 1,302 control schools | Extends exact matching through G = 2025 under a 1-year window. |
| Future controls expanded through 2026 (2-year access) | 18 treated schools | 27 future controls | Restricts comparators to schools closing after the outcome window. |
| Pre-trends extended through G = 2025 (G−6/G−5 and G−7/G−6) | 38 and 37 treated schools | — | Comparisons between earlier cohorts with complete 2-year access support. |
{: .table--compact .table--scroll}

In the SIES 2007–2026 regression and support panel (22,239,550 student-year records), the 35 treated eleventh-grade D2 school-cohorts with complete covariates (34 unique schools) total 1,096 treated students (weighted prevalence 0.052% across 2,099,080); across that group, a gap of −5.45 percentage points corresponds to roughly 60 students. Due to enrollment inequality across treated schools, the effective number of clusters—computed as the Kish (1965) effective sample size weighted by treated enrollment, distinct from the $G^*$ statistic of Carter, Schnepel, and Steigerwald (2017)—is **19.53 schools**:

$$G_{\mathrm{eff}} = \frac{(\sum_s n_s)^2}{\sum_s n_s^2} = 19.53$$

Baseline balance in G−1 confirms severe pre-closure negative selection (cohort size, grades, and attendance are measured in G−1, inside the −37.5% pre-closure enrollment contraction documented in Part II, constituting an explicit limitation of potentially contaminated controls):

| Baseline covariate in G−1 (eleventh grade, 2016–2025) | Standardized mean difference (SMD, D2 vs. controls) |
|---|---:|
| Eleventh-grade cohort size (log n) | −1.12 (−1.1162) |
| Mean attendance in G−1 | −1.05 (−1.0489) |
| Grade-point average in G−1 (GPA) | −0.62 (−0.6153) |
| 1-year SIES access lagged 5 years (G−5) | −0.55 (−0.5456) |
| Mean age | +0.51 (+0.5138) |
| Academic-humanities track (HC) | −0.35 (−0.3513) |
| Female share | −0.35 (−0.3509) |
{: .table--compact .table--scroll}

In the unweighted exploratory diagnostic at the school-cohort level (0.13% raw prevalence), both logistic regression and gradient-boosted trees (HGB) place most treated units below 0.01: in unweighted logit the treated median is 0.00227 (p05 = 0.00029, p95 = 0.06474, maximum 0.16616) versus 0.00051 in controls (88.89% of treated below 0.01); in unweighted HGB the treated median is 0.00145 (maximum 0.21056) versus 0.00057 in controls (86.11% below 0.01).

## Extension with Official 2026 Enrollment and two-year standard

Incorporating the official 2026 school directory and enrollment alongside SIES 2026 confirms 29 closed schools in G = 2025 under D1 and D2 (with no flow exclusions) and 63 provisionally inactive schools in 2026 relative to the 2025 directory (46 code-3 closures, 12 code-2 recesses, and 5 in other states; 58 when cross-checked against active 2025 enrollment), which remain outside definitive classification pending full follow-up.

For G = 2025, standard two-year access remains right-censored until SIES 2027. The gain between year one and year two shows why the one-year window does not replace the two-year standard:

| Period (eleventh-grade students) | Total students | Year-1 SIES enrollment (%) | 2-year SIES enrollment (%) | Year-2 gain (pp) | Delayed entry among year-1 non-entrants (%) | Delayed share of 2-year entrants (%) |
|---|---:|---:|---:|---:|---:|---:|
| Historical era (2009–2015) | 1,599,602 | 45.31 | 64.62 | +19.31 | 35.31 | 29.88 |
| Modern era (2016–2024) | 1,989,970 | 49.75 | 71.19 | +21.44 | 42.67 | 30.12 |
{: .table--compact .table--scroll}

Main checks with records through 2026:

- **On-time 1-year access (matched repeated cohorts 2016–2025):** contrast of **−2.15 percentage points** (95% CI from −5.43 to +1.69; 33 treated schools, 1,302 controls, 74 strata). Strictly aligned with the combined privacy policy detailed at the end, arm rates are omitted here; moreover, this extension used 400 bootstrap replications (versus 9,999 in the primary design), limiting tail precision of the interval.
- **Control survival (2025–2026):** out of 3,153 modern comparison schools from 2016–2024, only **11 schools (0.35%)** experienced a confirmed 2025 closure or provisional 2026 inactivity (well below the 5% alert threshold). This bounds post-2024 contamination without removing survival bias accumulated between 2005 and 2024.
- **Future controls expanded through 2026:** modern two-year access gives +0.42 points (97.5% CI from −5.22 to +7.45; 18 treated schools and 27 future controls) and exact-year access gives +0.76 points (95% CI from −5.30 to +7.25; 23 treated and 28 future controls).
- **Pre-trends extended through G = 2025 (two-year access):** G−6 versus G−5 gives −0.55 points (97.5% CI from −2.63 to +1.62; 38 treated schools) and G−7 versus G−6 gives −0.89 points (97.5% CI from −2.35 to +0.96; 37 treated schools).

## Cross-engine verification (Python, R, and Julia) and horizon-versus-composition decomposition

To verify numerical and inferential stability without exporting microdata, I ran the cross-sectional eleventh-grade specifications across three independent engines: **Python 3.12** (pyfixest 0.70.1, wildboottest 0.3.2 with FWL Webb score-bootstrap fallback using 1,999 replications on primary models and 999 on destinations, and scikit-learn 1.10.0), **R 4.6.2** (fixest 0.14.2 with cohort-weighted covariance and 1,999-replication FWL Webb WCB), and **Julia 1.10.12** as a third independent engine (FixedEffectModels.jl with 4,999-replication restricted FWL Webb WCB). Even Webb's WCB loses performance when the number of treated clusters is very small (MacKinnon and Webb 2017, 2018).

The enrollment-weighted cross-sectional specification includes region-by-year and administrative-sector-by-track (academic-humanities or vocational-technical) fixed effects, plus G−1 covariates for mean age, female share, log cohort size, rurality, grade-point average, and mean attendance. The engines match identically to the fourth decimal place:

| Modern estimand (eleventh-grade D2, G−1 academic controls) | Python (pp) | R (pp) | Julia (pp) | CRV1 SE (pp) | Max diff (pp) | WCB p (Py / R / Jl) |
|---|---:|---:|---:|---:|---:|---|
| Standard 2-year SIES access · 2016–2024 (29 D2, school) | −2.7482 | −2.7482 | −2.7482 | 2.0455 | 0.0000 | 0.2115 / 0.2040 / 0.2184 |
| 1-year access · 2016–2024 common sample (29 D2, school) | −3.8827 | −3.8827 | — | 2.2026 | 0.0000 | 0.0885 / 0.1085 / — |
| 1-year access · 2016–2024 common sample (29 D2, municipality) | −3.8827 | −3.8827 | — | 2.2150 | 0.0000 | 0.1060 / 0.1105 / — |
| 1-year access early warning · 2016–2025 (35 D2, school) | −5.4516 | −5.4516 | −5.4516 | 2.2130 | 0.0000 | 0.0215 / 0.0265 / 0.0218 |
| 1-year access early warning · 2016–2025 (35 D2, municipality) | −5.4516 | −5.4516 | −5.4516 | 2.2127 | 0.0000 | 0.0270 / 0.0235 / 0.0282 |
{: .table--compact .table--scroll}

**Exact decomposition of the jump from −5.4516 to −2.7482 (+2.7034 pp).** Estimating 1-year access on the exact same common 2016–2024 sample of 29 D2 school-cohorts (28 unique schools, 24,845 observations) shifts the coefficient to **−3.8827 pp** (SE 2.2026; analytical 95% CI from −8.20 to +0.44; WCB p = 0.089–0.111) and crosses zero. Thus, **58% (+1.5689 pp)** of the total difference between −5.45 and −2.75 comes from the **composition of the six G = 2025 school-cohorts** (not reported separately under the privacy rule of fewer than ten treated schools), while the remaining **42% (+1.1345 pp)** reflects the **pure horizon effect** of moving from one to two years on the exact same 29 units.

Three complementary diagnostics bound this table:

1. **Sensitivity to covariates and unobserved confounders.** Omitting grades and attendance in 1-year access (base model) widens the gap from −5.45 to −8.57 points (SE = 2.28; WCB p = 0.002): observable academic covariates absorb over one-third of the base-model difference. The Cinelli and Hazlett (2020) robustness value at q = 1 is barely 4.30% in the 1-year 2016–2025 early warning (clustered by school; computed directly from t = −2.4634 and df = 3,143 from the model) and 3.11% in the common 2016–2024 sample.
2. **Pre-Gratuidad era (2009–2015).** The same 2-year access cross-sectional regression with academic controls yields −1.64 points (SE = 2.22; WCB p = 0.482; 81 treated school-cohorts).
3. **1-year destinations (2016–2025, 35 D2 school-cohorts, 3,144 school clusters).** The contrast at accredited institutions is −5.67 pp (SE = 2.20; 95% CI −9.98 to −1.35; WCB p = 0.012; Holm-adjusted p across the four destinations = 0.048), whereas all universities (−3.55 pp; WCB p = 0.151; Holm = 0.453), IP/CFT (−1.93 pp; WCB p = 0.238; Holm = 0.476), and CRUCH universities (−1.60 pp; WCB p = 0.328; Holm = 0.476) cross zero individually. Because universities (−3.55) plus IP/CFT (−1.93) sum to −5.48 pp—virtually the full total (−5.45 pp)—the signal at accredited institutions reflects their near-total coverage of the SIES system rather than concentration in a specific niche.

## Within-school contrasts and D2 event study (Sun and Abraham 2021)

Netting out each school's own level through G versus G−5 difference-in-differences (1-year access, 32 D2 school-cohorts, 2,994 school clusters) lowers the contrast to **−3.026 percentage points** (SE = 2.393; 95% CI from −7.72 to +1.67; WCB p = 0.218), while the G−5 level placebo yields **−1.563 points** (exact −1.5626; SE = 2.318; WCB p = 0.530; shown to three decimals to distinguish it from the −1.557 PLR diagnostic below).

In parallel, I estimated a within-school Sun and Abraham (2021) event study in R (fixest) on strict D2 closures (43,765 school-cohort observations), using **e** for event time relative to closure (reserving g for baseline grade) and anchoring at **e = −2** because the e = −1 cohort crosses the closure year:

| Relative time to closure (anchor e = −2) | Coefficient (pp) | Standard error (pp) | p-value |
|---|---:|---:|---:|
| e = −5 | +3.00 | 2.11 | 0.155 |
| e = −4 | −0.87 | 1.59 | 0.586 |
| e = −3 | +4.08 | 1.34 | 0.002 |
| e = −1 | −0.78 | 1.81 | 0.668 |
| e = 0 | −1.29 | 2.44 | 0.597 |
{: .table--compact .table--scroll}

The coefficient at e = 0 is **−1.29 percentage points** (95% CI from −6.08 to +3.49; p = 0.60), indistinguishable from zero. More importantly, the **pre-trend at e = −3 is statistically significant (+4.08 pp, p = 0.002)** and the **joint Wald test over pre-periods e = −5 to e = −3 rejects parallel trends** ($\chi^2(3) = 22.61$, p = 0.000049). In the plug-in relative-magnitude diagnostic inspired by Rambachan and Roth (2023), the maximum pre-period jump reaches 4.95 pp (plug-in) and 5.43 pp (+1 SE), with the Mbar = 0 interval already crossing zero (−6.08 to +3.49 pp). **Methodological caution:** this plug-in diagnostic does not substitute for full HonestDiD ARP/FLCI inference for Mbar > 0.

## DML / IPW support diagnostic and retirement of propensity-based estimators

I evaluated whether the modern 2016–2025 panel (27,766 school-cohort observations, 35 treated D2 school-cohorts, 34 unique schools, and 27,731 controls) satisfies positivity and weight stability for Double/Debiased Machine Learning (Chernozhukov et al. 2018) and IPW, using 5-fold school-clustered, enrollment-weighted cross-validation with two propensity learners: histogram gradient-boosted trees (HGB, max depth 3) and L2-regularized logistic regression (C = 1.0).

The positivity condition fails in **both tails** under both algorithms:

1. **Lower tail among treated units ($e(X) \to 0$, ATE weights = $1/e(X)$):** treated units with near-zero propensity push raw ATE inverse weights to 8,239.26 in HGB and 39,363.28 in Logit L2, compressing the Kish effective sample size of the 35 treated units down to 13.98 (HGB) and 1.74 (Logit).
2. **Upper tail among controls ($e(X) \to 1$, ATT weights = $e(X)/(1 - e(X))$):** quasi-separation in control cells pushes maximum propensity to 0.999946 in HGB (4 controls above 0.99 and 32 above 0.50) and 0.999893 in Logit L2 (2 controls above 0.99 and 17 above 0.50), driving raw ATT weights to 18,654.12 (HGB) and 9,320.62 (Logit). As a result, the Kish effective sample size of the ~27,700 controls collapses to **1.37** (HGB) and **1.34** (Logit) schools.

| Support metric (2016–2025, 27,766 obs., weighted prevalence 0.0522%) | HGB (max depth 3) | Logit L2 (C = 1.0) |
|---|---:|---:|
| Treated propensity — minimum | 0.000121 | 0.000025 |
| Treated propensity — median | 0.000510 | 0.002563 |
| Treated propensity — maximum | 0.243050 | 0.195314 |
| Max raw weight, treated ATE ($1/e$) | 8,239.26 | 39,363.28 |
| Kish effective sample size — treated ATE (schools) | 13.98 | 1.74 |
| Control propensity — median | 0.000291 | 0.000213 |
| Control propensity — maximum | 0.999946 | 0.999893 |
| Controls with propensity > 0.50 / > 0.99 | 32 / 4 | 17 / 2 |
| Max raw weight, control ATT ($e/(1-e)$) | 18,654.12 | 9,320.62 |
| Kish effective sample size — control ATT (schools) | 1.37 | 1.34 |
{: .table--compact .table--scroll}

**Reconciling propensity medians.** The HGB treated median (0.000510) is nearly five times lower than student-weighted Logit (0.002563) and unweighted exploratory Logit (0.00227) because shallow HGB trees (max depth 3) shrink leaf predictions of such a rare event toward the enrollment-weighted base rate (0.000522).

**Scope of retirement and Robinson's PLR diagnostic.** Given this collapse in both tails, propensity-weighting estimators (IPW/AIPW) and heterogeneity estimators (CATE/BLP/GATE) are retired with data through SIES 2026; neither overlap trimming (Crump et al. 2009) nor overlap weights (Li, Morgan, and Zaslavsky 2018) were applied here, as both would alter the target population in a panel with only 34 unique treated schools. In parallel, **weighted partially linear regression (Robinson's PLR)**—a DML estimator whose estimand weights by conditional treatment variance $\mathrm{Var}(D \mid X)$ and does not rely on IPW effective sample size—is computable as a diagnostic on the same sample and yields **−1.557 pp** (SE = 1.614; p = 0.335), a 71% reduction relative to the 1-year linear contrast (−5.452 pp) confirming strong sensitivity to functional form.

## Reproducibility and combined privacy

The protocol fixes decisions for an auditable reconstruction of previously studied administrative records; it is not an independent preregistration. Code, file hashes, coverage logs, execution receipts, and the consolidated multi-engine dossier are preserved. Convergence across Python, R, and Julia verifies computational consistency, without validating causal assumptions or complete source coverage.

Combined privacy review ruled out exporting full private aggregates. The public projection retains four rates and exact student counts only for pooled primary two-year access in both eras (plus aggregate coverage totals). For all other results it retains contrasts, intervals, statuses, and school counts while omitting arm rates, individual identifiers, private paths, and disaggregations with fewer than ten observations or treated schools (which is why the eleventh-grade G = 2025 cohort, with six D2 school-cohorts, is not reported in isolation). Earlier-edition figures remain archived and must not be mixed with this revision.

## References

- Carter, Andrew V., Kevin T. Schnepel, and Douglas G. Steigerwald. 2017. ["Asymptotic Behavior of a t-Test Robust to Cluster Heterogeneity."](https://doi.org/10.1162/REST_a_00639) *The Review of Economics and Statistics* 99 (4): 698–709. [Scholar](https://scholar.google.com/scholar_lookup?title=Asymptotic+Behavior+of+a+t-Test+Robust+to+Cluster+Heterogeneity&doi=10.1162%2FREST_a_00639)
- Chernozhukov, Victor, Denis Chetverikov, Mert Demirer, Esther Duflo, Christian Hansen, Whitney Newey, and James Robins. 2018. ["Double/Debiased Machine Learning for Treatment and Structural Parameters."](https://doi.org/10.1111/ectj.12097) *The Econometrics Journal* 21 (1): C1–C68. [Scholar](https://scholar.google.com/scholar_lookup?title=Double%2Fdebiased+machine+learning+for+treatment+and+structural+parameters&doi=10.1111%2Fectj.12097)
- Chilean Ministry of Education. n.d. "Student-level enrollment." Open Data Portal. <https://datosabiertos.mineduc.cl/matricula-por-estudiante-2/>. Local extracts and transformations for this revision are documented in its protocol; the portal does not itself certify those files.
- Cinelli, Carlos, and Chad Hazlett. 2020. ["Making Sense of Sensitivity: Extending Omitted Variable Bias."](https://doi.org/10.1111/rssb.12348) *Journal of the Royal Statistical Society: Series B (Statistical Methodology)* 82 (1): 39–67. [Scholar](https://scholar.google.com/scholar_lookup?title=Making+Sense+of+Sensitivity%3A+Extending+Omitted+Variable+Bias&doi=10.1111%2Frssb.12348)
- Crump, Richard K., V. Joseph Hotz, Guido W. Imbens, and Oscar A. Mitnik. 2009. ["Dealing with Limited Overlap in Estimation of Average Treatment Effects."](https://doi.org/10.1093/biomet/asn055) *Biometrika* 96 (1): 187–199. [Scholar](https://scholar.google.com/scholar_lookup?title=Dealing+with+limited+overlap+in+estimation+of+average+treatment+effects&doi=10.1093%2Fbiomet%2Fasn055)
- Gelman, Andrew, and Hal Stern. 2006. ["The Difference Between ‘Significant’ and ‘Not Significant’ is not Itself Statistically Significant."](https://doi.org/10.1198/000313006X152649) *The American Statistician* 60 (4): 328–331. [Scholar](https://scholar.google.com/scholar_lookup?title=The+Difference+Between+%E2%80%9CSignificant%E2%80%9D+and+%E2%80%9CNot+Significant%E2%80%9D+is+not+Itself+Statistically+Significant&doi=10.1198%2F000313006X152649)
- Higher Education Information Service (SIES). n.d. "Bases de datos de estudiantes matriculadas y matriculados en Educación Superior en Chile" and "Base de datos de estudiantes tituladas y titulados en Educación Superior en Chile". Mi Futuro, Chilean Ministry of Education. <https://www.mifuturo.cl/bases-de-datos-de-matriculados/>; <https://www.mifuturo.cl/bases-de-datos-titulados/>. Local enrollment and awards extracts used here are documented separately.
- Holm, Sture. 1979. "A Simple Sequentially Rejective Multiple Test Procedure." *Scandinavian Journal of Statistics* 6 (2): 65–70. <https://www.jstor.org/stable/4615733>.
- Kish, Leslie. 1965. [*Survey Sampling*](https://www.wiley.com/en-us/Survey+Sampling-p-9780471109495). New York: John Wiley & Sons.
- Li, Fan, Kari Lock Morgan, and Alan M. Zaslavsky. 2018. ["Balancing Covariates via Propensity Score Weighting."](https://arxiv.org/pdf/1404.1785) *Journal of the American Statistical Association* 113 (521): 390–400. [DOI](https://doi.org/10.1080/01621459.2016.1260466) · [Scholar](https://scholar.google.com/scholar_lookup?title=Balancing+Covariates+via+Propensity+Score+Weighting&doi=10.1080%2F01621459.2016.1260466)
- MacKinnon, James G., and Matthew D. Webb. 2017. ["Wild Bootstrap Inference for Wildly Different Cluster Sizes."](https://doi.org/10.1002/jae.2508) *Journal of Applied Econometrics* 32 (2): 233–254. [Scholar](https://scholar.google.com/scholar_lookup?title=Wild+Bootstrap+Inference+for+Wildly+Different+Cluster+Sizes&doi=10.1002%2Fjae.2508)
- MacKinnon, James G., and Matthew D. Webb. 2018. ["The Wild Bootstrap for Few (Treated) Clusters."](https://doi.org/10.1111/ectj.12107) *The Econometrics Journal* 21 (2): 114–135. [Scholar](https://scholar.google.com/scholar_lookup?title=The+wild+bootstrap+for+few+%28treated%29+clusters&doi=10.1111%2Fectj.12107)
- Rambachan, Ashesh, and Jonathan Roth. 2023. ["A More Credible Approach to Parallel Trends."](https://doi.org/10.1093/restud/rdad018) *The Review of Economic Studies* 90 (5): 2555–2591. [Scholar](https://scholar.google.com/scholar_lookup?title=A+More+Credible+Approach+to+Parallel+Trends&doi=10.1093%2Frestud%2Frdad018)
- Roth, Jonathan, Pedro H. C. Sant’Anna, Alyssa Bilinski, and John Poe. 2023. ["What’s Trending in Difference-in-Differences? A Synthesis of the Recent Econometrics Literature."](https://arxiv.org/pdf/2201.01194) *Journal of Econometrics* 235 (2): 2218–2244. [DOI](https://doi.org/10.1016/j.jeconom.2023.03.008) · [Scholar](https://scholar.google.com/scholar_lookup?title=What%E2%80%99s+trending+in+difference-in-differences%3F+A+synthesis+of+the+recent+econometrics+literature&doi=10.1016%2Fj.jeconom.2023.03.008)
- Sant’Anna, Pedro H. C., and Jun Zhao. 2020. ["Doubly Robust Difference-in-Differences Estimators."](https://doi.org/10.1016/j.jeconom.2020.06.003) *Journal of Econometrics* 219 (1): 101–122. Reference for the method evaluated for feasibility; its effect was not estimated here. [Scholar](https://scholar.google.com/scholar_lookup?title=Doubly+robust+difference-in-differences+estimators&doi=10.1016%2Fj.jeconom.2020.06.003)
- Sun, Liyang, and Sarah Abraham. 2021. ["Estimating Dynamic Treatment Effects in Event Studies with Heterogeneous Treatment Effects."](https://doi.org/10.1016/j.jeconom.2020.09.006) *Journal of Econometrics* 225 (2): 175–199. [Scholar](https://scholar.google.com/scholar_lookup?title=Estimating+dynamic+treatment+effects+in+event+studies+with+heterogeneous+treatment+effects&doi=10.1016%2Fj.jeconom.2020.09.006)
