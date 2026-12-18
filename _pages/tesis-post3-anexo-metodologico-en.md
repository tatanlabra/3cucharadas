---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Part III annex: definitions, coverage, design reconciliation, and 2026 replication"
description: "Methodological specification, 2004–2026 coverage, sample and DiD design reconciliation, replication in Python, R, and Julia, and sensitivity analysis for part III."
permalink: /datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/anexo-metodologico/
ref: tesis-post3-anexo-metodologico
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

{% include thesis-series-nav.html current=3 %}

The [main article]({{ '/en/datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/' | relative_url }}) presents the findings and their limits in plain language. This annex documents exact definitions, 2004–2026 national panel coverage, sample and difference-in-differences reconciliation, computational replication in Python, R, and Julia, and sensitivity tests. Every estimate in this review is descriptive: neither agreement across statistical packages nor adding controls establishes a causal effect.

## What an event represents and institutional context

I call **G the first year in which the school of origin no longer records enrollment**. An episode in G identifies a loss of provision inferred from Ministry of Education administrative records, not a legal closure decree. The historical era (2005–2015) classifies episodes by disappearance without observed reappearance through 2025 plus a review of student flows; the modern era (2016–2024 in the frozen baseline figures, extended through G = 2025 with Official 2026 Enrollment) additionally incorporates annual information on school status and identity.

Beyond the change in documentary rule, the 2016 cutoff coincides with implementation of **Law 20.845 (School Inclusion Law)** and the gradual rollout of the **School Admission System (SAE)**, altering enrollment conditions and competition among establishments. For both reasons, the eras are neither pooled as a homogeneous exposure nor interpreted as a time trend. The historical classification uses information from after G and could not have been applied in real time.

The broader rule (D1) and the flow-screened rule (D2) evaluate sensitivity to multiple versions of the event. In the historical inventory both rules select the same episodes; in the modern era D2 excludes code disappearances where concentrated student transfers point to administrative continuity or a disguised merger.

Chilean literature on school closures and student mobility (Grau et al. 2018) and nearby alternatives for vulnerable families (Elacqua et al. 2012) provides context, but does not identify the contrast in this series.

## Population and primary matched design

The unit of observation in the matched design is a **student–cohort observation**, with baseline enrollment at the school of origin in G−1. Because the same individual can enter more than one cohort across the panel, cumulative counts represent student–cohort observations rather than necessarily unique individuals. Ambiguous baseline assignments are excluded from matching while preserving their coverage diagnostics.

| Decision | Primary matched comparison |
|---|---|
| Matching characteristics | Event year, region, administrative sector, rurality, education code, grade, gender, and baseline age. |
| Minimum support in figures through 2024 | At least one treated student and five controls per cell, with one treated school and two control schools (computational thresholds, not identification guarantees). |
| Control selection (through 2024) | Prior eligibility screening and deterministic cap of twenty controls per treated student. |
| Local exposure | Exclusion of controls in the same municipality and education level; reincorporation is evaluated as a sensitivity. |
| Subsequent closures | A control school's own event within the outcome window excludes it based on the event inventory and calendar, not student outcomes. |
| Weighting | Within each era, each cell is weighted by treated students with a classifiable outcome. Equal weighting across cohorts forms a separate sensitivity. |
{: .table--compact .table--scroll}

Failing to find a comparable cell narrows the effective population addressed by the contrast. International literature does not fix a universal sign either: Engberg et al. (2012) observe an initial attendance drop that fades with no adverse effects in receiving schools; Brummet (2014) documents modest costs in receiving schools; and Beuchert et al. (2018) record short-term losses after consolidations in Denmark. None of these studies validates the matching design in this series.

## Two outcomes that are not interchangeable

| Outcome | Starting population (G−1) | Subsequent observation | What it does not establish |
|---|---|---|---|
| Lack of observed grade progression | First grade of primary through second year of secondary school | In G+1 no linkable enrollment exists, or the interpretable grade falls below baseline plus two grade levels. | Does not on its own separate actual grade retention, loss of coverage, or other trajectories. |
| Two years without observed enrollment | First grade of primary through first year of secondary school | Absence of any linkable record in both G+1 and G+2. | Does not establish school dropout. |
{: .table--compact .table--scroll}

When enrollment exists in G+1 but the grade is ambiguous or discordant, progression remains unclassified and is evaluated through partial-identification bounds. In the second outcome, any linkable enrollment in either G+1 or G+2 confirms recorded continuity.

