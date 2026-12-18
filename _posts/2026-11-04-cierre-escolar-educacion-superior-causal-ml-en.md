---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Extending my thesis in 3 spoonfuls (part IV): higher education enrollment after the school of origin"
subtitle: "Two years after expected graduation—the empirical standard—higher-education access after losing a high school is slightly lower, but the difference is indistinguishable from zero."
date: 2026-11-04 10:00:00 -0300
categories: [data, education, public-policy]
tags: [education, school-closure, higher-education, sies, administrative-data, public-policy]
description: "Higher-education enrollment, destinations, persistence, and qualifications after a loss of school provision in Chile (2009–2026): one- and two-year windows, within-school contrasts, and support limits."
excerpt: "I compare cohorts from schools that lost provision and controls through 2026, distinguishing the two-year standard, the one-year early warning, destinations, and sample-support limits."
author: clabra
lang: en
ref: cierre-escolar-educacion-superior-causal-ml
permalink: /datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/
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
  teaser: /assets/images/heroes-v2/cierre-escolar-educacion-superior-causal-ml/teaser-1280x720.webp
  og_image: /assets/images/heroes-v2/cierre-escolar-educacion-superior-causal-ml/og-1200x630.webp
  og_image_alt: "Nocturnal editorial illustration of student pathways departing from a closed high school and branching toward university campuses and vocational-technical institutes, representing the separation between pre-existing selection and causal effect."
  overlay_image: /assets/images/heroes-v2/cierre-escolar-educacion-superior-causal-ml/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/cierre-escolar-educacion-superior-causal-ml/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser_mobile: /assets/images/heroes-v2/cierre-escolar-educacion-superior-causal-ml/teaser-mobile-640x360.webp
visual_id: cierre-escolar-educacion-superior-causal-ml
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

{% include thesis-series-nav.html current=4 %}

{% include thesis-takeaway.html
  lang="en"
  gloss_hint=true
  lead="Measured two years after expected graduation, higher-education access after losing a high school is slightly lower (−2.43 to −2.75 points), indistinguishable from zero and without causal attribution."
  c1="**Two-year access:** the one-year alert (−5.45 points) shrinks to −2.75 and crosses zero."
  c2="**Institution mix:** the initial drop at accredited institutions (−5.67 points) reflects near-total coverage; no subtype drives it alone."
  c3="**Persistence and support:** recent persistence and graduation are imprecise, and few closures rule out reweighting models."
  annex_url="/datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/anexo-metodologico/"
  annex_label="Methodological annex IV"
%}

Losing a high school can accompany a student's trajectory long after securing another school seat. Linking Chilean school enrollment through 2026[^mineduc-matricula] with 22.24 million student-year records from {% include gloss-term.html lang="en" term="SIES" def="Higher Education Information Service of Chile's Ministry of Education; compiles undergraduate enrollment and graduation records across universities, professional institutes, and technical training centers in Chile." example="if a student enrolls in a technical institute in 2025, that student appears as a student-year record in this registry." %} (2007–2026)[^sies-datos], schools that lost provision show lower higher-education enrollment than their controls across both cohorts compared. When comparing their changes against comparable schools over the standard two-year window, total-access intervals span negative and positive differences. **The evidence describes gaps; it does not allow attributing them to closure.** <!-- CLAIM: P4-01 -->

One visible detail in this post's web address warrants a single clarification: the link retains the causal-ml slug for blog-archive continuity, not because this installment publishes effects estimated with that family of methods. As shown in Spoonful 3, **the support diagnostic ruled out propensity-weighting estimators on recent closed high schools**.

The international literature motivates looking beyond secondary school without pre-judging the Chilean answer. Grau, Hojman, and Mizala (2018[^grau2018]) study dropout and grade retention after closures in Chile, and Elacqua and colleagues (2012[^elacqua2012]) show that access to nearby quality alternatives is unequal. On postsecondary education, Larsen (2020[^larsen2020]) documents losses in graduation and college attendance in Milwaukee; Bross, Harris, and Liu (2023[^bross2023]) find heterogeneous outcomes after closures and restarts in Louisiana; and Kim (2024[^kim2024]), in a working paper on Texas, examines postsecondary trajectories. These are different interventions and contexts: they guide the questions, without turning these contrasts into causal effects.

