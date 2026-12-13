---
layout: single
classes: [thesis-recreation-post, thesis-extension-post, post3-evidence]
title: "Part I annex: technical notes, specification, and custody of the 1992–2012 replication"
description: "Technical detail of the 2014 thesis reconstruction (1992–2012): Mundlak CRE equation, prospective cloglog calibration, full 34-judgement inventory, and RCID v1 definition."
permalink: /datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/anexo-metodologico/
ref: tesis-post1-anexo-metodologico
lang: en
author: clabra
author_profile: true
math: true
toc: true
toc_sticky: true
table_contract: explicit-v1
last_modified_at: 2026-12-13 10:00:00 -0300
published: true
scientific_status: ASSOCIATIONAL_ONLY
readiness: READY_FOR_PUBLICATION
---

{% include thesis-series-nav.html current=1 %}

The [main article]({{ '/datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/' | relative_url }}) synthesises in three spoonfuls what survived and what the audit of my master's thesis (1992–2012) corrected. This annex documents the correlated random effects (CRE) equation, the decomposition of the "shadow of death", the prospective validation of the hazard model, the full inventory of all 34 audited judgements, and the operational definition of inferred closures RCID v1. No estimate here identifies causal effects.

## 1. Between- and within-school decomposition (thesis Table 7 · Mundlak device, CRE)

The original Greater Santiago hierarchical model (thesis Table 7, *N* = 14,704 observations across 2,640 schools) had two distinct issues. On the one hand, the random-slope variance on the numerical boundary (2.1 × 10⁻¹⁵) indicated no detectable heterogeneity, and three covariates drawn from the 2006 cross-section did not vary over time within each school. On the other hand—the central methodological flaw—a standard linear mixed model assumes that unobserved permanent school traits are uncorrelated with its covariates; when that assumption fails, it mixes structural sorting *between* schools with temporal association *within* the same school.

To separate both components on log enrolment, we applied the Mundlak (1978) device—within the correlated random effects (CRE) framework developed alongside Chamberlain (1982)—estimated by pooled ordinary least squares (OLS) with standard errors clustered by RBD:

$$y_{it} = \beta_W(x_{it} - \bar{x}_i) + \beta_B \bar{x}_i + z_i'\gamma + u_{it}$$

where $$y_{it}$$ is log enrolment for school $$i$$ in year $$t$$, $$x_{it}$$ gathers time-varying variables with historical school mean $$\bar{x}_i$$, $$z_i$$ collects panel-invariant covariates (socioeconomic group, grade repetition, and 2006 preschool enrolment), $$\beta_W$$ captures the *within*-school association, and $$\beta_B$$ captures the *between*-school association.

{: .table-caption}
**Table A1.** Between- and within-school decomposition of lagged mathematics SIMCE on ln(enrolment) (thesis Table 7 · Greater Santiago)

| Specification | Lagged mathematics SIMCE parameter | Coefficient | Clustered SE (RBD) | *t*-statistic | 95% CI | Non-causal reading |
|---|---|---:|---:|---:|---|---|
| Static (Mundlak device, CRE) | Between schools ($$\hat{\beta}_B$$) | 0.012131 | 0.000745 | 16.27 | [0.01067, 0.01359] | Permanent sorting association: schools with higher historical SIMCE register larger enrolment. |
| Static (Mundlak device, CRE) | Within each school ($$\hat{\beta}_W$$) | −0.000048 | 0.000091 | −0.53 | [−0.00023, +0.00013] | Precise null relative to 0.0121: no within-school association with next-year enrolment is detected. |
| Dynamic (with lagged ln(enrolment) and its mean) | Between schools ($$\hat{\beta}_B$$) | 0.000543 | 0.000075 | 7.26 | [0.00040, 0.00069] | Attenuated once conditioning on the school's historical size. |
| Dynamic (with lagged ln(enrolment) and its mean) | Within each school ($$\hat{\beta}_W$$) | 0.000174 | 0.000071 | 2.44 | [+0.000035, +0.000313] | Upper sensitivity bound, exposed to Nickell bias in a short panel. |
{: .table--compact .table--scroll}

