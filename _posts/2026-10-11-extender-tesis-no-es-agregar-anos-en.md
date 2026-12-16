---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Extending my thesis in three spoonfuls (part II): what school turnover still cannot tell us"
subtitle: "How to separate actual closures from administrative noise (2015–2026), why the records do not support automatic market improvement, and what continuity planning requires."
date: 2026-10-11 10:00:00 -0300
last_modified_at: 2026-12-13 20:15:00 -0300
categories: [data, education, public-policy]
tags: [education, school-markets, school-closure, mineduc, administrative-data, replication, simce, admissions, slep, territory]
description: "A 2015–2026 extension of the thesis on school closures in Chile: an operational rule to separate actual closures from mergers, an empirical test of the creative-destruction narrative, and territorial limits for continuity planning."
excerpt: "Before debating whether school turnover improves education, we must measure what actually closed. The 2015–2026 records show prior emptying and scarce nearby substitution, with no empirical backing to assume the market self-corrects provision."
author: clabra
lang: en
ref: extender-tesis-no-es-agregar-anos
permalink: /datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/
header:
  teaser: /assets/images/heroes-v2/extender-tesis-no-es-agregar-anos/teaser-1280x720.webp
  og_image: /assets/images/heroes-v2/extender-tesis-no-es-agregar-anos/og-1200x630.webp
  og_image_alt: "Schools in different states and overlapping contours as a metaphor for closures and changes in education provision."
  overlay_image: /assets/images/heroes-v2/extender-tesis-no-es-agregar-anos/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/extender-tesis-no-es-agregar-anos/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser_mobile: /assets/images/heroes-v2/extender-tesis-no-es-agregar-anos/teaser-mobile-640x360.webp
visual_id: extender-tesis-no-es-agregar-anos
editorial_contract: societal-contribution-v1
table_contract: explicit-v1
math: true
toc: true
toc_sticky: true
comments: true
author_profile: true
distribution:
  social: true
  republish: []
ai_disclosure:
  level: some_ai
  components:
    text: assisted
    hero: generated
---

{% include thesis-series-nav.html current=2 %}

{% include thesis-takeaway.html
  lang="en"
  lead="Across **346 communes (2015–2026)**, we separate actual closures from administrative noise and test whether turnover upgrades supply. Schools empty out years ahead and nearby replacements are rare: **there is no empirical backing to assume the market self-corrects quality**."
  c1="**What actually closes:** out of 900 official closures, **296 net closures** remain without mergers (plus 29 in 2025→2026), against 55.7% fewer school-age children by 2050."
  c2="**No clear quality filter:** prior emptying dominates (−37.5% over three years), not SIMCE gaps or automatic gains."
  c3="**Narrow alternatives:** only **38 closures** have a compatible opening within 10 km; tracked transfers follow proximity (1.83 km), not higher scores."
  annex_url="/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/anexo-metodologico/"
  annex_label="Methodological annex II"
  viewer_url="#territorial-evidence-map"
  viewer_label="Interactive territorial viewer"
  gloss_hint=true
%}

[Part I]({{ '/datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/' | relative_url }}) audited the 1992–2012 records and left a concrete question open: when one school leaves the system and another enters, do opportunities to learn improve, or does only the administrative register change?
{: .text-justify}

This second instalment tackles that question with **two measurable objectives** on official records through 2026. First, **refining the rule that identifies actual school closures**, separating establishments that truly disappear from mergers, annexes, or identifier changes. Second, **testing the Schumpeterian “creative destruction” argument in Chile's school system**: checking whether the data support the claim that turnover pushes out lower-performing establishments and replaces them with better alternatives, or whether—absent that evidence—relying on market self-regulation leaves territories and students exposed without explicit continuity planning.
{: .text-justify}

