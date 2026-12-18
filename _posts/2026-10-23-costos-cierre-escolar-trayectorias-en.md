---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Extending my thesis in 3 spoonfuls (part III): tracking school trajectories after losing a school"
subtitle: "I observe more difficulties with grade progression and more prolonged enrollment absences at schools that lose provision; subtracting the same prior lag or comparing each school with itself shrinks the gap until it crosses zero."
date: 2026-10-23 10:00:00 -0300
categories: [data, education, public-policy]
tags: [education, school-closure, trajectories, mineduc, administrative-data, public-policy]
description: "School trajectories after losing a school in Chile (2005–2026): grade progression, observed enrollment, pre-event selection ladder, and the limits of comparison."
excerpt: "I compare school trajectories between 2005 and 2026 after the loss of a school in Chile. I examine grade progression, two years without recorded enrollment, and how the gap shrinks once pre-existing disadvantages are discounted."
author: clabra
lang: en
ref: costos-cierre-escolar-trayectorias
permalink: /datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/
math: true
toc: true
toc_sticky: true
comments: true
author_profile: true
ai_disclosure:
  level: some_ai
  components:
    text: assisted
    hero: generated
last_modified_at: 2026-12-12 13:35:00 -0300
header:
  teaser: /assets/images/heroes-v2/costos-cierre-escolar-trayectorias/teaser-1280x720.webp
  og_image: /assets/images/heroes-v2/costos-cierre-escolar-trayectorias/og-1200x630.webp
  og_image_alt: "Students and desks follow branching paths from a closed school towards different schools, as a metaphor for an uncertain educational transition."
  overlay_image: /assets/images/heroes-v2/costos-cierre-escolar-trayectorias/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/costos-cierre-escolar-trayectorias/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser_mobile: /assets/images/heroes-v2/costos-cierre-escolar-trayectorias/teaser-mobile-640x360.webp
visual_id: costos-cierre-escolar-trayectorias
editorial_contract: societal-contribution-v1
table_contract: explicit-v1
distribution:
  social: false
  republish: []
  skip_reason: "Diffusion deferred by author."
published: true
f2_complete: true
publication_authorized: true
scientific_status: DESCRIPTIVE_ONLY
readiness: READY_FOR_PUBLICATION
---

<!-- SCIENTIFIC_STATUS: DESCRIPTIVE_ONLY; READINESS: READY_FOR_PUBLICATION; F2_COMPLETE: true; PUBLICATION_AUTHORIZED: true. -->
<!-- scientific-state: DESCRIPTIVE_ONLY -->
<!-- publication-readiness: READY_FOR_PUBLICATION -->

{% include thesis-series-nav.html current=3 %}

{% include thesis-takeaway.html
  lang="en"
  gloss_hint=true
  lead="After losing their school, students show higher academic lag and more enrollment absences than comparable peers, yet once prior lag is subtracted the gap shrinks and crosses zero."
  c1="**Progression:** grade lag rises by +5.92 points (2016–2025), then falls once prior disadvantages are discounted."
  c2="**Absences:** 35.3% to 45.3% of one-year absentees return the next year; two consecutive years add +1.26 points."
  c3="**Boundary:** comparing each school with itself or subtracting prior lag leaves a difference indistinguishable from zero."
  annex_url="/datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/anexo-metodologico/"
  annex_label="Methodological annex III"
%}

When a school stops offering its grades, securing another seat does not resolve the full transition: what also matters is that each student remains enrolled and progresses to the expected grade. In Chilean school records between 2005 and 2026, students who attended establishments that lost provision show worse subsequent outcomes than comparable peers. **That disadvantage already existed before the event and shrinks steadily as pre-existing selection is controlled.** The analysis documents a real gap in observed trajectories; it does not allow measuring what fraction is due to losing the school. <!-- CLAIM: P3-01 -->

Prior literature motivates measuring progression, enrollment continuity, and receiving schools separately, though it does not identify this Chilean contrast: in Chile, Grau, Hojman, and Mizala (2018[^grau2018]) study dropout and grade retention after closures, and Elacqua and colleagues (2012[^elacqua2012]) show scarce nearby alternatives for vulnerable families; outside Chile, Engberg and colleagues (2012[^engberg2012]), Brummet (2014[^brummet2014]), and Beuchert and colleagues (2018[^beuchert2018]) document bounded initial disruptions or modest costs in receiving schools.