The static and dynamic specifications should be read as **sensitivity bounds**, not as a mutually exclusive choice or causal proof. The *within* component faces three explicit limits: (a) intermediate non-tested SIMCE years were interpolated via annual growth before lagging, so the lag incorporates subsequent information; (b) annual variation in school-average SIMCE contains measurement noise that attenuates the within coefficient towards zero; and (c) SIMCE scores are released the year after testing, so a one-year lag may anticipate information not yet available to families. Future verification requires restricting the panel to actually tested years and evaluating two-year lags.

## 2. Decomposition of the "shadow of death" (thesis Table 3 · 2004–2011)

In the tradition of Griliches and Regev (1995), the "shadow of death" describes the observable deterioration of a unit several years prior to exit. To separate baseline level from contraction speed in the pupil–teacher ratio, municipal and subsidised private schools were compared between 2004 and 2011 (**59,808 observations**: 36,493 municipal and 23,315 subsidised private):

{: .table-caption}
**Table A2.** Permanent gap and annual slope of the pupil–teacher ratio prior to exit (thesis Table 3 · 2004–2011)

| Sector | Permanent mean gap between exiting and incumbent schools | Annual fall among exiting schools | Annual fall among incumbents | Additional annual difference |
|---|---:|---:|---:|---:|
| Municipal (36,493 obs.; 475 exits) | −5.90 pupils/teacher | −0.849 / year | −0.632 / year | −0.216 / year (descriptive, no SE) |
| Subsidised private (23,315 obs.; 249 exits) | −6.23 pupils/teacher | −0.565 / year | −0.417 / year | −0.148 / year (descriptive, no SE) |
{: .table--compact .table--scroll}

Over the seven-year pre-exit trajectory, the ratio declines from 17.95 to 12.22 pupils per teacher among exiting schools, versus 20.31 among incumbents. Three cautions bound its scope: (a) requiring seven observable prior years excludes early exits; (b) the ratio drops partly mechanically when enrolment contracts faster than teaching staff; and (c) the additional annual differences (−0.216 and −0.148) are descriptive and still lack RBD-clustered bootstrap standard errors.

## 3. Prospective temporal validation of the hazard model (thesis Table 10 · *cloglog* hazard)

In the 2014 thesis, the discrete-time duration model with complementary log-log (*cloglog*) hazard rate over 2007–2011 (**30,484 school-year observations** across **7,460 RBDs** and **237 raw RBD exits**) was evaluated only within its estimation sample. To test out-of-sample performance, it was trained exclusively on 2007–2008 transitions (12,495 rows and 86 raw exits) and evaluated on 2009–2011 (17,989 rows and 151 raw exits):

{: .table-caption}
**Table A3.** Prospective performance of the *cloglog* hazard model on raw RBD exits (thesis Table 10 · 2009–2011 test)

| Out-of-sample metric (2009–2011) | Observed value | Reference and interpretation |
|---|---:|---|
| Area under the ROC curve (AUC) | 0.8517 | Correctly ranks 85% of exit/non-exit pairs (approximate Hanley–McNeil CI: 0.813–0.890; assumes row independence although the same RBDs repeat across three years). |
| Capture in the top risk decile (10%) | 43.7% | Concentrates 66 of the 151 observed raw exits. |
| Positive predictive value (PPV) and lift in the top decile | ≈ 3.7% (lift = 4.4) | Flags roughly 1,799 rows to capture 66 exits: about 26 false alarms per true exit against the 0.84% base rate. |
| Capture in the top risk quintile (20%) | 69.5% | Concentrates 105 of the 151 observed raw exits. |
| Mean predicted vs. observed risk | 0.60% vs. 0.84% | Underpredicts level even relative to training (86/12,495 = 0.69%), attributable to the higher exit rate, *ridge* shrinkage, and covariate shift. |
| Brier score vs. null model | 0.008196 vs. 0.008324 | Relative improvement (skill score) of 1.5%: discriminates ordering well, but calibrates absolute probability weakly. |
{: .table--compact .table--scroll}