For longitudinal person linkage, Chile also presents an important institutional blind spot: migrant students who enter with a **Provisional School Identifier (IPE)** and later regularize their status with a national **RUT** can experience an administrative linkage break that appears as enrollment absence even though they remain in school. The public anonymized panel does not permit auditing the exact share of IPE-to-RUT transitions by treatment arm, reinforcing that administrative absence must be read as a follow-up signal rather than verified dropout.

## Uncertainty and missing data

The primary matched contrast compares adjusted post-event levels; it is not a difference-in-differences estimate. Its uncertainty is computed via 9,999 positive school-level multiplier resamples, assigning the same random weight to every appearance of each establishment. Clustering by school accounts for within-school correlation, but does not correct selection or measurement error.

The four primary two-year aggregates (two outcomes across two eras) form a family with nominal **98.75%** intervals. Annual intervals and the complementary one-year early-warning alert use descriptive nominal **95%** intervals. An interval including zero does not prove equivalence between groups.

**Partial-identification bounds** (Manski 2003) answer a different question from confidence intervals: they delimit the set of values compatible with missing information by assigning unknown cases to their logical extremes over a fixed baseline population before excluding those cases. Because of that difference in baseline population, bounds need not enclose point estimates computed on classifiable cases.

## Complementary checks from the panel through 2024

The prior continuity indicator compares enrollment between G−2 and G−1 on a different starting population without statistical adjustment: it supplies a descriptive pre-event signal, but neither identifies anticipation nor corrects the main estimate.