I call G the event year and start from students enrolled in secondary school in G−1 at their school of origin. I distinguish two exposure definitions used throughout the series: **D1** flags any strict loss of school provision in the registry, whereas **D2** retains only confirmed real closures after filtering out mergers, code changes, and reappearances. I compute when each student would finish secondary school under regular progression and look for SIES undergraduate enrollment in **the two years following that expected graduation**. I do not verify actual graduation or a person's first-ever entry into higher education: the measure blends possible school delays with later decisions. The denominator includes the entire initial cohort with valid identification and follow-up, including those who never appear in SIES. <!-- CLAIM: P4-02 -->

The series begins in 2009 because the earlier cohort requires school enrollment from G−5 and school records start in 2004, and separates 2009–2015 from 2016–2024 events (extended through 2025 in the one-year early warning) because documentary rules change across eras. The 2025 cohort is subject to {% include gloss-term.html lang="en" term="right-censoring" def="occurs when a cohort has not yet completed the full follow-up window because the official calendar has not reached that year." example="the 2025 cohort only finishes its second potential year in higher education in 2027, so today it is observed only at one year." %} for two-year access until SIES 2027; grade-level contributions by window and exclusions due to missing comparators are documented in the annex. <!-- CLAIM: P4-03 -->

**How to read the numbers.** The unit is the percentage point (direct subtraction between rates). Uncertainty is computed by resampling schools—not isolated students—via {% include gloss-term.html lang="en" term="cluster bootstrap" def="resampling method that estimates statistical variability by drawing all students from each school together as a block, rather than treating students as independent." example="resampling whole schools avoids overstating precision, though with very few treated schools even the wild cluster bootstrap loses accuracy." %} (multiplier resampling in the matched design and wild cluster bootstrap, WCB, in the regressions, which also degrades with very few treated clusters; MacKinnon and Webb 2017[^mackinnonwebb2017], 2018[^mackinnonwebb2018]; confidence levels by family appear in the annex). An interval crossing zero leaves the direction of the contrast open under the method; it neither proves equality nor incorporates linkage errors or divergent trends. <!-- CLAIM: P4-04 -->

The [methodological annex IV]({{ '/datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/anexo-metodologico/' | relative_url }}) brings together equations, the sample-size ledger, cross-engine verification across three engines, and full diagnostics; the three spoonfuls stand on their own.

## Spoonful 1: How does access change across cohorts and horizons?

Looking only at the cohort close to closure would overstate what we know about it if schools that close already had lower higher-education enrollment. I therefore contrasted **two cohorts from the same grade** in each school: the earlier cohort enrolled five years prior (G−5) and the later cohort one year prior (G−1), comparing their changes within cells sharing the same year, region, administrative sector, rurality, education track, and grade. Main controls record no D1 events in the 2005–2024 inventory; that selects surviving schools and may bias the comparison. I retained same-municipality controls to preserve local support, even though they may receive displaced students, and then tested excluding them. I do not follow the same individuals across both periods. <!-- CLAIM: P4-05 -->

**Earlier and later name school cohorts (G−5 and G−1), not two measurements strictly before and after closure**: in the earliest secondary grades, part of the postsecondary window of G−5 can reach the event year (grade-by-grade example in the annex). <!-- CLAIM: P4-05 -->

In the historical era (2009–2015), two-year higher-education enrollment rose from 45.87% in the earlier cohort to 48.56% in the later cohort at event schools, versus 60.43% and 65.43% at controls. **The level disadvantage already existed beforehand.** The adjusted contrast was **−2.31 percentage points** (97.5% CI from −5.26 to +0.29), with 10,183 student-cohort observations at event schools, 1,208,182 at controls in the later cohort, and 73 event schools across both cohorts. Each cell is weighted by its exposed students, so subtracting the changes across the four rates approximately reconstructs the contrast up to rounding. <!-- CLAIM: P4-06 -->

In the modern era (2016–2024), rates were 55.93% and 55.01% at event schools, versus 66.17% and 67.68% at controls. The standard two-year contrast was **−2.43 percentage points** (97.5% CI from −5.67 to +1.27), with 2,916 later-cohort observations at event schools, 806,153 at controls, and 27 event schools across both cohorts. **Few schools concentrate substantial weight and precision is fragile**; nor is it appropriate to subtract eras because rules and included grades change. <!-- CLAIM: P4-07 -->