*Technical transparency:* the 237 events in thesis Table 10 are raw RBD exits (not confirmed net closures; as RCID v1 shows, filters D1 and D2 remove at least 15% of raw events, so AUC may partly reward predicting administrative recodings). Prospective estimation incorporates a fixed *ridge* penalty with $$\lambda = 1$$ (quadratic term $$0.5 \lVert \beta \rVert^2$$ over standardised covariates, leaving the intercept unpenalised) to stabilise optimisation in 2007–2008. Moreover, variable selection comes from the 2014 thesis (pseudo out-of-sample validation with respect to specification) and covariates were standardised using means from the full 2007–2011 block, a minor leakage declared explicitly.

## 4. Verifiable inventory of the 34 judgements and 50 technical hypotheses

The chain of custody kept three sources separate—2014 published text, original Stata and Excel producer files, and canonical reconstruction in Python and Stata 17—and tested **50 technical hypotheses** on the origin of discrepancies across all 26 visual objects (8 tables and 18 figures), recording both refuted and supported hypotheses.

Four findings summarise the highest-impact errors: (a) in **thesis Table 7**, lagged mathematics SIMCE appeared as 0.003 instead of 0.001 (0.000533 on re-estimation) and the intercept variance as 0.001 instead of 0.0018; (b) in **thesis Table 6**, the rows 3.82 and 2.791 were unexponentiated, crossed log standard deviations (true variances $$e^{2 \times 2.791} = 265.6$$ between municipalities and $$e^{2 \times 3.82} = 2079.7 \approx 2080$$ residual); (c) in **thesis Figure 11**, HHI was stored on a 0–100 scale and filtered at greater than 2.5 (equivalent to 250 on the canonical scale), flagging 330 of 346 municipalities in the original sheet and 318 of 337 in the rebuilt panel instead of 66 above 2,500 and 113 above 1,800 (Santiago: 1,534 published, 153.4 in the corrected sheet, and ≈ 152 rebuilt; negative slope with *p* = 0.084 arising from the bivariate regression on the do-file variable, not from linear rescaling); and (d) in **thesis Table 2** (IVE in Greater Santiago), all 42 cells match within rounding, yet the printed *N* (8,089) does not match the universe generating them (8,407 across visible sectors and 8,573 in the total margin).

The closed canonical balance of all **34 judgements** (all backed by a verified independent third source: 23 via original producer files, 9 via traceable reruns, and 2 via external standards) totals **18 supported**, **15 errors or nuances exclusive to 2014** (all measured and corrected in the reconstruction, including three cases of three-decimal editorial truncation and four panels with partially supported prose or specifications), **1 inherited match** (J-001, shared erroneous HHI scale, corrected), **0 open errors today**, and **0 inconclusive judgements**. The subsequent review on 2026-12-13 refined four discrepancies from the initial September pass: it aligned the universe comparison in J-009 (thesis Figure 1) and the exit-year convention in J-014 (thesis Figure 6), corrected the entry reading in J-034 (thesis Figure 10), and relocated the prose attribution between J-028 and J-029 (thesis Figures 4 and 5). The full sanitized ledger of all 34 judgements is available for open download ([public JSON of the 34 judgements]({{ '/assets/data/tesis-post1/f5_judgment_registry_v2_public.json' | relative_url }})).

{: .table-caption}
**Table A4.** Complete closed (v2) inventory of the 34 audited judgements across the thesis's 26 visual objects (1992–2012)