{% assign reset_figure = site.data.tesis_reset_figures["post3-anticipation-persistent_nonenrollment_two_years-historical"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset/anticipation" %}

{% assign reset_figure = site.data.tesis_reset_figures["post3-anticipation-persistent_nonenrollment_two_years-modern"] %}
{% include thesis-reset-figure.html figure=reset_figure base="/assets/images/tesis-post3/scientific-reset/anticipation" %}

The symmetric cross-generation diagnosis compares cohorts starting in G−4 and G−1 over equivalent horizons. Bounds and equal-weight sensitivities from the panel through 2024 are summarized below (in percentage points):

| Question and population (panel through 2024) | 2005–2015 | 2016–2024 (or 2016–2023 with G+2) | Permitted reading |
|---|---:|---:|---|
| Lack of progression with unknown grade, fixed baseline population | +6.00 to +12.90 | +3.02 to +7.19 | Missing-information bounds, without a dedicated statistical interval. |
| True non-schooling outside the panel, fixed baseline population | −2.82 to +4.76 | −1.76 to +2.89 | Both signs are compatible; absence of a record does not equal dropout. |
| Equal weight per cohort: lack of progression | +10.09 | +5.06 | Point sensitivity without a dedicated interval. |
| Equal weight per cohort: two years without a record | +2.08 | +0.88 | Point sensitivity without a dedicated interval. |
{: .table--compact .table--scroll}

In the matched diagnosis across symmetric generations, the historical era begins in 2008 so that the prior generation is observed in full. The first interval uses 9,999 school-level multipliers and the second incorporates two-way school-and-student dependence via an asymptotic approximation (both nominally 95%, retaining a weak-precision warning for the second):

| Outcome and era | Cross-generation DiD (pp) | School interval | School-and-student interval |
|---|---:|---:|---:|
| Lack of progression, 2008–2015 | +4.36 | +2.07 to +8.60 | +0.90 to +7.81 |
| Lack of progression, 2016–2024 | +0.40 | −1.74 to +2.50 | −1.78 to +2.58 |
| Two years without a record, 2008–2015 | +0.45 | −0.30 to +1.23 | −0.31 to +1.20 |
| Two years without a record, 2016–2023 | +0.28 | −0.47 to +1.14 | −0.49 to +1.05 |
{: .table--compact .table--scroll}

Broadening modern classification from D2 to D1 in the panel through 2024 shifts full-sample contrasts from +4.98 to +1.88 points for lack of progression and from +1.13 to +0.33 for two years without a record. On the common subset both criteria yield exactly +4.96 and +1.11 mechanically because they share exposure and outcome. Matched variants with local controls and three of four receiving-school filters remain withheld to protect small groups; withholding a result implies neither nullity nor robustness, and filtering by receiving school selects on a post-event condition.

### Attendance and grades among observed students

In complete cases (students with valid records in both G−1 and G+1 in the panel through 2024), observation rates are reported in five-point bands to prevent reconstructing small groups: 65–70% among historically treated pupils versus 85–90% in controls, and 70–75% versus 90–95% in the modern era. That selection prevents generalizing results to the entire baseline cohort.

| Measure conditioned on observation | 2005–2015, difference [95% CI] | 2016–2024, difference [95% CI] | Unit |
|---|---:|---:|---|
| Attendance | −0.31 [−0.73; +0.12] | −2.13 [−4.89; −0.08] | Attendance percentage points. |
| Grade-point average | −0.092 [−0.114; −0.068] | −0.041 [−0.093; +0.014] | Points on the 1–7 scale. |
{: .table--compact .table--scroll}

Attendance variants excluding zeros are suppressed due to a small group. Subwindows before, overlapping, and after the pandemic provide exploratory context without a formal cross-period contrast.

## Longitudinal coverage, pre-event balance, and school reconciliation (2004–2026)

All metrics below are strictly public aggregates, with no personal identifiers and no cell counts between one and nine students or schools in analytical breakdowns.

- **Deduplicated longitudinal coverage (2004–2026):** the national panel compiles **83.18 million** deduplicated student-year rows (83,176,078 records) corresponding to **10.12 million** unique individuals in the administrative registry (10,116,248 aggregated identifiers). The official 2015–2026 school directory totals 196,657 school-year records with zero duplicate keys.
- **Territorial harmonization of Ñuble:** **21 municipalities** were harmonized across the 2018–2019 transition, consolidating a balanced panel of 346 municipalities from 2015 through 2026.
- **Exact common support (8 baseline variables):** in 2005–2015, 65,498 of 68,738 treated observations enter support alongside 6,873,068 controls; in 2016–2025, 11,443 of 11,568 treated observations enter support alongside 4,137,826 controls.
- **Exact reconciliation of modern D2 schools (135 → 134 → 133 → 132):** the modern D2 universe with eligible trajectories covers **135 schools** across 83 municipalities (11,568 treated student–cohort observations—not necessarily unique individuals—versus 19,404,019 clean control observations); **134 schools** have at least one student with classifiable progression and enter the fixed-effects models (one school lacks unambiguous grades); **133 schools** survive exact eight-variable matching and the age 5–22 filter in the 2016–2025 extension; and **132 schools** simultaneously have prior cohorts observed at g − 2 and g − 3 for the common-sample ladder (70,916 school–cohort observations and 11,215 treated students with valid progression).
- **Effective cluster size:** because enrollment is heavily concentrated in a few larger schools, the Kish effective cluster size—computed as the squared sum of weights divided by the sum of squared weights—equals **≈ 46 effective schools (Kish)** (46.23 exact). Inference therefore complements clustered standard errors with *wild cluster bootstrap* resampling (MacKinnon and Webb 2017; Webb 2023). Annual breakdowns with fewer than ten treated schools are omitted under statistical disclosure rules.

| Baseline variable (modern D2 universe, 2016–2025) | Standardized mean difference (SMD) | Balance reading |
|---|---:|---|
| School size | −1.1107 | Strong asymmetry: closing schools are much smaller. |
| Prior 1-year conditional repetition (G−2 to G−1) | +0.4411 | Substantive pre-event imbalance even restricted to pupils enrolled in both years. |
| Rurality | −0.1893 | Lower enrollment-weighted rural share in the treated universe. |
| Mean baseline age | +0.0723 | Reasonable balance in average age. |
| Female share | −0.0190 | Near-zero balance in sex composition. |
{: .table--compact .table--scroll}

## Official 2026 Enrollment extension and sample reconciliation

Integrating Official 2026 Enrollment adds **29 confirmed closures** in cohort G = 2025 under both D1 and D2 (zero schools filtered out by the flow rule). For 2026, the open official MINEDUC school directory lists 63 provisional non-active schools relative to the 2025 directory (46 with closed status code 3, 12 with recess code 2, and ≤ 9 in other non-active statuses or absent from the 2026 directory; 58 when additionally requiring positive 2025 enrollment and presence in the 2026 directory; all these counts refer to open-directory establishments and never to students). Those provisional episodes do not enter as confirmed closures because they still lack a subsequent confirmation window. Among panel control schools, the 2025–2026 exit rate was 0.349%, well below our 5% operational contamination threshold.

| Matched contrast (Official 2026 Enrollment extension) | Estimate (pp) | Treated / control rate (%) | Confidence interval | Schools / treated obs. |
|---|---:|---:|---:|---:|
| Modern lack of progression (2016–2025) | +5.92 | 13.61 / 7.69 | +3.29 to +8.53 (98.75% CI) | 133 / 11,169 |
| Lack of progression, provisional cohort G = 2025 | +11.58 | 16.95 / 5.37 | +4.55 to +17.73 (95% CI) | 15 / 1,522 |
| Two years without observed enrollment (2016–2024) | +1.26 | 3.25 / 1.99 | +0.26 to +2.50 (98.75% CI) | 118 / 8,792 |
| Two years without enrollment, uncensored cohort G = 2024 | +2.87 | 6.28 / 3.41 | −1.51 to +7.81 (95% CI) | 13 / 557 |
| Early-warning 1-year non-enrollment alert (2016–2025, secondary) | +3.25 | 6.08 / 2.83 | +1.32 to +5.22 (95% CI) | 133 / 10,204 |
| Early-warning 1-year alert, provisional cohort G = 2025 | +8.93 | 12.39 / 3.46 | +1.70 to +14.84 (95% CI) | 15 / 1,412 |
{: .table--compact .table--scroll}

**Weight of the provisional G = 2025 cohort.** Cohort G = 2025 accounts for 1,522 treated observations (13.6% of the 2016–2025 aggregate) across 15 schools and registers +11.58 percentage points; because it relies solely on the 2026 enrollment file, any late enrollment still appears as a missing link. Without that provisional cohort, the modern 2016–2024 contrast sits near +5.0 points.

**Reconciliation of treated observations between the figures through 2024 and the 2026 extension.** The arithmetic sum of treated observations in the figures through 2024 plus the newly added cohort falls short of the 2026 extension total (+405 observations in lack of progression 2016–2024 and +356 in two years without enrollment 2016–2023):

| Outcome and common window | Figures through 2024 | 2026 extension (same window) | Difference | Added cohort | Extension total |
|---|---:|---:|---:|---:|---:|
| Lack of progression (2016–2024 + G = 2025) | 9,242 | 9,647 | +405 | +1,522 | 11,169 |
| Two years without enrollment (2016–2023 + G = 2024) | 7,879 | 8,235 | +356 | +557 | 8,792 |
{: .table--compact .table--scroll}

The difference arises from three exact changes in the matching procedure of the 2026 extension: (1) every treated cell with at least one control is matched instead of enforcing the minimum filter of five controls and two control schools used in the figures through 2024; (2) the cap of twenty controls per treated student is removed and students with prior exposure who were previously excluded are retained; and (3) matching runs on the updated 2004–2026 enrollment panel.

### Dual metric (1 year vs. 2 years) and empirical re-entry

The one-year non-enrollment alert (G+1) enables monitoring through G = 2025 without censoring its second year, but it does not replace the primary criterion of two consecutive years. Empirical tracking of students who did not appear enrolled in G+1 shows high re-entry rates in G+2:

| Era evaluated | Absent in G+1 (treated) | Re-enrolled in G+2 (treated) | Treated re-entry (%) | Control re-entry (%) | Overall re-entry (%) |
|---|---:|---:|---:|---:|---:|
| Historical (2005–2015) | 5,898 | 2,669 | 45.25 | 42.83 | 42.89 |
| Modern (2016–2024) | 456 | 161 | 35.31 | 25.64 | 25.69 |
{: .table--compact .table--scroll}

In the modern era, 35.3% of exposed students absent in the first year (25.7% overall) reappear enrolled the following year; in the historical era the rate reaches 45.3% among exposed students and 42.9% overall (42.89% exact). Treating a single-year absence as prolonged disengagement would severely overstate loss of continuity.

## Computational replication in Python, R, and Julia

To verify that contrasts with Official 2026 Enrollment do not depend on a specific library, I replicated the student-weighted **school–cohort fixed-effects model** (controls: mean age, female share, mean grade, and log school size; fixed effects: cohort–region and sector–rurality) across three independent environments: Python 3.12 (*pyfixest* 0.70.1 and *wildboottest* 0.3.2), R 4.6.2 (*fixest* 0.14.2), and Julia 1.10.12 (*FixedEffectModels.jl*). *Wild cluster bootstrap* inference uses six-point weights (Webb 2023) suited to unequal cluster sizes (MacKinnon and Webb 2017), executed via the score-based Frisch–Waugh–Lovell residual fallback path (1,999 replications in Python and R; 4,999 replications in Julia).

| School–cohort estimand (2016–2025 / 2016–2024) | Python (pp) | R (pp) | Julia (pp) | SE CRV1 (pp) | Max diff (pp) | WCB p (Py / R / Jl) |
|---|---:|---:|---:|---:|---:|---|
| Lack of progression 2016–2025 (school cluster; N = 71,596) | +4.2176 | +4.2176 | +4.2176 | 0.9559 | 0.0000 | ≤ 0.0005 / ≤ 0.0005 / ≤ 0.0002 |
| Lack of progression 2016–2025 (municipal cluster; N = 71,596) | +4.2176 | +4.2176 | +4.2176 | 0.9604 | 0.0000 | ≤ 0.0005 / ≤ 0.0005 / ≤ 0.0002 |
| 1-year non-enrollment alert 2016–2025 (school cluster; N = 71,607) | +2.7499 | +2.7499 | +2.7499 | 0.8861 | 0.0000 | 0.0010 / 0.0010 / 0.0006 |
| Two years without enrollment 2016–2024 (school cluster; N = 64,626) | +1.4285 | +1.4285 | +1.4285 | 0.6048 | 0.0000 | 0.0080 / 0.0110 / 0.0084 |
{: .table--compact .table--scroll}

All three programs produce identical coefficients and CRV1 standard errors to four decimal places (max diff 0.0000). The p-values ≤ 0.0005 (Python and R) and ≤ 0.0002 (Julia) represent the minimum achievable with 1,999 and 4,999 replications, respectively. For lack of progression, the 95% interval is +2.34 to +6.09 pp with school clustering and +2.34 to +6.10 pp with municipal clustering (two-way school-and-municipality clustering in R preserves +4.2176 pp). As a historical reference (2005–2015, N = 60,025 and 60,028 school–cohorts, 1,056 and 1,057 treated observations), Python and R agree on +8.84 pp for lack of progression (SE 2.01 pp, WCB p ≤ 0.0005) and +2.14 pp for two years without enrollment (SE 0.39 pp, WCB p ≤ 0.0005). This agreement validates computational implementation, not causal identification.

## Reconciling the DiD designs, common-sample ladder, and local controls

An apparent contradiction between the internal fixed-effects DiD (+3.32 pp, with a +0.95 pp placebo) and the matched cross-generation DiD (+0.40 pp) resolves once the subtracted variables are inspected:

- **What the +3.32 pp internal DiD subtracted:** it subtracted the **prior 1-year conditional grade-repetition rate (G−2 to G−1)**, restricted to students enrolled with valid grades in both years (excluding system absences by construction; common-sample weighted mean of 5.06% in treated schools versus 2.85% in controls; fixed-effects placebo of **+0.95 pp**, SE 0.32, 95% CI +0.33 to +1.57, WCB p = 0.005, N = 71,502).
- **What the primary outcome measures:** it measures **2-year lack of progression (G−1 to G+1) including absence from the register** (common-sample weighted mean of 13.73% versus 7.38%).
- **What happens when subtracting the same 2-year outcome in prior cohorts of the same schools:** in strictly earlier cohorts g − 2 (follow-up G−3 to G−1; means 13.38% versus 8.07%) and g − 3 (follow-up G−4 to G−2; means 13.49% versus 8.59%), the fixed-effects placebo already reaches **+2.65 pp** (SE 0.75, WCB p ≤ 0.0005, N = 71,249, 134 D2) and **+2.18 pp** (SE 0.83, WCB p = 0.0135, N = 71,045, 132 D2), respectively. Subtracting that comparable prior gap brings the estimate down to **+1.57 pp** at g − 2 (95% CI −0.29 to +3.43, WCB p = 0.1085) and **+2.01 pp** at g − 3 (95% CI −0.10 to +4.13, WCB p = 0.0720), aligned with the within-school event study (+1.42 pp) and the matched DiD (+0.40 pp).

To rule out sample shifts across specifications as the driver of this decline, the table below presents the **five-step ladder on the exact common sample** (N = 70,916 school–cohort observations, 9,059 schools, 132 D2 schools, and 11,215 treated students with valid progression):

| Step on common sample (N = 70,916; 132 D2 schools) | Gap (pp) | SE CRV1 (pp) | 95% CI (pp) | WCB p | RV_q=1 (Cinelli–Hazlett) |
|---|---:|---:|---:|---:|---:|
| 1. Unadjusted raw difference | +6.35 | — | — | — | — |
| 2. School–cohort fixed effects (level) | +4.20 | 0.96 | +2.32 to +6.07 | ≤ 0.0005 | 4.51% |
| 3. FE minus 1-year conditional repetition (G−2 to G−1) | +3.27 | 0.97 | +1.37 to +5.16 | ≤ 0.0005 | 3.49% |
| 4. FE minus 2-year lack of progression at g − 2 | +1.56 | 0.96 | −0.32 to +3.43 | 0.1295 | 1.70% |
| 5. FE minus 2-year lack of progression at g − 3 | +2.01 | 1.08 | −0.10 to +4.13 | 0.0730 | 1.94% |
{: .table--compact .table--scroll}

In the full sample, steps 2 and 3 correspond to +4.22 pp (134 D2) and +3.32 pp (134 D2, N = 71,494, RV_q=1 = 3.55%). Cinelli and Hazlett (2020) robustness values—which quantify how much residual variance of treatment and outcome an omitted confounder would have to explain to bring the estimate to zero—drop from 4.51% in levels to just 1.70%–1.94% once the same prior outcome is netted out, illustrating that alongside an observed imbalance as steep as school size (SMD −1.11), relatively modest unobserved factors suffice to push the differenced contrasts to zero.

**Sensitivity to local controls (SUTVA in the fixed-effects model).** Reincorporating all schools in the same municipality and level within the school–cohort fixed-effects model (a distinct design from exact matching, whose local-control variants remain withheld due to small cells; N = 86,105 school–cohorts, 9,134 schools, 134 treated observations) leaves 2016–2025 lack of progression at **+4.04 pp** (SE 0.97; 95% CI +2.14 to +5.93; WCB p ≤ 0.0005; RV_q=1 = 4.27%). The no-interference assumption (SUTVA) encompasses both spillovers across neighboring schools—tested here—and absence of multiple versions of treatment, assessed through the D1 versus D2 contrast.

## Within-school D2 event study and pre-trend sensitivity

To compare cohorts within the same D2 establishments, I estimated a cohort-weighted event study in R (*fixest*) (Sun and Abraham 2021; N = 131,126 school–cohort observations) setting the reference period at **g = −2**, the **last cohort whose follow-up ends before G** (starts in G−3 and is evaluated in G−1). Cohort g = −1 starts in G−2 and is observed in year G, already without its school, so it counts as **exposed** rather than prior anticipation; cohort g = 0 starts in G−1 and is evaluated in G+1.

| Period relative to closure (reference g = −2) | Coefficient (pp) | Standard error (pp) | p-value | Design reading |
|---|---:|---:|---:|---|
| g = −5 | −1.11 | 0.53 | 0.0374 | Strictly pre-event period; drift relative to g = −2. |
| g = −4 | −0.69 | 0.55 | 0.2119 | Strictly pre-event period. |
| g = −3 | −0.73 | 0.45 | 0.1061 | Strictly pre-event period. |
| g = −2 | 0.00 | — | — | Last cohort whose follow-up ends before G (in G−1). |
| g = −1 | +2.02 | 0.87 | 0.0208 | Observed in year G, already without its school (counts as exposed). |
| g = 0 | +1.42 | 0.81 | 0.0806 | Closure cohort (follow-up in G+1); 95% CI from −0.17 to +3.01 pp. |
{: .table--compact .table--scroll}

The **joint Wald test** across the three strictly pre-event periods (g = −5, −4, and −3) yields a chi-squared statistic of 6.73 with 3 degrees of freedom (p = 0.0812). Although individual drift rests mainly on g = −5 (p = 0.0374), pre-event coefficients rise by roughly +0.33 to +0.37 points per period up to g = −2 alongside the pre-closure enrollment collapse documented in part II; projecting that slope into g = 0 accounts for about +0.7 of the +1.42 points estimated.

Because the conventional interval at g = 0 (−0.17 to +3.01 pp; p = 0.0806) **already includes zero**, the pre-trend sensitivity diagnostic inspired by Rambachan and Roth (2023) **leaves no positive deviation margin** that survives without crossing zero. The table below retains the full grid of the **plug-in relative-magnitudes diagnostic** (strictly diagnostic: it does not replace full formal *HonestDiD* ARP/FLCI inference for positive values of Mbar). The maximum plug-in pre-trend jump between adjacent periods is 0.73 pp (at g = −3), while the +1 SE bound was computed as the absolute magnitude of g = −5 plus its standard error (1.1086 + 0.5325 = 1.64 pp):

| Parameter Mbar | Plug-in range (pp) | +1 SE range on g = −5 (pp) | Excludes zero? |
|---:|---:|---:|---|
| 0.00 (conventional CI) | −0.17 to +3.01 | −0.17 to +3.01 | No |
| 0.25 | −0.54 to +3.38 | −0.99 to +3.83 | No |
| 0.50 | −0.90 to +3.74 | −1.81 to +4.65 | No |
| 1.00 | −1.62 to +4.46 | −3.45 to +6.30 | No |
| 2.00 | −3.08 to +5.92 | −6.74 to +9.58 | No |
{: .table--compact .table--scroll}

## Unadjusted Manski bounds versus extreme imputation under fixed effects

In the 2016–2025 extension, two ambiguous-grade exercises targeting different estimands are kept explicitly separate:

1. **Unadjusted Manski (2003) bounds:** on the student-weighted raw difference (+6.35 pp), assigning every ambiguous grade to its logical extremes delimits the identified set **[+4.85, +8.62] percentage points** (+4.8532 to +8.6162 pp). The lower bound (+4.85) exceeds the conditional fixed-effects estimate (+4.22) precisely because it bounds the raw unadjusted estimand, not the covariate-adjusted regression. This calculation yields the endpoints of the identified set and does not include an Imbens and Manski (2004) confidence interval for the partially identified parameter.
2. **Extreme imputation scenarios under fixed effects:** imputing the same extremes inside the covariate-adjusted FE regression produces point coefficients between **+2.12 and +6.52 percentage points** (+2.1239 to +6.5233 pp; lower 95% CI endpoint at +0.29 and upper endpoint at +8.61). They measure sensitivity within the adjusted regression, but are not formal Manski bounds for that estimand.

**Consolidated epistemic ruling.** Considering ≈ 46 effective schools (Kish), steep pre-event imbalance in school size (SMD −1.11) and grade repetition (SMD +0.44; placebo +0.95 pp), prior placebos of the same two-year outcome (+2.18 to +2.65 pp), common-sample compression down to intervals crossing zero (+1.56 and +2.01 pp, alongside +0.40 in the matched DiD), and pre-event drift in the within-school event study (+1.42 pp at g = 0 with a conventional CI crossing zero), part III is classified strictly as **descriptive evidence under audited specifications**, with no authorization for causal claims.
{: .notice--info}

## Versions and statistical disclosure protection

This reconstruction is retrospective on a previously analyzed population: the protocol and its amendments make decisions auditable, but do not constitute an independent preregistration. Figures predating the methodological revision remain under custody and are not mixed with this edition.

Public downloads contain reviewed aggregates only, with zero personal identifiers (zero MRUN or RUT), no private paths, and no small cells reconstructible by subtracting related tables or analytical breakdowns of one to nine cases. Every privacy suppression preserves its reason and equals neither a zero nor an absence of statistical support.

## References

- Beuchert, Louise, Maria Knoth Humlum, Helena Skyt Nielsen, and Nina Smith. 2018. ["The Short-Term Effects of School Consolidation on Student Achievement: Evidence of Disruption?"](https://doi.org/10.1016/j.econedurev.2018.05.004) *Economics of Education Review* 65: 31–47. [Scholar](https://scholar.google.com/scholar_lookup?title=The+short-term+effects+of+school+consolidation+on+student+achievement%3A+Evidence+of+disruption%3F&doi=10.1016%2Fj.econedurev.2018.05.004)
- Brummet, Quentin. 2014. ["The Effect of School Closings on Student Achievement."](https://doi.org/10.1016/j.jpubeco.2014.06.010) *Journal of Public Economics* 119: 108–124. [Scholar](https://scholar.google.com/scholar_lookup?title=The+effect+of+school+closings+on+student+achievement&doi=10.1016%2Fj.jpubeco.2014.06.010)
- Chilean Ministry of Education. n.d. "Student-level enrollment." Open Data Portal. <https://datosabiertos.mineduc.cl/matricula-por-estudiante-2/>. Local extracts and transformations are documented in the series protocol; the portal does not itself certify those files.
- Cinelli, Carlos, and Chad Hazlett. 2020. ["Making Sense of Sensitivity: Extending Omitted Variable Bias."](https://doi.org/10.1111/rssb.12348) *Journal of the Royal Statistical Society Series B (Statistical Methodology)* 82 (1): 39–67. [Scholar](https://scholar.google.com/scholar_lookup?title=Making+Sense+of+Sensitivity%3A+Extending+Omitted+Variable+Bias&doi=10.1111%2Frssb.12348)
- Elacqua, Gregory, Matías Martínez, Humberto Santos, and Daniela Urbina. 2012. ["School Closures in Chile: Access to Quality Alternatives in a School Choice System."](http://www.scielo.cl/pdf/ede/v39n2/art05.pdf) *Estudios de Economía* 39 (2): 179–202. [DOI](https://doi.org/10.4067/S0718-52862012000200005) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closures+in+Chile%3A+Access+to+quality+alternatives+in+a+school+choice+system&doi=10.4067%2FS0718-52862012000200005)
- Engberg, John, Brian Gill, Gema Zamarro, and Ron Zimmer. 2012. ["Closing Schools in a Shrinking District: Do Student Outcomes Depend on Which Schools Are Closed?"](https://doi.org/10.1016/j.jue.2011.10.001) *Journal of Urban Economics* 71 (2): 189–203. [Scholar](https://scholar.google.com/scholar_lookup?title=Closing+schools+in+a+shrinking+district%3A+Do+student+outcomes+depend+on+which+schools+are+closed%3F&doi=10.1016%2Fj.jue.2011.10.001)
- Grau, Nicolás, Daniel A. Hojman, and Alejandra Mizala. 2018. ["School Closure and Educational Attainment: Evidence from a Market-Based System."](http://www.econ.uchile.cl/uploads/publicacion/b5a96b0864935586496a4959e10220c588993d2b.pdf) *Economics of Education Review* 65: 1–17. [DOI](https://doi.org/10.1016/j.econedurev.2018.05.003) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closure+and+educational+attainment%3A+Evidence+from+a+market-based+system&doi=10.1016%2Fj.econedurev.2018.05.003)
- Imbens, Guido W., and Charles F. Manski. 2004. ["Confidence Intervals for Partially Identified Parameters."](https://www.cemmap.ac.uk/wp-content/uploads/2020/08/CWP0903.pdf) *Econometrica* 72 (6): 1845–1857. [DOI](https://doi.org/10.1111/j.1468-0262.2004.00555.x) · [Scholar](https://scholar.google.com/scholar_lookup?title=Confidence+Intervals+for+Partially+Identified+Parameters&doi=10.1111%2Fj.1468-0262.2004.00555.x)
- MacKinnon, James G., and Matthew D. Webb. 2017. ["Wild Bootstrap Inference for Wildly Different Cluster Sizes."](https://doi.org/10.1002/jae.2508) *Journal of Applied Econometrics* 32 (2): 233–254. [Scholar](https://scholar.google.com/scholar_lookup?title=Wild+Bootstrap+Inference+for+Wildly+Different+Cluster+Sizes&doi=10.1002%2Fjae.2508)
- Manski, Charles F. 2003. [*Partial Identification of Probability Distributions*](https://doi.org/10.1007/b97478). Springer. [Scholar](https://scholar.google.com/scholar_lookup?title=Partial+Identification+of+Probability+Distributions&doi=10.1007%2Fb97478)
- Rambachan, Ashesh, and Jonathan Roth. 2023. ["A More Credible Approach to Parallel Trends."](https://doi.org/10.1093/restud/rdad018) *The Review of Economic Studies* 90 (5): 2555–2591. [Scholar](https://scholar.google.com/scholar_lookup?title=A+More+Credible+Approach+to+Parallel+Trends&doi=10.1093%2Frestud%2Frdad018)
- Roth, Jonathan, Pedro H. C. Sant’Anna, Alyssa Bilinski, and John Poe. 2023. ["What’s Trending in Difference-in-Differences? A Synthesis of the Recent Econometrics Literature."](https://arxiv.org/pdf/2201.01194) *Journal of Econometrics* 235 (2): 2218–2244. [DOI](https://doi.org/10.1016/j.jeconom.2023.03.008) · [Scholar](https://scholar.google.com/scholar_lookup?title=What%E2%80%99s+trending+in+difference-in-differences%3F+A+synthesis+of+the+recent+econometrics+literature&doi=10.1016%2Fj.jeconom.2023.03.008)
- Sun, Liyang, and Sarah Abraham. 2021. ["Estimating Dynamic Treatment Effects in Event Studies with Heterogeneous Treatment Effects."](https://doi.org/10.1016/j.jeconom.2020.09.006) *Journal of Econometrics* 225 (2): 175–199. [Scholar](https://scholar.google.com/scholar_lookup?title=Estimating+dynamic+treatment+effects+in+event+studies+with+heterogeneous+treatment+effects&doi=10.1016%2Fj.jeconom.2020.09.006)
- Webb, Matthew D. 2023. ["Reworking Wild Bootstrap-Based Inference for Clustered Errors."](https://doi.org/10.1111/caje.12661) *Canadian Journal of Economics* 56 (3): 839–858. [Scholar](https://scholar.google.com/scholar_lookup?title=Reworking+wild+bootstrap%E2%80%90based+inference+for+clustered+errors&doi=10.1111%2Fcaje.12661)