{% assign reset_figure = site.data.tesis_reset_figures["post4-access-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset" %}

{% assign reset_figure = site.data.tesis_reset_figures["post4-access-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset" %}

Restricting the same 2009–2024 matched design to the first year after expected graduation yields −1.71 points in 2009–2015 (95% CI from −4.04 to +0.17) and −2.10 in 2016–2024 (95% CI from −5.56 to +1.57), without separating school delays from deferred entry. <!-- CLAIM: P4-18 -->

### Two-year standard versus one-year early warning through 2026

Records through SIES 2026 show why **the two-year window remains the empirical standard**. Among 1,989,970 eleventh-grade students in 2016–2024, first-year SIES enrollment is 49.75%, but over two years it climbs to 71.19% (+21.44 points): **42.67% of those who did not enroll in year one enrolled in year two, representing 30.12% of all two-year entrants**. For that reason, the one-year window serves *only as an early warning* for the 2025 cohort, which is censored at two years until SIES 2027. <!-- CLAIM: P4-22 -->

Adding 2026 enrollment shows that the contrast depends jointly on horizon, sample, and design. In the cross-sectional eleventh-grade regression with {% include gloss-term.html lang="en" term="fixed effects" def="statistical controls that net out stable average differences across additive groups—region-year and administrative sector-track—before estimating the gap." example="this removes the average level of each region in each year and of each sector-track combination." %} and covariates for age, sex, cohort size, rurality, grades, and attendance, the standard two-year window (2016–2024, 29 D2 school-cohorts) delivers **−2.75 percentage points** (WCB p = 0.204–0.218, indistinguishable from zero), identical in Python, R, and Julia. By contrast, the one-year early warning through 2025 (35 D2 school-cohorts) returns **−5.45 points** (WCB p = 0.022–0.028 clustered by school and by municipality; across 1,096 treated students, equivalent to roughly 60 students), while matched repeated cohorts through 2025 (33 schools) stand at −2.15 points (95% CI from −5.43 to +1.69). Evaluating the one-year window on the exact same common 2016–2024 sample of 29 D2 school-cohorts lowers the contrast to **−3.88 points** (SE 2.20; WCB p = 0.089–0.111) and crosses zero: **58% (+1.57 points) of the jump between −5.45 and −2.75 comes from the composition of the six 2025 school-cohorts** (not reported separately because there are fewer than ten treated schools) **and 42% (+1.13 points) from the pure effect of extending the horizon from one to two years**. Moreover, cohort size, grades, and attendance are measured in G−1—midway through pre-closure hollowing-out—making them *potentially contaminated controls*. <!-- CLAIM: P4-23 -->

When comparing each school against its own history in one-year access, the contrast is likewise smaller and less precise. In within-school difference-in-differences (G versus G−5, 32 D2 school-cohorts), the point estimate lands at −3.03 points (WCB p = 0.218). In the {% include gloss-term.html lang="en" term="within-school event study" def="dynamic design comparing earlier and later cohorts inside the same school relative to a baseline cohort prior to closure." example="anchoring the calculation at e = −2 lets us check whether the school was already diverging before the event and then observe the shift at e = 0." %} of Sun and Abraham (2021[^sunabraham2021]) on strict D2 closures anchored at e = −2 (the last cohort whose follow-up ends prior to closure), the coefficient at e = 0 is −1.29 points (p = 0.60; 95% CI from −6.08 to +3.49), while a significant pre-trend appears at e = −3 (+4.08 points, p = 0.002; joint Wald test over e = −5 to e = −3: chi2(3) = 22.61, p < 0.0001): **the event study rejects parallel trends**. <!-- CLAIM: P4-24 -->

| Modern specification (2016–2026 era) | Treatment | Horizon and sample | Contrast (pp) | Uncertainty (95% CI or WCB p) | Reading |
|---|---|---|---:|---|---|
| Cross-sectional FE with academic controls (standard) | D2 closure | 2-year access · 2016–2024 (29 school-cohorts) | −2.75 | WCB p = 0.204–0.218 | Empirical standard; indistinguishable from zero |
| Cross-sectional FE on common sample | D2 closure | 1-year access · 2016–2024 (29 school-cohorts) | −3.88 | WCB p = 0.089–0.111 | Crosses zero; separates horizon from 2025 composition |
| Cross-sectional FE (early warning, 3 engines) | D2 closure | 1-year access · 2016–2025 (35 school-cohorts) | −5.45 | WCB p = 0.022–0.028 | Early warning; includes 6 school-cohorts from 2025; gap ≈ 60 of 1,096 students |
| Matched repeated cohorts (G−1 vs. G−5) | D1 loss | 1-year access · 2016–2025 (33 schools) | −2.15 | 95% CI −5.43 to +1.69 | Crosses zero; same order as 2016–2024 |
| Within-school DiD (G vs. G−5) | D2 closure | 1-year access · 2016–2025 (32 school-cohorts) | −3.03 | WCB p = 0.218 | Smaller and imprecise once school level is netted out |
| Sun–Abraham event study (anchor e = −2) | D2 closure | 1-year access · e = 0 | −1.29 | p = 0.60 (CI −6.08 to +3.49) | Indistinguishable from zero; rejects parallel trends (e = −3) |
{: .table--compact .table--scroll}

These specifications were not formally tested against one another and their intervals overlap, so differences among them are indicative (Gelman and Stern 2006[^gelmanstern2006]); moreover, subtracting changes does not solve missed links or divergent trends (Roth et al. 2023[^roth2023], with national linkage-capacity bounds documented in the annex). <!-- CLAIM: P4-08 -->

### Comparator sensitivity and Chilean system shocks

Across standard comparison variants—stable attributes, out-of-municipality controls, three-grade years, and age-and-gender adjustment—the total-access point estimate remains negative in both eras, whereas restricting to **controls with future loss of provision** moves modern two-year access expanded through 2026 near zero (**+0.42 points**, 97.5% CI from −5.22 to +7.45; 18 treated schools and 27 future controls): changing the comparator alters the sample and does not by itself prove bias. <!-- CLAIM: P4-19 --> Among the 3,153 modern comparison schools from 2016–2024, only **11 schools (0.35%)** closed or became inactive in 2025–2026, bounding recent contamination without eliminating accumulated survival bias. **Three structural shocks in the Chilean system**—universal free tuition (*Gratuidad*) in 2016, School Inclusion Law No. 20,845, and the COVID-19 pandemic (2020–2021)—simultaneously shifted composition, school attendance, and SIES entry: **no cross-sectional regression cleanly isolates those shifts**. All 22 comparison contrasts and prior-cohort calendar checks (G−7 through G−5) are laid out in the [methodological annex IV]({{ '/datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/anexo-metodologico/' | relative_url }}). <!-- CLAIM: P4-20 --> <!-- CLAIM: P4-25 -->

In sum, **over the standard two-year window the modern gap is small and imprecise, while the one-year signal is partly driven by 2025 composition and loses support when comparing each school against its own history**. Next, it helps to inspect which institutional destinations appear in the records.

## Spoonful 2: Which destinations appear in the records?

Grouping all higher education together can mask distinct pathways. I classified every initial student into four **mutually exclusive** destinations within the same two-year window: university only, professional institute or technical training center only (IP/CFT), both types, or none recorded in SIES. None recorded means absence of linkable undergraduate enrollment in that window; it does not imply the person will never study, nor does it rank alternatives. All four categories share the same denominator and sum to the total. <!-- CLAIM: P4-09 -->

The table reports the difference between changes at event schools and controls in percentage points, with 98.75% intervals read within each period (27 modern event schools across both cohorts). <!-- CLAIM: P4-10 --> <!-- CLAIM: P4-11 -->

| Destination observed within two years | 2009–2015: contrast (interval) | 2016–2024: contrast (interval) |
|---|---:|---:|
| University only | −2.07 (−4.18 to −0.23) | +0.83 (−2.59 to +3.88) |
| IP/CFT only | −0.31 (−2.97 to +2.40) | −2.61 (−5.51 to +1.00) |
| Both types | +0.07 (−0.33 to +0.43) | −0.64 (−1.93 to +0.18) |
| None recorded | +2.31 (−0.61 to +5.58) | +2.43 (−1.68 to +6.05) |
{: .table--compact .table--scroll}

In 2009–2015, university only shows an interval entirely below zero in the descriptive contrast, without attributing it to the event. In 2016–2024, **every two-year interval admits both signs: there is no unambiguous redistribution across tracks**, although crossing zero does not prove equality. <!-- CLAIM: P4-10 --> <!-- CLAIM: P4-11 -->

In the one-year cross-sectional early warning (2016–2025, 35 D2 school-cohorts), the contrast at accredited institutions is **−5.67 percentage points** (WCB p = 0.012; Holm-adjusted[^holm1979] p across the four destinations = 0.048). **That does not point to concentration in a niche: it mirrors the overall gap (−5.45 points) because accredited institutions account for nearly all SIES enrollment** (a system-coverage signal). Splitting by subtype, universities (−3.55 points, WCB p = 0.151) plus IP/CFT (−1.93 points, WCB p = 0.238) sum to −5.48 points—virtually the full total—and **neither they nor CRUCH universities (−1.60 points, WCB p = 0.328) are distinguishable from zero on their own**. <!-- CLAIM: P4-26 -->

{% assign reset_figure = site.data.tesis_reset_figures["post4-destinations-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset" %}

{% assign reset_figure = site.data.tesis_reset_figures["post4-destinations-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset" %}

**An aggregate difference across categories does not demonstrate individual substitution**: none recorded is the arithmetic complement of two-year access (with wider intervals due to 98.75% versus 97.5%), and unobserved family factors shape both schooling and higher-education destinations. The next question demands longer horizons: persistence, qualifications, and which methods these data can actually support.

## Spoonful 3: Persistence, qualifications, and why support rules out propensity weighting

I defined **persistence** as SIES enrollment in at least two of the three years starting after expected school graduation (not necessarily consecutive), and **qualification** as at least one undergraduate degree or award within six inclusive calendar years. The denominator includes the entire initial cohort with complete follow-up, including those who never enrolled: **these are not rates among entrants**, and cohorts without a complete window are excluded rather than coded as zero. <!-- CLAIM: P4-12 -->

For persistence, the pooled contrast is **−3.13 points** in 2009–2015 (95% CI from −5.30 to −1.20) and −1.90 points in 2016–2023 (95% CI from −5.01 to +1.31; 26 treated schools). The modern series ends in 2023 due to the three-year horizon and has weak precision: the interval admits both adverse and favorable differences. <!-- CLAIM: P4-13 -->

For qualifications, the contrast is **−1.47 points** in 2009–2015 (95% CI from −2.69 to −0.28) and −2.28 points in 2016–2019 (95% CI from −5.56 to +0.71; 16 treated schools), the only modern stretch with six mature years; sensitivities using future controls and late calendar windows appear in the annex. <!-- CLAIM: P4-14 -->

{% assign reset_figure = site.data.tesis_reset_figures["post4-followup-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset" %}

{% assign reset_figure = site.data.tesis_reset_figures["post4-followup-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post4/scientific-reset" %}

### Support limits and retirement of propensity-weighting estimators

Exploring subgroups by grade, administrative sector, rurality, and region, out of 800 prespecified contrasts **only 388 were estimable and 412 lacked support or were withheld for privacy** (just 34 show a Holm 1979[^holm1979] adjusted p-value below 0.05 within each family, without defining causal profiles). <!-- CLAIM: P4-21 --> Likewise, doubly robust repeated-cross-section difference-in-differences (Sant’Anna and Zhao 2020[^santannazhao2020]) failed support or separation checks in 39 of 152 historical strata and 29 of 72 modern strata, **leaving all eight outcomes in each era non-estimable without dropping difficult strata**. <!-- CLAIM: P4-15 -->

I also evaluated the support of {% include gloss-term.html lang="en" term="causal machine learning" def="family of methods using flexible predictive models to adjust exposure probabilities and outcomes before estimating gaps via inverse weights or residual regressions." example="when the event is very rare, estimated probabilities crowd near zero or one and destabilize any inverse-weighting estimator." %} (Chernozhukov et al. 2018[^chernozhukov2018]) on the modern eleventh-grade panel (2016–2025, 27,766 school-cohorts): with only 35 treated D2 school-cohorts (34 unique schools; **19.53** enrollment-weighted effective clusters per Kish 1965[^kish1965]; prevalence of 0.052% = 1,096 treated out of 2.10 million) and steep prior disadvantages in size, attendance, and grades, positivity fails in **both tails** under gradient-boosted trees (HGB) and L2-regularized logistic regression alike. Extreme inverse weights compress the {% include gloss-term.html lang="en" term="Kish effective sample size" def="metric translating a weighted average into its equivalent number of equally weighted units when a few observations dominate the sum." example="if one control receives a weight thousands of times larger than the rest, thousands of records behave statistically like little more than a single school." %} of the 35 treated units to **13.98** (HGB) and 1.74 (Logit) effective schools for the ATE, and collapse the ~27,700 controls to barely **1.37** (HGB) and 1.34 (Logit) effective schools for the ATT (full propensity and maximum-weight table in the annex). Because of that bilateral instability, **propensity-weighting estimators (IPW/AIPW) and heterogeneous-effect estimators (CATE/BLP/GATE) are retired with data through SIES 2026**. <!-- CLAIM: P4-27 -->

By contrast, weighted partially linear regression (Robinson's PLR, a DML estimator that avoids dividing by extreme propensities and weights by conditional treatment variance) is computable as a diagnostic on the exact same sample of 27,766 observations and 35 treated cases. Its one-year access result falls to **−1.56 percentage points** (exact −1.557; SE 1.61; p = 0.335), indistinguishable from zero: **a 71% drop relative to the linear contrast of −5.45 points**. That collapse warns that **the one-year linear early warning is highly sensitive to functional form in a panel with severe baseline imbalance**. <!-- CLAIM: P4-28 -->

<figure class="post3-figure data-visualization" id="fig-p4-sies-horizon-and-dml-2026">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-en-light-desktop.svg' | relative_url }}" data-light-href="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-en-light-desktop.svg' | relative_url }}" data-dark-href="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-en-dark-desktop.svg' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" srcset="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-en-light-mobile.svg' | relative_url }}" data-light-srcset="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-en-light-mobile.svg' | relative_url }}" data-dark-srcset="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-en-dark-mobile.svg' | relative_url }}">
      <img class="post3-theme-image" width="822" height="316" src="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-en-light-desktop.svg' | relative_url }}" data-light-src="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-en-light-desktop.svg' | relative_url }}" data-dark-src="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-en-dark-desktop.svg' | relative_url }}" alt="Two-panel Figure 11. Panel A: SIES access gap with analytical CRV1 95% confidence intervals across six specifications; the consolidated 1-year 2016–2025 bar (3 identical engines, 35 treated) stands at −5.45 percentage points (interval −9.79 to −1.11), while the five following comparisons all cross zero: 1-year access on the common 2016–2024 sample of 29 treated (−3.88), standard 2-year 2016–2024 window (−2.75), within-school DiD G versus G−5 (−3.03), within-school Sun–Abraham at e = 0 (−1.29), and weighted DML PLR diagnostic (−1.56). Panel B: effective support for IPW and AIPW split into two blocks; among treated D2 schools (e approaching 0, ATE) it drops from 35 raw schools to 19.5 effective clusters and 14.0 in Kish ESS ATE, while among controls (e approaching 1, ATT) roughly 27,700 school-cohorts collapse to 1.4 effective schools in HGB and 1.3 in Logit." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figure 11</strong> — Panel A: SIES access gap by horizon, sample, and design with analytical CRV1 95% intervals (for reference); the 1-year 2016–2025 early warning (−5.45 pp, identical in Python, R, and Julia) shrinks and crosses zero when restricted to the common 2016–2024 sample (−3.88 pp), under the standard 2-year window (−2.75 pp), when comparing each school against itself (DiD −3.03 pp; Sun–Abraham −1.29 pp), and under flexible PLR adjustment (−1.56 pp). Panel B: Kish effective support separated by group, showing positivity failure in both tails—treated D2 toward e → 0 (35 → 19.5 → 13.98 ATE) and controls toward e → 1 (~27,700 → 1.37 ATT in HGB; 1.34 in Logit).
    <span class="figure-source">Source: author's calculations based on MINEDUC School Enrollment (2004–2026) and SIES (2007–2026).</span>
    <span class="figure-data">
      <a href="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026.csv' | relative_url }}">Data table (CSV)</a> ·
      <a href="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-en-light-desktop.png' | relative_url }}">Light PNG</a> ·
      <a href="{{ '/assets/images/tesis-series-2026/fig-p4-sies-horizon-and-dml-2026-en-dark-desktop.png' | relative_url }}">Dark PNG</a>
    </span>
  </figcaption>
</figure>

## What I learned, and what remains

The three spoonfuls leave a sober picture. **First, over the standard two-year window (2016–2024), higher-education access after losing a high school shows small differences indistinguishable from zero** (−2.43 points in repeated cohorts; −2.75 in cross-sectional regression); the one-year early warning through 2025 (−5.45 points) combines six recent 2025 schools (58% of the jump) with the horizon effect (42%), shrinks under flexible PLR adjustment (−1.56), and does not hold up under within-school comparisons where the event study rejects parallel trends. **Second, no institutional subtype explains the gap alone**: the initial signal at accredited institutions (−5.67 points) reflects their near-total coverage of the system, without proving individual substitutions. **Third, persistence and qualifications show descriptive historical differences but wide imprecision in modern cohorts**; DR-DiD proved non-estimable, and positivity collapse in both tails grounds the retirement of IPW/AIPW and CATE/BLP/GATE with data through SIES 2026. **Causal identification remains open.** <!-- CLAIM: P4-16 -->

What remains is concrete: waiting for SIES 2027 to observe the 2025 cohort without right-censoring at two years, validating individual links, and measuring school covariates before pre-closure hollowing-out. For education policy, **if closing high schools arrive already hollowed out and the small number of modern cases prevents isolating postsecondary effects, the useful question moves earlier on the calendar: where is enrollment decline accumulating today, and which underused public campuses could support their communities before pulling down the shutters?** That territorial map opens part V of the series, focused on school hollowing-out and public adaptive reuse toward care.

*Revision note (2026-12-13):* revised edition fixing new cohort definitions, mature windows through SIES 2026, cross-engine verification in Python, R, and Julia, and retirement of propensity-weighting estimators for lack of support (earlier preliminary figures are not comparable; the Spanish podcast reflects the 2026-10-17 edition). <!-- CLAIM: P4-17 -->

## References

[^bross2023]: Bross, Whitney, Douglas N. Harris, and Lihan Liu. 2023. ["The Effects of Performance-Based School Closure and Restart on Student Performance."](https://doi.org/10.1016/j.econedurev.2023.102368) *Economics of Education Review* 94: 102368. [Scholar](https://scholar.google.com/scholar_lookup?title=The+effects+of+performance-based+school+closure+and+restart+on+student+performance&doi=10.1016%2Fj.econedurev.2023.102368)

[^chernozhukov2018]: Chernozhukov, Victor, Denis Chetverikov, Mert Demirer, Esther Duflo, Christian Hansen, Whitney Newey, and James Robins. 2018. ["Double/Debiased Machine Learning for Treatment and Structural Parameters."](https://doi.org/10.1111/ectj.12097) *The Econometrics Journal* 21 (1): C1–C68. [Scholar](https://scholar.google.com/scholar_lookup?title=Double%2Fdebiased+machine+learning+for+treatment+and+structural+parameters&doi=10.1111%2Fectj.12097)

[^mineduc-matricula]: Chilean Ministry of Education. n.d. "Student-level enrollment." Open Data Portal. <https://datosabiertos.mineduc.cl/matricula-por-estudiante-2/>. Local extracts and transformations for this revision are documented in its protocol; the portal does not itself certify those files.

[^elacqua2012]: Elacqua, Gregory, Matías Martínez, Humberto Santos, and Daniela Urbina. 2012. ["School Closures in Chile: Access to Quality Alternatives in a School Choice System."](http://www.scielo.cl/pdf/ede/v39n2/art05.pdf) *Estudios de Economía* 39 (2): 179–202. [DOI](https://doi.org/10.4067/S0718-52862012000200005) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closures+in+Chile%3A+Access+to+quality+alternatives+in+a+school+choice+system&doi=10.4067%2FS0718-52862012000200005)

[^gelmanstern2006]: Gelman, Andrew, and Hal Stern. 2006. ["The Difference Between ‘Significant’ and ‘Not Significant’ is not Itself Statistically Significant."](https://doi.org/10.1198/000313006X152649) *The American Statistician* 60 (4): 328–331. [Scholar](https://scholar.google.com/scholar_lookup?title=The+Difference+Between+%E2%80%9CSignificant%E2%80%9D+and+%E2%80%9CNot+Significant%E2%80%9D+is+not+Itself+Statistically+Significant&doi=10.1198%2F000313006X152649)

[^grau2018]: Grau, Nicolás, Daniel A. Hojman, and Alejandra Mizala. 2018. ["School Closure and Educational Attainment: Evidence from a Market-Based System."](http://www.econ.uchile.cl/uploads/publicacion/b5a96b0864935586496a4959e10220c588993d2b.pdf) *Economics of Education Review* 65: 1–17. [DOI](https://doi.org/10.1016/j.econedurev.2018.05.003) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closure+and+educational+attainment%3A+Evidence+from+a+market-based+system&doi=10.1016%2Fj.econedurev.2018.05.003)

[^sies-datos]: Higher Education Information Service (SIES). n.d. "Bases de datos de estudiantes matriculadas y matriculados en Educación Superior en Chile" and "Base de datos de estudiantes tituladas y titulados en Educación Superior en Chile". Mi Futuro, Chilean Ministry of Education. <https://www.mifuturo.cl/bases-de-datos-de-matriculados/>; <https://www.mifuturo.cl/bases-de-datos-titulados/>. Local enrollment and awards extracts used here are documented separately.

[^holm1979]: Holm, Sture. 1979. "A Simple Sequentially Rejective Multiple Test Procedure." *Scandinavian Journal of Statistics* 6 (2): 65–70. <https://www.jstor.org/stable/4615733>.

[^kim2024]: Kim, Jeonghyeok. 2024. ["The Long Shadow of School Closures: Impacts on Students’ Educational and Labor Market Outcomes."](https://doi.org/10.26300/AX4M-3Z14) EdWorkingPaper 24-963, Annenberg Institute at Brown University. Working paper, not a peer-reviewed journal article. [Scholar](https://scholar.google.com/scholar_lookup?title=The+Long+Shadow+of+School+Closures%3A+Impacts+on+Students%27+Educational+and+Labor+Market+Outcomes&doi=10.26300%2FAX4M-3Z14)

[^kish1965]: Kish, Leslie. 1965. [*Survey Sampling*](https://www.wiley.com/en-us/Survey+Sampling-p-9780471109495). New York: John Wiley & Sons.

[^larsen2020]: Larsen, Matthew F. 2020. ["Does Closing Schools Close Doors? The Effect of High School Closings on Achievement and Attainment."](https://doi.org/10.1016/j.econedurev.2020.101980) *Economics of Education Review* 76: 101980. [Scholar](https://scholar.google.com/scholar_lookup?title=Does+closing+schools+close+doors%3F+The+effect+of+high+school+closings+on+achievement+and+attainment&doi=10.1016%2Fj.econedurev.2020.101980)

[^mackinnonwebb2017]: MacKinnon, James G., and Matthew D. Webb. 2017. ["Wild Bootstrap Inference for Wildly Different Cluster Sizes."](https://doi.org/10.1002/jae.2508) *Journal of Applied Econometrics* 32 (2): 233–254. [Scholar](https://scholar.google.com/scholar_lookup?title=Wild+Bootstrap+Inference+for+Wildly+Different+Cluster+Sizes&doi=10.1002%2Fjae.2508)

[^mackinnonwebb2018]: MacKinnon, James G., and Matthew D. Webb. 2018. ["The Wild Bootstrap for Few (Treated) Clusters."](https://doi.org/10.1111/ectj.12107) *The Econometrics Journal* 21 (2): 114–135. [Scholar](https://scholar.google.com/scholar_lookup?title=The+wild+bootstrap+for+few+%28treated%29+clusters&doi=10.1111%2Fectj.12107)

[^roth2023]: Roth, Jonathan, Pedro H. C. Sant’Anna, Alyssa Bilinski, and John Poe. 2023. ["What’s Trending in Difference-in-Differences? A Synthesis of the Recent Econometrics Literature."](https://arxiv.org/pdf/2201.01194) *Journal of Econometrics* 235 (2): 2218–2244. Methodological reference on parallel trends, not an empirical test of those trends here. [DOI](https://doi.org/10.1016/j.jeconom.2023.03.008) · [Scholar](https://scholar.google.com/scholar_lookup?title=What%E2%80%99s+trending+in+difference-in-differences%3F+A+synthesis+of+the+recent+econometrics+literature&doi=10.1016%2Fj.jeconom.2023.03.008)

[^santannazhao2020]: Sant’Anna, Pedro H. C., and Jun Zhao. 2020. ["Doubly Robust Difference-in-Differences Estimators."](https://doi.org/10.1016/j.jeconom.2020.06.003) *Journal of Econometrics* 219 (1): 101–122. Reference for a method evaluated for feasibility; it produced no effect estimate here. [Scholar](https://scholar.google.com/scholar_lookup?title=Doubly+robust+difference-in-differences+estimators&doi=10.1016%2Fj.jeconom.2020.06.003)

[^sunabraham2021]: Sun, Liyang, and Sarah Abraham. 2021. ["Estimating Dynamic Treatment Effects in Event Studies with Heterogeneous Treatment Effects."](https://doi.org/10.1016/j.jeconom.2020.09.006) *Journal of Econometrics* 225 (2): 175–199. [Scholar](https://scholar.google.com/scholar_lookup?title=Estimating+dynamic+treatment+effects+in+event+studies+with+heterogeneous+treatment+effects&doi=10.1016%2Fj.jeconom.2020.09.006)