| ID | Object | Audited claim | Published (2014) | Independent source / producer | Rebuilt | Verdict |
|---|---|---|---|---|---|---|
| J-001 | Thesis Figure 11 | Municipal HHI level on canonical scale (Santiago) | 1,534 | Spreadsheet sheet hhi: 1.5335 (0–100 scale; canonical 153.4) | 1,517.5 on erroneous scale (corrected to ≈ 152) | Inherited match (corrected) |
| J-002 | Thesis Figure 11 | High-concentration threshold applied in spreadsheet | Filter > 2.5: 330/346 municipalities (95%) | Canonical HHI 0–10,000 standard (2,500 threshold) | 84/346 (24%) in sheet; 66/337 in panel | 2014 error |
| J-003 | Thesis Figure 11 | Mobility near 1% in Freirina, Huasco, Caldera, and Mejillones | All four at ~1% | Spreadsheet sheet hhi: 0.95%, 0.79%, 3.90%, and 3.33% | 0.79%, 0.79%, 3.63%, and 3.10% | 2014 error |
| J-004 | Thesis Figure 11 | Descriptive relation between higher concentration and mobility | 2014 municipal model: positive sign on exits | Producer cross-tab with identified mobility: 1.66% above vs. 2.01% below threshold | Negative non-significant slope (*p* = 0.084; 337 municipalities) | 2014 error |
| J-005 | Thesis Table 7 | Coefficient on lagged mathematics SIMCE | 0.003 | Original Stata output (outreg 2014): 0.001 | 0.000533 (rounds to 0.001) | 2014 error |
| J-006 | Thesis Table 1 | Observation universe of the copayment table | *N* = 5,465 in note | Spreadsheet sheet fc: means reproduced only on 5,022 panel | 5,022 (restricted panel) | 2014 error |
| J-007 | Thesis Table 1 | Mean copayment of entrants and exiters | $17,051.23 and $9,665.54 | Spreadsheet sheet fc (only panel of 10 that matches) | Match to 0.00 and 0.005 pesos | Supported |
| J-008 | Thesis Figure 1 | Filtered total entries and exits over the period | 2,160 and 2,065 | Spreadsheet sheet terr2: exact 2,160 and 2,065 (explicit manuscript footnote) | 2,168 and 2,069 (diff. 0.37% and 0.19%) | Supported |
| J-009 | Thesis Figure 1 | Percentage breakdown of flows by sector (unfiltered universe) | 65/19/17% entries; 50/33/17% exits | Spreadsheet sheet datos (2,704/2,637) and embedded chart1.xml | 64.68/18.60/16.72% and 50.40/33.41/16.19% (5/6 exact; +0.81 pp on PP exits) | Supported |
| J-010 | Thesis Figure 2 | Mean annual gross mobility rates by sector | 6.3%, 4.5%, and 1.6% | Spreadsheet sheet datos and embedded chart (80/80 points) | 6.342%, 4.454%, and 1.616% | Supported |
| J-011 | Thesis Figure 12 | SIMCE gap among closing subsidised private schools | −4.3% relative to the municipal mean | Spreadsheet sheet simce: −4.3% (5/6 cells < 0.5 pp) | −4.3% canonical (−6.27% sensitivity) | Supported |
| J-012 | Thesis Table 7 | The other ten fixed-part coefficients | Ten published terms | 2014 Stata output + Stata 17 rerun (14,704 obs.; 2,640 groups) | Match to four decimal places | Supported |
| J-013 | Thesis Table 7 | Intercept variance of the hierarchical model | 0.001 | 2014 Stata output: lns = −3.160 → exp(2·lns) = 0.0018 (rounds to 0.002; truncates to 0.001) | 0.001801 in Stata 17 (3-decimal truncation pattern) | 2014 error (truncation) |
| J-014 | Thesis Figure 6 | Peak years of municipal exits | 1994, 1998, 2003, 2006, and 2011 (> 250 in 2006+2011) | Spreadsheet sheet datos, chart6.xml, and panel grouped by actual exit year | 46 (2.30×), 53 (2.65×), 92 (1.77×), 137 (1.85×), and 153 (1.70×); 2006+2011 = 290 (253 in panel) | Supported |
| J-015 | Thesis Table 2 | Share of vulnerable enrolment (Greater Santiago, Total row and sectors) | 78.3 / 87.4 / 62.8 / 72.2 / 68.4 / 74.9% | Spreadsheet sheet ive1 identical to published values | Within 0.05 pp across all six cells (*N* does not match) | Supported |
| J-016 | Thesis Table 3 | 48 cells of classroom pupil–teacher ratio (2004–2011) | 48 cells (24.9 to 10.3) | Spreadsheet sheet rad: 48/48 exact cells | 48/48 canonical (alternative panel diverges in 41/48) | Supported |
| J-017 | Thesis Table 4 | Schools with mobility by IVE quintile | 12 cells; *N* = 955 | Traceable Stata 17 rerun (tabulation do-file) | 12/12 exact cells; *N* = 955 | Supported |
| J-018 | Thesis Table 5 | Coefficients and SE of the duration model | 20 coefficients and 20 SE | Rerun duracion3 (*N* = 30,484): systematic truncation pattern (descriptive binomial *p* = 1.91 × 10⁻⁶ under independence) | 19/20 coefs and 18/20 SE exact under truncation; 3 remaining cells (duracion 0.099898→0.100 and SE 0.048640→0.049; schsize 3 SE 0.271999→0.272) match rounding (≤ 0.000102); duracion.doc stores probabilities | 2014 error (truncation) |
| J-019 | Thesis Table 6 | Intercept and residual variances of the hierarchical model | 3.82 (intercept) and 2.791 (residual) | 2014 Stata output: lns1_1_1 = 2.791 and lnsig_e = 3.820 (20/21 terms) | True variances: 265.6 and ≈ 2,080 (Stata: 265.77 and 2,080.04) | 2014 error |
| J-020 | Thesis Table 8 | Coefficients and variances of the municipal hierarchical exit model | 12 terms and 12 SE (*N* = 3,414) | 2014 municipal output + Stata 17 (max diff 0.00004): 12/12 and delta SE exact under truncation | 12/12 coefficients, SE, and stars reconciled (8/12 truncated at 3 decimals in 2014) | 2014 error (truncation) |
| J-021 | Thesis Figure 3 | Annual destruction rate in fee-paying private sector in 2003 | Above 9.0% in 2003 | Spreadsheet sheet datos and embedded chart (40/40 points) | 9.5376% in 2003 | Supported |
| J-022 | Thesis Figure 8 | Share of regional capitals in Valparaíso and Biobío | 58% and 29% | Spreadsheet sheet terr: 57.76% and 28.54% | 57.9% in Valparaíso (within 0.5 pp) | Supported |
| J-023 | Thesis Figure 9 | Municipalities with mean annual mobility above 5% of stock | 7 of 346 municipalities | Stata 17 rerun on author's original recipe | Exactly 7 municipalities (of 345; 7th = 5.10%, 8th = 4.37%) | Supported |
| J-024 | Thesis Figure 10 | Municipal school exits in primary-only establishments | ~950 exits (76%) | Spreadsheet sheet tipo (row 72): 953 of 1,260 (75.63%) | 941 exits (1.3% below producer) | Supported |
| J-025 | Thesis Figure 14 | Significant SIMCE gap in closing subsidised private schools | ~10% significant | Stata 17 and Python rerun on 2014 panel: 10.2036 (CI excludes 0) | 10.63% in main panel | Supported |
| J-026 | Thesis Figure 15 | Mathematics PSU gap in subsidised private schools | 10.0 points | Stata 17 and Python rerun: 8.7291 | 10.4028 (after fixing an earlier 11.25 error) | Supported |
| J-027 | Thesis Figure 16 | Significant differences only in the top two quintiles | Q4 and Q5 | Spreadsheet sheet desvest: two blocks give Q4 and Q5 with disjoint CIs | Q4 and Q5 | Supported |
| J-028 | Thesis Figure 4 | Net mobility, GDP cycle, municipal absorption, and opposite 1998/2003/2006 paths | Prose claiming macro sensitivity and municipal absorption | Spreadsheet sheets datos and pib (1993–2012) + chart4.xml (80/80 exact) | Lagged GDP sensitivity for PP (*r* = +0.706; *p* = 0.0005) and 1998/2003/2006 hold; no evidence of municipal absorption (*r* = −0.018; *p* = 0.94; 95% CI −0.46 to +0.43; municipal net balance < 0 in 18/20 years) | 2014 error (partial prose) |
| J-029 | Thesis Figure 5 | Annual subsidy growth (1985–2012) and turnover by sector | Two panels (subsidy and flows) | Spreadsheet sheets subxmes and datos + chart5.xml and chart6.xml | 6/6 subsidy bars (diff < 10⁻¹²) and 40/40 points exact; L156 prose relocated to J-028 | Supported |
| J-030 | Thesis Figure 7 | Mobility in cities under 15,000 inhabitants (6 regions) | ~80% | Tabulation recipe in Stata 17 and Python: capital/non-capital split | 78.34% by regional capital; 11% under literal < 15,000 pop. threshold | 2014 error |
| J-031 | Thesis Figure 13 | Stability of SIMCE gaps across years, grades (4th, 8th, 10th), and subjects | Temporal and cross-grade stability | Spreadsheet sheet simce ↔ chart13.xml (10/10 exact) + RBD-clustered SE | Negative sign in 6/6 pairs (*p* ≤ 0.0017), yet 8th grade widens significantly from −0.25% (2000) to −8.06% (2011) (diff −7.81 pp; SE 1.54; *z* = −5.08; *p* < 0.0001) and 10th-grade municipal crosses zero | 2014 error (partial prose) |
| J-032 | Thesis Figure 17 | Stability and specifications of the six OLS/HLM models (coefplot) | Six specifications described in prose | Multilevel rerun log (lines 1440–2040, 6 exact models) | Closure signal stable (−4.04 to −5.38; *p* ≤ 0.019) across 5 models; 4th model (MR Language) has 1 cluster and missing SE, and 2nd OLS neither drops controls nor clusters by school | 2014 error (specification) |
| J-033 | Thesis Figure 18 | Stability after RBD-median imputation and sample coverage | Stability and coverage jump from 72% to ~90% | Multilevel log and hierarchical panel (*N* = 255,431; 241,540 valid; 244,310 in mdesc) | Closure signal stable (−5.09 vs. −5.21 and −5.11; *p* < 0.001), yet actual coverage rises from 71.9% to 81.3% (80.4% over mdesc), arithmetically impossible to reach 90% | 2014 error (coverage) |
| J-034 | Thesis Figure 10 | Entries and share of subsidised private schools | 900 (67%) | Spreadsheet sheet tipo: row 56 is B+B-PV entries (901/1,365 = 66.01%) and row 58 total entries (1,450/2,160 = 67.13%) | Corrected reconstruction: 873/1,305 = 66.90% in B+B-PV and 1,413/2,082 = 67.87% total (0 open errors) | 2014 error |
{: .table--compact .table--scroll}