<span id="claim-causal-boundary"></span>The epistemic boundary must be stated up front: **this analysis does not identify whether turnover improves or worsens educational outcomes.** That does not mean the effect is zero, nor that closures never follow pedagogical difficulties. In the SIMCE comparisons with sufficient support, the {% include gloss-term.html lang="en" term="minimum detectable effect (MDE)" def="The smallest true difference a specific design can reliably distinguish from chance, given its sample size." example="With 21 comparable closures in commune-exact matching, an MDE near 0.18 standard deviations can neither confirm nor rule out small test-score differences." %} sits between **0.18 and 0.23 standard deviations (SD)**: under those designs, differences smaller than ~0.2 SD cannot be detected, either positive or negative. Moreover, administrative directories track establishments by official identifier (RBD, *Rol Base de Datos*) and sector, not the performance or exit of each legal provider (*sostenedor*). What the data do allow us to test—rigorously—is whether the promise of automatic improvement has empirical support in the available record (full econometric derivations and the map of time windows live in [methodological annex II]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/anexo-metodologico/' | relative_url }})).
{: .text-justify}

## Spoonful 1: what actually closes and why the raw register misleads

### Filtering administrative noise: from 900 official closures to 296 net closures

Before asking whether turnover improves education, a prior problem must be solved: in the Ministry of Education directory, an exit does not always mean a school disappeared. An establishment may enter recess, merge with another, change its RBD, lose a site, or stop serving a grade level while continuing to operate. An official closure is therefore defined strictly as a transition from a non-closed status into code 3 (recess is not closure; disappearance without a code remains an exit of unknown cause), followed by an {% include gloss-term.html lang="en" term="inferred closure rule (D1 and D2)" def="A filter that separates actual school closures from administrative changes (D1) and excludes mergers or block absorptions where nearly all students transfer to the same receiving school (D2)." example="If a school changes its official code or transfers 80% of its students to one neighbouring school, the rule classifies it as continuity or absorption rather than a net closure." %}.
{: .text-justify}

<span id="claim-event-count"></span>**Result.** Between 2016 and 2025 the directory records **900 official closures**: 684 from active status, 215 from recess, and one from authorisation without enrolment. Of the 684 previously active schools, half (346) had students and **338 already recorded zero enrolment**. After cleaning identity and provision, **330 strict closures** of the establishment in the level it served remain (level D1); the other 16 are site or annex closures, administrative consolidations, RBD replacements, or unresolved cases (four further same-site replacement candidates are set aside in the spatial exercise).
{: .text-justify}

Adding student-flow tracking through the Data-Inferred School Closure Rule (RCID v1, Spanish acronym, level D2)—which excludes block absorptions where at least 70% of displaced pupils move to a single stable receiving school with a destination Herfindahl–Hirschman index (HHI) ≥ 0.50—removes 34 absorptions, leaving **296 closures under conservative D2** and **266 clean closures** with a complete observed *t*+1 horizon. *Open limit:* a full sensitivity grid over those D2 thresholds (for example, 60/70/80% × 0.40/0.50/0.60) has not yet been run in this instalment, so all D2 counts remain conditional on this operational definition (see [methodological annex II]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/anexo-metodologico/' | relative_url }})).
{: .text-justify}

Extending observation through **2026** requires keeping three separate magnitudes distinct:
{: .text-justify}

- **National demographic contraction:** complete enrolment falls by **74,816 students** between 2025 and 2026 (from 3,541,840 to 3,467,024; 74,762 in active-directory schools), an order of magnitude far larger than the direct weight of closures.
- **Confirmed 2025→2026 cohort:** **29 closures** are confirmed as meeting both D1 and D2 (zero block absorptions filtered in that cohort).
- **Preliminary 2026 cut (pending 2027):** the 2026 directory records **63 provisional exits** of schools active in 2025 (46 with closure code 3, 12 with recess code 2, and 5 in other states or absent; 58 with active 2025 enrolment and a 2026 directory record), a group that can only be classified under D1/D2 once 2027 follow-up exists.

### Local school supply is not interchangeable and demography narrows the margin

A nursery does not substitute for a primary school or a secondary school. Each local market is therefore defined by **commune and exact education segment** (early childhood education separated by sublevel, primary, and secondary), an operational boundary that does not assume families choose only within their commune (Quintero-Fragozo, Cortés, and Sarrias 2023[^quinterofragozo2023]).
{: .text-justify}

<span id="claim-demography"></span>The demographic backdrop makes this precision urgent. According to the national [INE projection based on the 2024 Census](https://www.ine.gob.cl/estadisticas-por-tema/demografia-y-poblacion/estimaciones-y-proyecciones-de-poblacion) (estimated through 2024 and projected from 2025 as of June 30 each year), the population aged 6 to 17 falls from **3,081,791 in 2025** to **1,366,155 in 2050**: 55.7% fewer. The figure describes population and does not dictate automatic closures, but it narrows the margin to improvise capacity, transport, and continuity across territories. In parallel, Local Public Education Services (SLEPs, regulated by [Law No. 21,040](https://www.bcn.cl/leychile/navegar?idNorma=1111237) and their [transfer schedule](https://dep.gob.cl/calendario-de-traspaso/)) administer only the public establishments transferred to their network: a transfer is not a closure, nor can earlier events be attributed to them.
{: .text-justify}

With net closures cleaned by segment, the next step is testing the core claim of creative destruction: **do lower-performing schools leave and better alternatives arrive?**
{: .text-justify}

## Spoonful 2: the Schumpeterian narrative finds no backing in test scores; pre-closure emptying dominates

### Schools empty out years before closing; a clean quality filter does not appear

<span id="claim-enrolment-path"></span>The one unmistakable empirical signal before closure is steep enrolment loss, not a clean test-score drop. Among the 684 closures from active status, 665 have three complete prior years and **their medians fall 28 → 23 → 1 student**. In the 2015–2026 panel of D2 schools, log enrolment in the year before closure is already nearly one standard deviation below active schools (SMD = −0.976). Within each closing school, relative to four years earlier (*t*−4), enrolment at *t*−1 accumulates a drop of **−0.47 log (−37.5% over three years)**, with **−0.33 log (−28.0%)** concentrated in the final active year alone (*t*−2 to *t*−1). This trajectory documents prior emptying—consistent with falling births, migration, pedagogical difficulties, or anticipation of closure—without identifying which mechanism triggers it.
{: .text-justify}

<span id="claim-outcomes"></span>When we test whether closing establishments performed worse than comparable peers, statistical support collapses. Out of 330 strict D1 closures, only 97 have SIMCE and 46 have admissions data; requiring commune-exact matching across six variables leaves barely **21 and 8**, respectively: 21 closures in SIMCE (+0.029 SD; 95% CI [−0.095, +0.158], MDE ≈ 0.18 SD) and 8 in admissions (below the retrospective minimum of ten cases, hence not estimable), discarding 76 of 97 in SIMCE and 38 of 46 in admissions. Relaxing matching to the regional level—dropping size band, the most imbalanced variable—and applying {% include gloss-term.html lang="en" term="empirical Bayes" def="A statistical technique that pulls noisy estimates from small groups toward the overall average, giving greater weight to more precisely measured cases." example="A tiny school with sharp score swings is pulled toward the regional mean, while a large school keeps its own gap nearly intact." %} shrinkage (Morris 1983[^morris1983]) recovers **95 of 97 closures in SIMCE** and **44 of 46 in admissions**. Even then, support is gained by relaxing size comparability, shrinkage flips the unshrunken sign in SIMCE (−0.0751 SD raw versus +0.0061 SD shrunk), and both intervals still cross zero (MDE ≈ 0.23 SD in SIMCE).
{: .text-justify}

{: .table-caption}
**Table 1.** Pre-closure signals and score comparisons: support, result, and limit (2016–2025)

| Signal | Support | Result | Limit |
|---|---:|---:|---|
| Enrolment before closure | 665 closures | Medians 28 → 23 → 1 | Describes prior emptying; does not identify its cause. |
| SIMCE before closure | 76 closures | Medians −0.232 → −0.235 → −0.083 SD | 11.1% coverage of the 684 closures from active status; the final jump in tiny cohorts reflects composition noise. |
| IVE-SINAE before closure | 188 closures | Medians 0.882 → 0.910 → 0.946 | Aggregate school composition, not individual vulnerability. |
| SIMCE among comparable schools (commune-exact match) | 21 closures | +0.029 SD; 95% CI [−0.095, +0.158] | The interval includes both signs (MDE ≈ 0.18 SD); discards 76 of 97 closures with SIMCE. |
| Admissions among test takers (commune-exact match) | 8 closures | −0.001 SD; interval not estimable | Below the retrospective minimum of ten closures. |
| SIMCE on extended support (regional match + empirical Bayes) | 95 of 97 closures | Raw −0.0751 SD; shrunk +0.0061 SD; 95% CI [−0.1467, +0.1715] | Recovers 97.9% by dropping size band; the sign flips from weighting and the interval crosses zero (MDE ≈ 0.23 SD). |
| Admissions on extended support (regional match + empirical Bayes) | 44 of 46 closures | Raw −0.0987 SD; shrunk −0.0420 SD; 95% CI [−0.1352, +0.0616] | Recovers 95.7% of support; the interval crosses zero. |
{: .table--compact .table--scroll}

Two denominators in Table 1 must not be conflated: the **76 closures** in the SIMCE trajectory have three prior measurements (11.1% of the 684 closures from active status), whereas the **76 discarded** in commune matching come from the 97 strict D1 closures with at least one SIMCE observation. The apparent uptick in median SIMCE from −0.235 to −0.083 SD in the final year is consistent with composition noise in tiny cohorts, not sudden pedagogical improvement. Moreover, “not estimable” does not mean zero or a tie: it means publishing an interval would require pretending the data contain information they do not. The minimum of ten is a retrospective rule fixed so thresholds are not adapted to observed signs. When screening student flows under D2, commune-exact support moves to 17 closures in SIMCE (+0.017 SD, crossing zero) and 5 in admissions (−0.057 SD, below the minimum). Comparing extremes without a credible counterfactual confuses improvement with regression to the mean (Chay, McEwan, and Urquiola 2005[^chay2005]), and stratification alters averages without raising learning (Hsieh and Urquiola 2006[^hsieh2006]). Nor are the −4.3% from part I and the recent +0.029 comparable: period, unit, and estimand all change.
{: .text-justify}

<span id="claim-new-schools"></span>The other half of the Schumpeterian hypothesis—that better schools enter—finds no conclusive evidence either: new schools leave barely 4/6/8 comparable cases in SIMCE and 1/1/2 in admissions, all below ten, so entrant performance is **not estimable under the adopted criterion**. <span id="claim-decomposition"></span>And in each market's accounting, turnover's aggregate contribution is −0.000105 SD in SIMCE (95% CI [−0.000346, +0.000103], crossing zero) and +0.000113 SD in admissions ([+0.000027, +0.000213]): the latter excludes zero statistically, yet is economically negligible and bounded by construction by the tiny size of exiting schools. These are accounting identities that **provide no causal evidence on the creative-destruction hypothesis**.
{: .text-justify}

### Why the 2015–2026 commune panel reflects territorial decline rather than an isolated closure effect

Zooming out to the balanced panel of **346 communes over 2015–2026** (harmonising the 21 Ñuble communes; 122 communes with at least one D2 closure), benchmark regressions cross-checked in Python, R, and Julia and the {% include gloss-term.html lang="en" term="staggered event study (Sun–Abraham)" def="A method that compares units experiencing an event in different years against never-affected units, weighting by cohort to avoid bias when effects evolve over time." example="It tracks commune enrolment before and after each commune's first closure without conflating 2017 cohorts with 2024 cohorts." %} (Sun and Abraham 2021[^sunabraham2021]; alongside Borusyak, Jaravel, and Spiess 2024[^borusyak2024] imputation and Rambachan and Roth 2023[^rambachan2023] sensitivity bounds in [methodological annex II]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/anexo-metodologico/' | relative_url }})) converge on one clear diagnosis: **communes experiencing closures are already losing enrolment, and the aggregate design does not isolate a causal effect of closure**.
{: .text-justify}

Under reference at *t*−1, the aggregate average crosses zero (−0.0184 log, *p* = 0.072), yet carries a significant pre-trend at *e* = −2 (+0.59%, *p* = 0.042) contradicting the no-anticipation assumption refuted by panel A of Figure 1. Moving the anchor to *t*−2 (83 treated communes in 2017–2025, aligned with part III) flattens earlier pre-trends (Wald *p* = 0.74), yet reveals a widening downward slope from −0.59% at *e* = −1 to −6.40% at *e* = +8 (driven at the end by barely 2 to 4 early cohorts) that again crosses zero once moderate parallel-trends deviations are allowed.
{: .text-justify}

A **conditional mechanical order of magnitude** shows why that commune-level drop cannot be read as an isolated closure impact: combining a median of 23 students two years before closure (and 1 in the final year), 26.6% of transfers leaving the commune, and an average of ~2.4 D2 closures per treated commune (296/122), expected direct loss is around **~15 students per commune** (~0.15% in a 10,000-student commune or ~0.75% in a 2,000-student commune). Commune-level declines of −1.8% to −6.4% are difficult to reconcile with the mechanical effect of a closure and point instead to differential demographic decline and accumulated subsequent closures.
{: .text-justify}

<figure class="post3-figure data-visualization" id="fig-p2-preclosure-and-staggered-2026">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-en-light-desktop.svg' | relative_url }}" data-light-href="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-en-light-desktop.svg' | relative_url }}" data-dark-href="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-en-dark-desktop.svg' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" srcset="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-en-light-mobile.svg' | relative_url }}" data-light-srcset="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-en-light-mobile.svg' | relative_url }}" data-dark-srcset="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-en-dark-mobile.svg' | relative_url }}">
      <img class="post3-theme-image" src="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-en-light-desktop.svg' | relative_url }}" data-light-src="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-en-light-desktop.svg' | relative_url }}" data-dark-src="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-en-dark-desktop.svg' | relative_url }}" alt="Two-panel 2015–2026 figure on a log times 100 scale: left panel shows pre-closure emptying in D2 schools (−47.0 cumulative from t = −4 to t = −1, equivalent to −37.5%; −32.8 or −28.0% in the final year alone); right panel shows the staggered event study of commune enrolment from e = −4 to e = +8 under Sun–Abraham with reference at t−2 (2017–2025 cohorts) and at t−1 (2016–2025 cohorts)." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figure 1.</strong> Pre-closure emptying in D2 schools (log × 100: −47.0 cumulative over three years, −37.5%; −32.8 in the final year, −28.0%) and staggered commune dynamics 2015–2026 (346 communes, horizons <em>e</em> = −4..+8; at <em>e</em> = +8, 2 cohorts remain in ref. <em>t</em>−2 and 3 in ref. <em>t</em>−1). With reference at <em>t</em>−1, the aggregate crosses zero (−0.0184), yet <em>e</em> = 0 (−0.97%, SE 0.28) follows a pre-trend at <em>e</em> = −2 (+0.59%, <em>p</em> = 0.042). With a clean reference at <em>t</em>−2 (83 communes, 2017–2025), pre-trends flatten (Wald <em>p</em> = 0.74), yet the subsequent contraction (−1.79% to −6.40%) far exceeds the conditional mechanical order of magnitude of a closure.
    <span class="figure-source">Source: author's calculations from MINEDUC Official School Directory and Enrolment 2015–2026 (cross-engine computation check in Python, R, and Julia).</span>
    <span class="figure-data"><a href="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026.csv' | relative_url }}">Data table (CSV)</a> · <a href="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-en-light-desktop.png' | relative_url }}">Light PNG</a> · <a href="{{ '/assets/images/tesis-series-2026/fig-p2-preclosure-and-staggered-2026-en-dark-desktop.png' | relative_url }}">Dark PNG</a></span>
  </figcaption>