The [methodological annex]({{ '/datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/anexo-metodologico/' | relative_url }}) retains complete definitions, coverage tables, sensitivity tests, and replication in Python, R, and Julia; the three spoonfuls can be read without opening it.

I call **G the first year in which the school of origin no longer records enrollment**. Follow-up starts from students enrolled one year earlier (G−1) in establishments identified under the {% include gloss-term.html lang="en" term="inferred closure rule (D2)" def="A criterion that classifies a loss of provision only when a school stops recording enrollment and its students' transfers do not correspond to disguised administrative continuity under another school code." example="If 80% of students reappear together the following year at the same neighboring school, D2 excludes the episode as a possible merger or code change rather than a closure." %}. The primary match pairs students sharing the same baseline event year, region, administrative sector, urban or rural status, education type, grade, gender, and age, excluding controls from the same municipality and education level. That avoids obviously disparate comparisons, but **it does not equalize school size—closing schools are much smaller—or unobserved family and territorial circumstances**. <!-- CLAIM: P3-02 -->

I separate the historical era (2005–2015) from the modern era (2016–2025) because the documentary rule for recognizing a loss of provision changes and the 2016 cutoff coincides with Law 20.845 (School Inclusion Law) and the gradual rollout of the School Admission System (SAE). **I do not pool both eras or read their difference as a time trend.** A disappearing code in Ministry of Education records[^mineduc-matricula] *does not on its own equal a legal closure* or rule out a site relocation, and the historical classification relies on information from after G. Each outcome retains its own follow-up window. <!-- CLAIM: P3-03 -->

**How to read the numbers.** If one rate is 12% and another is 10%, their difference is 2 percentage points (pp), not a 2% relative increase. The matched intervals reflect variation across schools via resampling: I use 98.75% for the four primary two-year aggregates and 95% for each annual cohort. They measure sampling uncertainty under the chosen procedure; they do not cover classification bias or pre-event selection. <!-- CLAIM: P3-04 -->
{: .notice--info}

## Spoonful 1: Did students progress to the expected grade?

Keeping an enrollment seat is not enough if switching schools brings delay or interruption. To evaluate academic progression, I took regular-education students from first grade of primary school through second year of secondary school, with an interpretable baseline grade in G−1, and checked whether in G+1 they appeared at least two grade levels above baseline. The measure records **lack of observed grade progression** when no linkable enrollment exists or when the valid grade falls below that threshold. If enrollment exists but the grade is ambiguous, it is not counted as failure: it remains unclassified and is evaluated with specific bounds. <!-- CLAIM: P3-05 -->

The matched contrast compares post-event levels within groups equivalent on the eight baseline variables; it does not subtract a prior gap. In the panel through 2024 (figures below), lack of observed progression stood at **+9.58 pp** in 2005–2015 (98.75% CI from +6.83 to +15.87; 61,597 treated observations and 1,143,559 controls) and **+4.98 pp** in 2016–2024 (CI from +2.65 to +8.16; 9,242 and 181,532 observations). Because one person can appear in more than one cohort, counts reflect *student–cohort observations rather than unique individuals*. <!-- CLAIM: P3-06 --> <!-- CLAIM: P3-07 -->

The average conceals year-to-year variation: across the 20 cohorts from 2005 through 2024, several estimates cross zero (for example, 2017 at +1.96 pp, 95% CI from −1.64 to +8.09, and 2024 at +1.90, CI from −2.19 to +8.62). **An annual interval crossing zero does not demonstrate equality; it shows that the year is too imprecise to establish a single direction.** <!-- CLAIM: P3-08 -->