### Subsequent review and closure of all 34 judgements (2026-12-13)

To close the cases left open or with declared limits in the initial September pass and re-verify the remaining 26 judgements, a reproducible subsequent review was executed against the original spreadsheets, the XML charts embedded in the 2014 manuscript, the Stata outputs, and the rebuilt panels.

{: .table-caption}
**Table A4b.** Evolution of the 34-judgement balance between the initial pass and the subsequent review

| Verdict category | Initial pass (2026-09-05) | Subsequent review (2026-12-13) | Explained change |
|---|---:|---:|---|
| Supported with third source | 15 | 18 | +3: universe/calendar alignment in J-009 and J-014, plus J-029 verified (6/6 and 40/40) |
| 2014-exclusive errors or nuances (corrected/measured) | 10 | 15 | −2 reclassified as supported; +7 quantitative closures (J-018, J-020, J-028, J-031, J-032, J-033, and J-034) |
| Inherited match (corrected) | 1 | 1 | Unchanged (J-001, corrected HHI scale) |
| Error on both sides (open today) | 1 | 0 | −1: J-034 resolved after recomputing B+B-PV entries (873/1,305 = 66.90%) |
| Declared limits / structural / provenance-only | 7 | 0 | −7: all tested quantitatively against primary sources |
{: .table--compact .table--scroll}