</figure>

If aggregate score comparisons and commune panels offer no backing for automatic quality upgrading, the remaining step is looking down at the map: **what real alternatives did families and displaced students find in their territory?**
{: .text-justify}

## Spoonful 3: scarce nearby substitution and relocation by proximity, not by score

### Nearby territorial substitution is the exception, not the rule

To measure whether a compatible alternative actually appears where a school closes, strict closures are matched against operational openings (following at least two prior years without activity over 2013–2025) within 10 km and between *t* and *t*+2, using the closure location at *t*−1 and the first valid official coordinate between the entry year and 2025. Because entries are observed through 2025, 2024 and 2025 closures are right-censored in their *t*+2 window, making the count below a lower bound for the most recent cohorts.
{: .text-justify}

<span id="claim-territorial"></span>**Result.** Out of 330 strict closures (320 with valid coordinates) and 414 openings (389 with an eligible coordinate), after excluding possible administrative replacements, different segments, and nine unstable trajectories, barely **38 closures remain linked by proximity to 29 unique openings**. Even where a nearby opening exists, proximity sizes the phenomenon without proving vacancies or effective access.
{: .text-justify}

<span id="claim-el-salvador"></span>To illustrate these spatial limits concretely, I included El Salvador because I grew up there (a biographical choice, not a representative case, and prior to the 2016–2025 window). School No. 14 (RBD 391) closed at the end of 2013 and merged with School No. 1 (RBD 390): directories locate the former at 500 Diego Portales and [institutional regulations](https://fees.cl/wp-content/uploads/2019/12/Reglamento-de-convivencia-2019-2020.pdf) locate the latter at 1510 Diego Portales, while the [BCN](https://www.bcn.cl/laborparlamentaria/documento?id=636175) documents the transfer of grades 1 to 6. Combined enrolment fell from 1,399 in 2004 to 977 in 2013 (−30.2%), and in 2014 School No. 1 jumped from 432 to 738 students. Demographic contraction is plausible, but it does not by itself prove the administrative motive.
{: .text-justify}

<div id="territorial-evidence-map"></div>
{% include thesis-extension-stylized-evidence.html %}

The viewer contrasts the official MINEDUC coordinate with a historical OpenStreetMap candidate; the line represents the documented merger, not each student's route. The [coordinate audit]({{ '/datos/educacion/auditoria-coordenadas-rbd/' | relative_url }}) preserves the full GeoJSON.
{: .text-justify}

### Where displaced students relocated: proximity and same sector, with no SIMCE jump

The closure literature reports heterogeneous findings depending on unit and design: Grau, Hojman, and Mizala (2018[^grau2018]) estimate increases in dropout and grade retention after Chilean closures; Elacqua and colleagues (2012[^elacqua2012]) warn of scarce quality alternatives; Paredes and Fresard (2018[^paredes2018]) observe moves toward higher-performing schools; and Iocco (2024[^iocco2024]) and Taghizadeh (2020[^taghizadeh2020]) find average effects near zero.
{: .text-justify}

**Result in the observable transfer sample.** Tracking **9,093 individual transfers** from **101 clean D2 closures** (the subset of the 266 closures in 2016–2024 cohorts with valid coordinates, observed SIMCE, and at least two active alternatives within 15 km) through a {% include gloss-term.html lang="en" term="conditional logit" def="A discrete-choice model that estimates which attributes of the available alternatives are associated with each student's observed destination." example="It compares the receiving school actually attended against all other open schools within 15 km by distance, commune, sector, size, and test score." %} (McFadden 1974[^mcfadden1974], specified in [methodological annex II]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/anexo-metodologico/' | relative_url }})) reveals a clear pattern within that subset: median relocation distance is **1.83 km** (mean 2.89 km), **73.4% remain in the same commune**, and relocation **concentrates in** schools of the same sector and larger enrolment, **without systematic migration toward higher SIMCE** (negative coefficient not significant at 5%, *z* = −1.71; mean realised descriptive change of −0.035 SD, with no formal interval). In short, across measurable transfers, relocation tracks geography, sector, and available capacity rather than a move to higher-scoring schools.
{: .text-justify}

### Why the SLEP and SAE schedules do not provide a causal shortcut here either

If spontaneous turnover does not back automatic improvement, a natural follow-up is whether recent institutional reforms—the staggered transfer to SLEPs and the rollout of the School Admission System (SAE)—identify effects on enrolment, supply, or concentration. <span id="claim-slep-sae"></span>Their staggered calendars look like ready-made natural experiments, yet in these data neither clears minimum identification tests.
{: .text-justify}

{: .table-caption}
**Table 2.** Identification diagnostics for SLEP and SAE: hypothesis, result, and failed test

| Analysis | Hypothesis tested | Observed result | Failed test |
|---|---|---|---|
| SLEP | Transfer changes enrolment or provision relative to territories with comparable pre-transfer trajectories. | None of the 25 territory-horizon combinations had an admissible synthetic comparison; under synthetic difference-in-differences the mean change is −0.0004 (2.5–97.5 percentiles across the 25 combinations: [−0.0526, +0.0966]) in log public enrolment and +0.0041 [−0.0289, +0.0431] in log active schools. The baseline diagnostic showed no predictive ability distinguishable from chance: cross-validated AUC 0.5341, permutation *p* = 0.2195. | Pure synthetic support is absent; failure to detect observed selection does not make the schedule random, and proximity across networks permits interference. |
| SAE | Entry in 2018 changes concentration in grades 1 and 7 relative to deferred grades across four treated and ten control regions. | Equal commune-grade weighting: HHI +0.0035 [−0.0104, +0.0174]; log effective number −0.0042 [−0.0265, +0.0181]. Equal historical-region weighting: primary exact Fisher permutation test (1,001 assignments) *p* = 0.7133 for HHI (+0.0053) and *p* = 0.6703 for log effective number (−0.0142); as a secondary diagnostic, WCB CI [−0.0160, +0.0267] and [−0.0580, +0.0292]. | Only four regions are treated (making WCB unreliable; MacKinnon and Webb 2017[^mackinnonwebb2017]), and prior placebos fail under the alternative regional weighting. |
{: .table--compact .table--scroll}

These results do not allow me to conclude that SLEPs and SAE had no effects (see also the Evaluation Council's [*2025 Annual Report*, pp. 35–36](https://educacionpublica.gob.cl/wp-content/uploads/2026/03/Informe-Anual-2025-Consejo-Evaluador-del-Sistema-de-Educacion-Publica.pdf#page=35), the {% include gloss-term.html lang="en" term="synthetic difference-in-differences (Synthetic DiD)" def="A method that combines unit weights and pre-policy time weights to build a closer comparison territory before a policy change." example="For SLEPs, it combines not-yet-transferred territories to mimic prior public-enrolment trajectories before comparing subsequent paths." %} estimator of Arkhangelsky et al. 2021[^arkhangelsky2021], and the *wild cluster bootstrap* of Webb 2023[^webb2023] in the annex). With only four treated regions in SAE—where exact Fisher permutation takes precedence over WCB—and no convex support in SLEPs, these findings diagnose the designs; they are not impacts.
{: .text-justify}

## What public policy can use

<span id="claim-policy-use"></span>The evidence here does not prove one management model superior to another, yet it removes a comfortable assumption: **expecting school turnover to self-correct provision lacks empirical backing** when schools empty out years in advance, nearby replacements are scarce (38 of 330), observed transfers favour proximity without test-score gains, and the projected school-age population will shrink by 55.7% by 2050. Facing those observable risks, planning capacity and territorial continuity is a prudential requirement, not an already-proven causal remedy. This analysis therefore provides **decision support**, not a rule for closing, merging, opening, or ranking schools. The prudent sequence is **observation → diagnosis → decision**. Falling enrolment or a nearby school justify diagnosis; they are not enough to decide on closure. The event must first be validated (distinguishing an actual closure from an annex, merger, or RBD change); diagnosis then needs trajectories alongside demography and capacity; before reorganising a network, plans must verify actual vacancies and travel times; and only afterwards does evaluation with student follow-up and a credible counterfactual become meaningful.
{: .text-justify}

Institutionally, a SLEP plans and manages **its own network**, not establishments run by other providers ([Law No. 21,040, Article 18(c) and (t)](https://www.bcn.cl/leychile/navegar?idNorma=1111237); [2026 Annual Local Plan](https://dep.gob.cl/pal-2026/)). None of this grants authority over other providers or demonstrates the superiority of one management model. [Law No. 20,529, Articles 10, 12, and 31](https://www.bcn.cl/leychile/navegar?idNorma=1028635) regulates the Education Quality Agency's performance evaluation and the loss of official recognition after four years in Insufficient Performance (with suspensions and transitional rules in school classification after 2020); no descriptive signal here establishes that procedure or constitutes a closure order. Two risks govern management: a false positive would deem unviable a school that secures local access; a false negative would miss a risky transition that leaves territories or students behind. IVE-SINAE describes aggregate school composition; it neither identifies individual poverty nor decides where to intervene. The theory of change links inputs—valid events, demographics, actual vacancies, and staffing—to continuity, attendance, and learning: **this post proposes the chain for evaluation; it does not establish that it works**.
{: .text-justify}

## Closing: evaluate the transition, do not assume the market self-corrects

Extending the thesis through 2026 leaves two findings and an open question. First, cleaning the records changes the object of study: “closure” mixed empty schools, annexes, and block absorptions (900 → 330 → 296), and “renewal” conflated proximity with destination (38 closures with a compatible opening). Second, although the records do not prove a zero effect—comparable SIMCE designs carry an MDE near ~0.18–0.23 SD and neither SLEP nor SAE provides clean natural experiments—**they offer no backing for automatic improvement through turnover either**: prior emptying dominates and, across the 101 closures with tracked destinations, displaced students relocate nearby without migrating toward higher SIMCE. <span id="claim-open-question"></span>Administrative turnover exists; what matters is finding out who retains continuity and who pays for the transition.
{: .text-justify}

{% assign part_five_post = site.posts | where: 'ref', 'vaciamiento-escolar-reconversion-cuidados' | where: 'lang', 'en' | first %}To answer that question with individual trajectories—not only at the school or commune level—the series continues with [part III]({{ '/datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/' | relative_url }}) (grade progression and prolonged enrolment gaps through 2026), [part IV]({{ '/datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/' | relative_url }}) (higher-education access and persistence), and {% if part_five_post %}[part V]({{ part_five_post.url | relative_url }}){% else %}part V (forthcoming){% endif %} (screening current public-school hollowing and options for repurposing toward care services).
{: .text-justify}

*Revision note (2026-12-13):* revised edition integrating Official 2026 Enrollment, event-study diagnostics, and [Methodological annex II]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/anexo-metodologico/' | relative_url }}); independent authorial work without external funding or institutional sponsorship (the accompanying Spanish audio episode reflects the 2026-10-17 edition).
{: .text-justify}

---

## References

[^arkhangelsky2021]: Arkhangelsky, Dmitry, Susan Athey, David A. Hirshberg, Guido W. Imbens, and Stefan Wager. 2021. "[Synthetic Difference-in-Differences](https://arxiv.org/pdf/1812.09970)." *American Economic Review* 111 (12): 4088–4118. [DOI](https://doi.org/10.1257/aer.20190159) · [Scholar](https://scholar.google.com/scholar_lookup?title=Synthetic+Difference-in-Differences&doi=10.1257%2Faer.20190159)

[^borusyak2024]: Borusyak, Kirill, Xavier Jaravel, and Jann Spiess. 2024. "[Revisiting Event-Study Designs: Robust and Efficient Estimation](https://doi.org/10.1093/restud/rdae007)." *Review of Economic Studies* 91 (6): 3253–3285. [Scholar](https://scholar.google.com/scholar_lookup?title=Revisiting+Event-Study+Designs%3A+Robust+and+Efficient+Estimation&doi=10.1093%2Frestud%2Frdae007)

[^chay2005]: Chay, Kenneth Y., Patrick J. McEwan, and Miguel Urquiola. 2005. "[The central role of noise in evaluating interventions that use test scores to rank schools](http://papers.nber.org/papers/w10118.pdf)." *American Economic Review* 95 (4): 1237–1258. [DOI](https://doi.org/10.1257/0002828054825529) · [Scholar](https://scholar.google.com/scholar_lookup?title=The+Central+Role+of+Noise+in+Evaluating+Interventions+That+Use+Test+Scores+to+Rank+Schools&doi=10.1257%2F0002828054825529)

[^elacqua2012]: Elacqua, Gregory, Matías Martínez, Humberto Santos, and Daniela R. Urbina. 2012. "[School closures in Chile: Access to quality alternatives in a school choice system](http://www.scielo.cl/pdf/ede/v39n2/art05.pdf)." *Estudios de Economía* 39 (2): 179–202. [DOI](https://doi.org/10.4067/S0718-52862012000200005) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closures+in+Chile%3A+Access+to+quality+alternatives+in+a+school+choice+system&doi=10.4067%2FS0718-52862012000200005)

[^grau2018]: Grau, Nicolás, Daniel Hojman, and Alejandra Mizala. 2018. "[School closure and educational attainment: Evidence from a market-based system](http://www.econ.uchile.cl/uploads/publicacion/b5a96b0864935586496a4959e10220c588993d2b.pdf)." *Economics of Education Review* 65: 1–17. [DOI](https://doi.org/10.1016/j.econedurev.2018.05.003) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closure+and+educational+attainment%3A+Evidence+from+a+market-based+system&doi=10.1016%2Fj.econedurev.2018.05.003)

[^hsieh2006]: Hsieh, Chang-Tai, and Miguel Urquiola. 2006. "[The effects of generalized school choice on achievement and stratification: Evidence from Chile's voucher program](https://doi.org/10.1016/j.jpubeco.2005.11.002)." *Journal of Public Economics* 90 (8–9): 1477–1503. [Scholar](https://scholar.google.com/scholar_lookup?title=The+effects+of+generalized+school+choice+on+achievement+and+stratification%3A+Evidence+from+Chile%27s+voucher+program&doi=10.1016%2Fj.jpubeco.2005.11.002)

[^iocco2024]: Iocco, Marco P. 2024. "[Impact of planned school closures on academic performance: Evidence from Chile](https://doi.org/10.2139/ssrn.4808834)." Unpublished manuscript, *SSRN*. [Scholar](https://scholar.google.com/scholar_lookup?title=Impact+of+Planned+School+Closures+on+Academic+Performance%3A+Evidence+from+Chile&doi=10.2139%2Fssrn.4808834)

[^mackinnonwebb2017]: MacKinnon, James G., and Matthew D. Webb. 2017. "[Wild bootstrap inference for wildly different cluster sizes](https://doi.org/10.1002/jae.2508)." *Journal of Applied Econometrics* 32 (2): 233–254. [Scholar](https://scholar.google.com/scholar_lookup?title=Wild+Bootstrap+Inference+for+Wildly+Different+Cluster+Sizes&doi=10.1002%2Fjae.2508)

[^mcfadden1974]: McFadden, Daniel. 1974. "[Conditional logit analysis of qualitative choice behavior](https://eml.berkeley.edu/reprints/mcfadden/zarembka.pdf)." In *Frontiers in Econometrics*, edited by Paul Zarembka, 105–142. New York: Academic Press.

[^morris1983]: Morris, Carl N. 1983. "[Parametric empirical Bayes inference: Theory and applications](https://doi.org/10.1080/01621459.1983.10477920)." *Journal of the American Statistical Association* 78 (381): 47–55. [Scholar](https://scholar.google.com/scholar_lookup?title=Parametric+Empirical+Bayes+Inference%3A+Theory+and+Applications&doi=10.1080%2F01621459.1983.10477920)

[^paredes2018]: Paredes, Ricardo D., and María Paz Fresard. 2018. "[Voucher y cierre de escuelas en Chile](https://estudiospublicos.cl/index.php/cep/article/download/62/68)." *Estudios Públicos* 151: 7–38. [DOI](https://doi.org/10.38178/cep.vi151.62) · [Scholar](https://scholar.google.com/scholar_lookup?title=Voucher+y+cierre+de+escuelas+en+Chile&doi=10.38178%2Fcep.vi151.62)

[^quinterofragozo2023]: Quintero-Fragozo, Cindy, Yessenia Cortés, and Mauricio Sarrias. 2023. "[Effects of spatial competition on public educational efficiency: An analysis for the Chilean Metropolitan Region](https://doi.org/10.1080/02680939.2021.1966102)." *Journal of Education Policy* 38 (1): 115–140. [Scholar](https://scholar.google.com/scholar_lookup?title=Effects+of+spatial+competition+on+public+educational+efficiency%3A+an+analysis+for+the+Chilean+Metropolitan+Region&doi=10.1080%2F02680939.2021.1966102)

[^rambachan2023]: Rambachan, Ashesh, and Jonathan Roth. 2023. "[A More Credible Approach to Parallel Trends](https://doi.org/10.1093/restud/rdad018)." *Review of Economic Studies* 90 (5): 2555–2591. [Scholar](https://scholar.google.com/scholar_lookup?title=A+More+Credible+Approach+to+Parallel+Trends&doi=10.1093%2Frestud%2Frdad018)

[^sunabraham2021]: Sun, Liyang, and Sarah Abraham. 2021. "[Estimating dynamic treatment effects in event studies with heterogeneous treatment effects](https://doi.org/10.1016/j.jeconom.2020.09.006)." *Journal of Econometrics* 225 (2): 175–199. [Scholar](https://scholar.google.com/scholar_lookup?title=Estimating+dynamic+treatment+effects+in+event+studies+with+heterogeneous+treatment+effects&doi=10.1016%2Fj.jeconom.2020.09.006)

[^taghizadeh2020]: Taghizadeh, Jonas L. 2020. "[Effects of school closures on displaced students and future cohorts](https://doi.org/10.1016/j.labeco.2020.101910)." *Labour Economics* 67: 101910. [Scholar](https://scholar.google.com/scholar_lookup?title=Effects+of+school+closures+on+displaced+students+and+future+cohorts&doi=10.1016%2Fj.labeco.2020.101910)

[^webb2023]: Webb, Matthew D. 2023. "[Reworking wild bootstrap-based inference for clustered errors](https://doi.org/10.1111/caje.12661)." *Canadian Journal of Economics* 56 (3): 839–858. [Scholar](https://scholar.google.com/scholar_lookup?title=Reworking+wild+bootstrap%E2%80%90based+inference+for+clustered+errors&doi=10.1111%2Fcaje.12661)