{% assign reset_figure = site.data.tesis_reset_figures["post3-grade_progression_or_lag-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset" %}

{% assign reset_figure = site.data.tesis_reset_figures["post3-grade_progression_or_lag-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset" %}

Incorporating Official 2026 Enrollment adds 29 confirmed closures in G = 2025 under D1 and D2 (15 schools with classifiable regular cohorts) and raises the 2016–2025 aggregate to **+5.92 pp** (98.75% CI from +3.29 to +8.53; 133 schools and 11,169 treated observations; 13.61% versus 7.69% in controls). Two cautions condition this figure. First, it leans heavily on the **provisional G = 2025 cohort**, which marks +11.58 pp (95% CI from +4.55 to +17.73; 1,522 observations, or 13.6% of the total) and is observed solely through the 2026 file, where late enrollment shows up as a missing link: **without it, the modern aggregate sits near +5.0 pp**. Second, the extension relaxed the minimum per-cell control filter relative to the figures through 2024, adding 405 treated observations in 2016–2024 (detailed in the annex). <!-- CLAIM: P3-23 -->

To evaluate ambiguous grades without distributional assumptions, I held the baseline population fixed and computed {% include gloss-term.html lang="en" term="Manski bounds" def="A range delimiting the minimum and maximum values compatible with missing data without assuming anything about how unobserved cases behaved." example="If 2% of students have an ambiguous grade, the gap is calculated assuming first that all of them progressed and then that none of them progressed." %}. In the panel through 2024, assigning those cases to both extremes yields +6.00 to +12.90 pp in 2005–2015 and +3.02 to +7.19 pp in 2016–2024. The bounds are not confidence intervals and need not surround the earlier point estimate because they retain a broader baseline population; **they confirm that ambiguous grades alone do not explain the positive post-event sign**. <!-- CLAIM: P3-09 -->

## Spoonful 2: Who disappears from enrollment records for two years?

Losing a student's administrative trail for two consecutive years is a concrete operational warning. To avoid confusing normal graduation with absence, I restricted the starting sample to students from first grade of primary school through first year of secondary school and defined **two years without observed enrollment** as the absence of any linkable record in both G+1 and G+2. A single valid record in either year is enough to clear the alert. <!-- CLAIM: P3-10 -->

In the figures below, the pooled contrast reached **+1.94 pp** in 2005–2015 (98.75% CI from +1.32 to +2.83; 58,960 treated observations and 1,087,452 controls) and **+1.13 pp** in 2016–2023 (98.75% CI from +0.23 to +2.56; 7,879 and 155,145 observations). In that panel, the 2024 cohort was left out because its second follow-up year was not yet available. <!-- CLAIM: P3-11 --> <!-- CLAIM: P3-12 -->

A gap of 1.94 pp equals roughly two additional records without enrollment per hundred initial observations relative to the comparable group; it is not a rate per closed school and does not identify individuals. Moreover, **not appearing in the panel is not synonymous with school dropout**: it can reflect schooling outside the covered system, linkage failures, or—among migrant students who enter with a Provisional School Identifier (IPE) and later obtain a national RUT—an administrative identifier change that breaks longitudinal tracking. <!-- CLAIM: P3-13 -->

The annual series is not uniform either: in 2020 it marks −0.50 pp (95% CI from −1.56 to +1.55) and in 2023 it reaches −1.12 pp (95% CI from −1.60 to −0.40). **The aggregate summarizes a weighted average across cohorts, not a law for every year**, and the 2023 sign does not prove protection either. <!-- CLAIM: P3-14 -->

{% assign reset_figure = site.data.tesis_reset_figures["post3-persistent_nonenrollment_two_years-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset" %}

{% assign reset_figure = site.data.tesis_reset_figures["post3-persistent_nonenrollment_two_years-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset" %}

With Official 2026 Enrollment, the two-year window completes for cohort G = 2024 (+2.87 pp, 95% CI from −1.51 to +7.81; 13 schools) and the modern 2016–2024 aggregate reaches **+1.26 pp** (98.75% CI from +0.26 to +2.50; 118 schools and 8,792 treated observations; 3.25% versus 1.99% in controls), in line with the earlier +1.13 (the increase of 356 observations in 2016–2023 stems from the same support expansion detailed in the annex). <!-- CLAIM: P3-24 -->

To monitor the provisional G = 2025 cohort as well without censoring its second year, I computed a one-year early-warning non-enrollment alert (absence in G+1), which yields +3.25 pp across 2016–2025 (95% CI from +1.32 to +5.22; 6.08% versus 2.83%; +8.93 in G = 2025). Yet empirical follow-up confirms why two consecutive years remain the standard: among exposed students absent in G+1, **35.3% in the modern era** (25.7% overall) and **45.3% in the historical era** (42.9% overall) reappear enrolled in G+2. **Measuring only one year would overstate prolonged absence.** <!-- CLAIM: P3-25 -->

For true non-schooling outside the panel (through 2023), bounds run from −2.82 to +4.76 pp in 2005–2015 and from −1.76 to +2.89 pp in 2016–2023. Because both signs remain admissible, **administrative counts justify triggering follow-up checks, but they do not amount to a dropout count**. <!-- CLAIM: P3-20 -->

{% assign reset_figure = site.data.tesis_reset_figures["post3-sensitivity-bounds"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset/sensitivity" %}

## Spoonful 3: What changes when the comparison is made more demanding?

The decisive question is whether schools that lose provision already had worse trajectories before closing. Reviewing enrollment continuity between G−2 and G−1 across 19 cohorts (2006–2024), **all 15 cohorts with both rates public show lower prior continuity at schools that would later lose provision** (unadjusted descriptive differences of 0.1 to 8.2 points; four cohorts have one rate withheld for privacy). That signal *challenges the assumption that groups were interchangeable before G*, although it does not distinguish pre-existing vulnerability, shifting composition, or anticipation. <!-- CLAIM: P3-15 -->

To discount a stable disadvantage in the matched design through 2024, I compared the gap for the generation close to closure (starting in G−1) with that of an earlier generation from the same schools (starting in G−4) over equivalent horizons. This {% include gloss-term.html lang="en" term="difference-in-differences (DiD)" def="A comparison that subtracts from the post-closure gap the gap that already existed between the same schools in an earlier generation." example="If schools that later closed already had 4 points more lag beforehand and 5 points afterward, the net change is 1 point." %} can remove fixed disadvantages, but it does not correct evolving trends (Roth et al. 2023[^roth2023]). <!-- CLAIM: P3-16 -->

{% assign reset_figure = site.data.tesis_reset_figures["post3-anticipation-grade_progression_or_lag-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset/anticipation" %}

{% assign reset_figure = site.data.tesis_reset_figures["post3-anticipation-grade_progression_or_lag-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset/anticipation" %}

Across the four matched cross-generation contrasts (with 95% school-level resampling CIs; the historical era begins in 2008 to observe the prior generation), **three intervals cross zero** and in the modern era the progression gap falls to **+0.40 points** (95% CI from −1.74 to +2.50). Diagnostic intervals with two-way school-and-student clustering deliver a similar verdict (+0.90 to +7.81; −1.78 to +2.58; −0.31 to +1.20; and −0.49 to +1.05, carrying a weak-precision warning). Even the positive historical estimate (+4.36 points) does not authorize a causal reading given unresolved pre-event differences. <!-- CLAIM: P3-16 -->

| Outcome | Era and cohorts | Cross-generation DiD (pp) | 95% school CI |
|---|---|---:|---:|
| Lack of observed progression | Historical, 2008–2015 | +4.36 | +2.07 to +8.60 |
| Lack of observed progression | Modern, 2016–2024 | +0.40 | −1.74 to +2.50 |
| Two years without observed enrollment | Historical, 2008–2015 | +0.45 | −0.30 to +1.23 |
| Two years without observed enrollment | Modern, 2016–2023 | +0.28 | −0.47 to +1.14 |
{: .table--compact .table--scroll}

{% assign reset_figure = site.data.tesis_reset_figures["post3-sensitivity-did"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset/sensitivity" %}

Event definition also alters sample composition. In the modern era through 2024, moving from the flow-screened rule D2 to the broader rule D1 shifts lack of progression from +4.98 to +1.88 points and two years without a record from +1.13 to +0.33. Yet on the common sample **both rules match identically (+4.96 and +1.11)** mechanically because they share exposure and outcome; in the historical era D1 and D2 select the same episodes. <!-- CLAIM: P3-17 -->

{% assign reset_figure = site.data.tesis_reset_figures["post3-sensitivity-d1-d2"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset/sensitivity" %}

Some matched variants—such as reincorporating local controls or three of four receiving-school filters—are computed but remain withheld to prevent reconstructing small groups by subtracting tables. Giving each cohort equal weight preserves positive point signs without dedicated intervals, and pandemic subwindows are exploratory without identifying a pandemic-specific effect. <!-- CLAIM: P3-17 --> <!-- CLAIM: P3-22 -->

### Reconciling designs and the selection ladder (2016–2025)

To examine the modern series with Official 2026 Enrollment outside exact matching, I estimated a student-weighted school–cohort model (N = 71,596) with cohort–region and sector–rurality {% include gloss-term.html lang="en" term="fixed effects" def="Statistical controls that net out stable average differences across additive groups—cohort–region and sector–rurality—before estimating the gap." example="This removes the average level of each region in each year and of each combination of administrative sector and urban or rural setting." %} plus mean age, female share, mean grade, and school size (whose pre-event imbalance is steep: SMD of −1.11). Because enrollment concentration leaves ≈ 46 effective schools (Kish), I complemented clustered standard errors with a six-point {% include gloss-term.html lang="en" term="cluster bootstrap" def="A resampling method that recomputes the estimate thousands of times by assigning random weights to entire schools, rather than treating each student as independent." example="It prevents overstating precision when thousands of students are concentrated in a few dozen schools." %} (MacKinnon and Webb 2017[^mackinnonwebb2017]; Webb 2023[^webb2023]). <!-- CLAIM: P3-26 -->

As a code verification, **computational replication** in Python (*pyfixest*), R (*fixest*), and Julia (*FixedEffectModels.jl*) produces the same result to four decimal places: **+4.22 pp** (+4.2176 exact; max diff 0.0000; standard error 0.96 and bootstrap p ≤ 0.0005, the minimum achievable with 1,999 replications, whether clustered by school or by municipality). All three also match on the one-year alert (+2.75 pp; p ≤ 0.001) and on two years without enrollment in 2016–2024 (+1.43 pp; p ≤ 0.011). **This validates the computation, not causality.** Reincorporating all local controls inside this fixed-effects design—a local-control sensitivity probing possible {% include gloss-term.html lang="en" term="interference across nearby schools (SUTVA)" def="The assumption that a comparison school's outcome is unaffected by a neighboring school's closure and that the treatment represents the same kind of episode everywhere." example="If a neighboring school suddenly absorbs dozens of displaced students, it is no longer an unaffected control." %}—leaves the contrast at +4.04 pp (p ≤ 0.0005). <!-- CLAIM: P3-27 -->

Here an apparent contradiction emerges that needs to be resolved head-on. Subtracting the prior lag from the fixed-effects model (placebo of +0.95 pp, p = 0.005) lowers the gap only from +4.22 to +3.32 pp (p ≤ 0.0005), whereas the matched cross-generation DiD fell to +0.40 pp. **The two numbers do not contradict each other because they subtracted different variables.** The +0.95 pp placebo measures conditional one-year grade repetition (G−2 to G−1) among students enrolled in both years and excludes absences (5.06% versus 2.85%), whereas the primary outcome measures two-year lack of progression (G−1 to G+1) including absence from the register (13.73% versus 7.38%). Once the **same two-year outcome** is subtracted in prior cohorts of the same schools, the placebo already reaches +2.65 pp (g − 2) or +2.18 pp (g − 3) and the remaining gap **compresses until it crosses zero**. <!-- CLAIM: P3-28 -->

The **five-step ladder on the common sample** (70,916 school–cohorts and 132 D2 schools with complete prior cohorts) shows that orderly compression:

| Step on common sample (2016–2025, 132 D2 schools) | Gap (pp) | 95% CI (WCB p) | What it discounts |
|---|---:|---:|---|
| 1. Unadjusted raw difference (ref. matching: +5.92) | +6.35 | — | No controls (13.73% vs. 7.38%). |
| 2. School–cohort fixed effects (full sample: +4.22) | +4.20 | +2.32 to +6.07 (p ≤ 0.0005) | Region, year, sector, rurality, and size. |
| 3. FE minus 1-year conditional repetition (full sample: +3.32) | +3.27 | +1.37 to +5.16 (p ≤ 0.0005) | Only repetition among enrolled pupils (excludes absences). |
| 4. FE minus 2-year lack of progression at g − 2 | +1.56 | −0.32 to +3.43 (p = 0.130) | Same prior outcome (placebo +2.65 pp); crosses zero. |
| 5. FE minus 2-year lack of progression at g − 3 | +2.01 | −0.10 to +4.13 (p = 0.073) | Same prior outcome (placebo +2.18 pp); ref. matched DiD +0.40. |
{: .table--compact .table--scroll}

To isolate dynamics within the same D2 establishments, I estimated a cohort-weighted {% include gloss-term.html lang="en" term="within-school event study" def="A design that compares earlier and later cohorts inside the same closing schools, using schools that close later as the reference group." example="It shows whether academic lag was already rising three to five years before the school lost its enrollment." %} (Sun and Abraham 2021[^sunabraham2021]; N = 131,126 school–cohorts), anchored at g = −2, the **last cohort whose follow-up ends before G** (in G−1). Cohort g = −1 is observed in year G, already without its school, so it counts as exposed rather than prior anticipation. Relative to g = −2, lack of progression marks +2.02 pp at g = −1 (95% CI from +0.31 to +3.73) and **+1.42 pp** at g = 0 (95% CI from −0.17 to +3.01; p = 0.081). **Strictly pre-event periods already show an upward slope from −1.11 pp at g = −5** (+0.33 to +0.37 pp per period; joint Wald p = 0.081), mirroring the pre-closure hollowing documented in part II: extending that drift accounts for roughly +0.7 of the +1.42 pp at g = 0, and because the conventional interval already includes zero, **pre-trend sensitivity** (Rambachan and Roth 2023[^rambachan2023], table in the annex) **leaves no positive margin able to withstand additional deviations**. <!-- CLAIM: P3-29 -->

<figure class="post3-figure data-visualization" id="fig-p3-event-study-and-triangulation-2026">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-en-light-desktop.svg' | relative_url }}" data-light-href="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-en-light-desktop.svg' | relative_url }}" data-dark-href="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-en-dark-desktop.svg' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" srcset="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-en-light-mobile.svg' | relative_url }}" data-light-srcset="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-en-light-mobile.svg' | relative_url }}" data-dark-srcset="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-en-dark-mobile.svg' | relative_url }}">
      <img class="post3-theme-image" width="805" height="330" src="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-en-light-desktop.svg' | relative_url }}" data-light-src="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-en-light-desktop.svg' | relative_url }}" data-dark-src="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-en-dark-desktop.svg' | relative_url }}" alt="Two-panel figure on 2016–2025 lack of grade progression. Panel A: within-school D2 event study anchored at g = −2 (last cohort ending before G), pre-trend drift from −1.11 at g = −5, cohort g = −1 observed in G at +2.02, and cohort g = 0 at +1.42 with an interval crossing zero. Panel B: three blocks separated by interval type; CI estimates from exact matching (+5.92), FE across three engines (+4.22), local controls (+4.04), FE minus 1-year repetition (+3.32), FE minus prior progression at g − 3 (+2.01), and matched DiD (+0.40); FE extreme imputation point range (+2.12 to +6.52); and unadjusted Manski identified set (+4.85 to +8.62 pp)." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Within-school event study and 2016–2025 specification ladder.</strong> Panel A: Sun and Abraham (2021) within D2 schools anchored at g = −2, the last cohort whose follow-up ends before G (g = −1 is observed in year G, already without its school; it counts as exposed). Panel B: three blocks separated by interval type: (1) estimates with CIs from exact matching (+5.92 pp), replicated FE (+4.22), local controls (+4.04), FE minus 1-year repetition (+3.32), FE minus the same outcome at g − 3 (+2.01), and matched DiD (+0.40); (2) FE extreme imputation point range (+2.12 to +6.52 pp); and (3) unadjusted Manski identified set (+4.85 to +8.62 pp).
    <span class="figure-source">Data: MINEDUC Enrollment Registries 2004–2026 and replication in Python, R, and Julia.</span>
    <span class="figure-data"><a href="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026.csv' | relative_url }}">Data table (CSV)</a> · <a href="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-en-light-desktop.png' | relative_url }}">Light PNG</a> · <a href="{{ '/assets/images/tesis-series-2026/fig-p3-event-study-and-triangulation-2026-en-dark-desktop.png' | relative_url }}">Dark PNG</a></span>
  </figcaption>
</figure>

The two lower blocks of Panel B bound ambiguous grades in 2016–2025 on different estimands. **Unadjusted Manski bounds** (+4.85 to +8.62 pp; Manski 2003[^manski2003]) bracket the raw difference (+6.35 pp), which is why their lower bound (+4.85) exceeds the conditional FE estimate (+4.22). **Extreme imputation scenarios under FE** (+2.12 to +6.52 pp) evaluate the same extremes inside the adjusted regression without being formal Manski bounds. Neither removes pre-event selection. <!-- CLAIM: P3-30 -->

### A secondary look at attendance and grades

Among students with valid records in both G−1 and G+1 (panel through 2024), I compared changes in attendance and grades. This is an exploratory reading conditioned on remaining observed: complete-case coverage lies in the 65–70% band among historically exposed pupils versus 85–90% in controls, and 70–75% versus 90–95% in the modern era (five-point bands for disclosure protection; attendance variants excluding zeros remain withheld). <!-- CLAIM: P3-21 -->

| Indicator and unit | 2005–2015: difference in changes [95% CI] | 2016–2024: difference in changes [95% CI] |
|---|---:|---:|
| Attendance, percentage points | −0.31 [−0.73; +0.12] | −2.13 [−4.89; −0.08] |
| Grade-point average, 1–7 scale | −0.092 [−0.114; −0.068] | −0.041 [−0.093; +0.014] |
{: .table--compact .table--scroll}

In sum, **the more demanding the control for prior trajectories within the same schools, the smaller the gap becomes and the less it can be distinguished from zero**. *Replicating a regression across three programs validates the code, not the counterfactual.*

## What I learned, and what remains

The evidence leaves three conclusions. **First, lack of observed grade progression is higher in post-event levels** (+5.92 pp in 2016–2025 matching—near +5.0 without the provisional G = 2025 cohort—and +4.22 with fixed effects), and ambiguous-grade bounds keep a positive sign. **Second, two years without recorded enrollment add +1.26 pp in 2016–2024, but bounds for true non-schooling admit both signs** and between 35.3% and 45.3% of exposed students absent for one year reappear the next. **Third, once the same two-year prior outcome is discounted or each school is compared with itself, the gap falls into the +0.40 to +2.01 pp range and its intervals cross zero, preventing attribution to closure.** <!-- CLAIM: P3-18 -->

For public policy, these results **support early seat-tracking and re-engagement protocols following a loss of provision, without presenting administrative gaps as harm attributable to closure**. Moving toward causal inference would require verifying destinations outside the panel, auditing identifier transitions, and drawing on institutional variation that separates closure from prior decline.

In [part IV of this series]({{ '/datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/' | relative_url }}) I extend this tracking to higher education (SIES) to examine access after upper-secondary closures and the sample limits that prevent reliable heterogeneous-effect estimation with few closing high schools.

*Revision note (2026-12-13):* revised edition integrating Official 2026 Enrollment, reconciling DiD designs on a common sample, and cross-checking models in Python, R, and Julia (earlier figures are not comparable; the Spanish podcast reflects the 2026-10-17 edition). <!-- CLAIM: P3-19 -->

## References

[^beuchert2018]: Beuchert, Louise, Maria Knoth Humlum, Helena Skyt Nielsen, and Nina Smith. 2018. ["The Short-Term Effects of School Consolidation on Student Achievement: Evidence of Disruption?"](https://doi.org/10.1016/j.econedurev.2018.05.004) *Economics of Education Review* 65: 31–47. [Scholar](https://scholar.google.com/scholar_lookup?title=The+short-term+effects+of+school+consolidation+on+student+achievement%3A+Evidence+of+disruption%3F&doi=10.1016%2Fj.econedurev.2018.05.004)

[^brummet2014]: Brummet, Quentin. 2014. ["The Effect of School Closings on Student Achievement."](https://doi.org/10.1016/j.jpubeco.2014.06.010) *Journal of Public Economics* 119: 108–124. [Scholar](https://scholar.google.com/scholar_lookup?title=The+effect+of+school+closings+on+student+achievement&doi=10.1016%2Fj.jpubeco.2014.06.010)

[^mineduc-matricula]: Chilean Ministry of Education. n.d. "Student-level enrollment." Open Data Portal. <https://datosabiertos.mineduc.cl/matricula-por-estudiante-2/>. Local extracts and transformations are documented in the series protocol; the portal does not itself certify those files.

[^elacqua2012]: Elacqua, Gregory, Matías Martínez, Humberto Santos, and Daniela Urbina. 2012. ["School Closures in Chile: Access to Quality Alternatives in a School Choice System."](http://www.scielo.cl/pdf/ede/v39n2/art05.pdf) *Estudios de Economía* 39 (2): 179–202. [DOI](https://doi.org/10.4067/S0718-52862012000200005) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closures+in+Chile%3A+Access+to+quality+alternatives+in+a+school+choice+system&doi=10.4067%2FS0718-52862012000200005)

[^engberg2012]: Engberg, John, Brian Gill, Gema Zamarro, and Ron Zimmer. 2012. ["Closing Schools in a Shrinking District: Do Student Outcomes Depend on Which Schools Are Closed?"](https://doi.org/10.1016/j.jue.2011.10.001) *Journal of Urban Economics* 71 (2): 189–203. [Scholar](https://scholar.google.com/scholar_lookup?title=Closing+schools+in+a+shrinking+district%3A+Do+student+outcomes+depend+on+which+schools+are+closed%3F&doi=10.1016%2Fj.jue.2011.10.001)

[^grau2018]: Grau, Nicolás, Daniel A. Hojman, and Alejandra Mizala. 2018. ["School Closure and Educational Attainment: Evidence from a Market-Based System."](http://www.econ.uchile.cl/uploads/publicacion/b5a96b0864935586496a4959e10220c588993d2b.pdf) *Economics of Education Review* 65: 1–17. [DOI](https://doi.org/10.1016/j.econedurev.2018.05.003) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closure+and+educational+attainment%3A+Evidence+from+a+market-based+system&doi=10.1016%2Fj.econedurev.2018.05.003)

[^mackinnonwebb2017]: MacKinnon, James G., and Matthew D. Webb. 2017. ["Wild Bootstrap Inference for Wildly Different Cluster Sizes."](https://doi.org/10.1002/jae.2508) *Journal of Applied Econometrics* 32 (2): 233–254. Reference on inference with highly unequal cluster sizes. [Scholar](https://scholar.google.com/scholar_lookup?title=Wild+Bootstrap+Inference+for+Wildly+Different+Cluster+Sizes&doi=10.1002%2Fjae.2508)

[^manski2003]: Manski, Charles F. 2003. [*Partial Identification of Probability Distributions*](https://doi.org/10.1007/b97478). Springer. [Scholar](https://scholar.google.com/scholar_lookup?title=Partial+Identification+of+Probability+Distributions&doi=10.1007%2Fb97478)

[^rambachan2023]: Rambachan, Ashesh, and Jonathan Roth. 2023. ["A More Credible Approach to Parallel Trends."](https://doi.org/10.1093/restud/rdad018) *The Review of Economic Studies* 90 (5): 2555–2591. Methodological reference for evaluating sensitivity to pre-trend deviations; does not replace full formal inference here. [Scholar](https://scholar.google.com/scholar_lookup?title=A+More+Credible+Approach+to+Parallel+Trends&doi=10.1093%2Frestud%2Frdad018)

[^roth2023]: Roth, Jonathan, Pedro H. C. Sant’Anna, Alyssa Bilinski, and John Poe. 2023. ["What’s Trending in Difference-in-Differences? A Synthesis of the Recent Econometrics Literature."](https://arxiv.org/pdf/2201.01194) *Journal of Econometrics* 235 (2): 2218–2244. Methodological reference for assessing trends, not evidence of identification in these data. [DOI](https://doi.org/10.1016/j.jeconom.2023.03.008) · [Scholar](https://scholar.google.com/scholar_lookup?title=What%E2%80%99s+trending+in+difference-in-differences%3F+A+synthesis+of+the+recent+econometrics+literature&doi=10.1016%2Fj.jeconom.2023.03.008)

[^sunabraham2021]: Sun, Liyang, and Sarah Abraham. 2021. ["Estimating Dynamic Treatment Effects in Event Studies with Heterogeneous Treatment Effects."](https://doi.org/10.1016/j.jeconom.2020.09.006) *Journal of Econometrics* 225 (2): 175–199. Reference for the cohort-weighted estimator used in the within-school event study. [Scholar](https://scholar.google.com/scholar_lookup?title=Estimating+dynamic+treatment+effects+in+event+studies+with+heterogeneous+treatment+effects&doi=10.1016%2Fj.jeconom.2020.09.006)

[^webb2023]: Webb, Matthew D. 2023. ["Reworking Wild Bootstrap-Based Inference for Clustered Errors."](https://doi.org/10.1111/caje.12661) *Canadian Journal of Economics* 56 (3): 839–858. Reference for the six-point weight distribution used in cluster bootstrap resampling. [Scholar](https://scholar.google.com/scholar_lookup?title=Reworking+wild+bootstrap%E2%80%90based+inference+for+clustered+errors&doi=10.1111%2Fcaje.12661)