Four results summarise the subsequent review: (1) **two universe and calendar alignments**: J-009 had compared the unfiltered shares of thesis Figure 1 against the filtered 2,160/2,065 table introduced pages later with an explicit footnote, and J-014 had grouped municipal exits by last active year (*t−1*) instead of effective exit year (*t*); (2) **corrected entry reading in J-034**: row 56 of the type sheet sums primary and primary-preschool entries (747 + 618 = 1,365, with 901 subsidised private = 66.01%), not exits, and once relabelled properly our reconstruction yields 873 of 1,305 (66.90%) and 1,413 of 2,082 (67.87%) overall; (3) **unified three-decimal editorial truncation pattern**: accounts simultaneously for the Table 7 intercept variance (J-013), 19/20 coefficients and 18/20 SE in Table 5 (J-018, with three residual cells matching standard rounding within 0.000102), and all 12/12 terms and delta-method SE in Table 8 (J-020); and (4) **quantitative testing of prose and specification figures**: confirms the descriptive cores of thesis Figures 4, 13, 17, and 18 while pinpointing where 2014 prose overstated temporal stability (*z* = −5.08; *p* < 0.0001 between 2000 and 2011), municipal absorption (no evidence under this measure, *r* = −0.018; *p* = 0.94; 95% CI −0.46 to +0.43), imputed coverage (81.3% actual vs. 90% cited—arithmetically impossible given a sample gain from 173,751 to 196,458 = 1.1307×), or the specifications actually run in code.

*Data and code access:* the Ministry of Education administrative microdata used to rebuild and extend the series are subject to access restrictions and have no open DOI deposit. Aggregated artefacts without individual or school identifiers that feed the figures and verifiers of this series are published alongside the site; cleaned replication code remains pending public packaging.

## 5. Bridge rule towards Parts II–V: RCID v1 (defined; empirical validation in Part II)

While the 1992–2012 thesis only counted raw RBD exits in the directory (2,069), longitudinal student linkage from 2004 onward enabled the **Data-Inferred School Closure Rule (RCID v1, its Spanish acronym)**. In this instalment the rule is transparently defined; its empirical testing and behaviour in longitudinal models are evaluated in Part II.

{: .table-caption}
**Table A5.** RCID v1 inferred closure filtering funnel (2005–2025)

| RCID v1 level | Operational rule | 2005–2025 series | 2005–2015 | 2016–2025 |
|---|---|---:|---:|---:|
| **D0 (raw exit)** | Permanent closures with positive enrolment in *t−1* and zero enrolment or administrative closure from *t* onward, without reopening | 1,981 | 1,635 | 346 |
| **D1 (strict directory)** | Deducts directory continuities, annexes with an active parent school, preschool consolidations, and recorded RBD replacements | 1,807 | 1,477 | 330 |
| **D2 including 2025 censoring** | Deducts block absorptions (≥ 10 baseline and assigned students, ≥ 70% transferred to a single stable receiving school in *t* and *t+1*, with destination HHI ≥ 5,000) | 1,678 | 1,382 | 296 |
| **D2 strict (complete *t+1*)** | Requires observing the full year following closure, deducting 30 recent 2025 events still right-censored | 1,648 | 1,382 | 266 |
{: .table--compact .table--scroll}

Two technical precisions accompany Table A5. First, in the block-absorption filter, the denominator requires at least 10 students in the baseline cohort and at least 10 assigned students in the following year; when at least 70% of students concentrate in a single receiving school, the destination HHI already reaches at least 4,900 ($$0.7^2 \times 10000$$), so the additional requirement of destination HHI ≥ 5,000 acts as confirmation of high concentration in that receiver and rules out boundary cases. Second, the sharp drop in events between 2005–2015 (1,382) and 2016–2025 (296, or 266 in the strict version) reflects both regulatory-regime change and differences in horizon and censoring, whose detailed analysis belongs to the subsequent instalments.

{% assign part_five_post = site.posts | where: 'ref', 'vaciamiento-escolar-reconversion-cuidados' | where: 'lang', 'en' | first %}In [Parts II]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/' | relative_url }}) through {% if part_five_post %}[V]({{ part_five_post.url | relative_url }}){% else %}V (forthcoming){% endif %}, this architecture is extended with official enrolment data through 2026 to analyse recent closures, school trajectories, higher-education access, and the conversion of school infrastructure towards care services.
