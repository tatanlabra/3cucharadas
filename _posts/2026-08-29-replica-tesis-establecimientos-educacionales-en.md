---
layout: single
classes: [thesis-recreation-post, thesis-extension-post, post3-evidence]
title: "Replicating my thesis in three spoonfuls (part I): what survived and what the evidence corrected"
subtitle: "I measured my 2014 thesis on school entry and exit again. The overall story survived, several numbers did not, and the working files helped explain why."
date: 2026-08-29 09:30:00 -0400
last_modified_at: 2026-12-13 10:00:00 -0300
categories: [data, education, public-policy]
tags: [replicability, education, school-market, voucher, mineduc, duration-analysis, vulnerability, audit]
description: "I rebuilt the results of my 2014 thesis on Chilean schools and audited all 34 claims against primary sources: 18 supported, 15 corrected 2014 errors or nuances, 1 corrected shared scale error, 0 open errors, and 0 inconclusive judgements."
excerpt: "The thesis did not emerge intact, but it did not collapse either. Primary producer files closed all 34 judgements with a verified third source, leaving zero open errors or loose ends."
author: clabra
lang: en
ref: replica-tesis-establecimientos-educacionales
permalink: /datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/
header:
  teaser: /assets/images/heroes-v2/replica-tesis-establecimientos-educacionales/teaser-1280x720.webp
  og_image: /assets/images/heroes-v2/replica-tesis-establecimientos-educacionales/og-1200x630.webp
  og_image_alt: An archived thesis and reconstructed school models as a metaphor for a replication that corrects its original.
  overlay_image: /assets/images/heroes-v2/replica-tesis-establecimientos-educacionales/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/replica-tesis-establecimientos-educacionales/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser_mobile: /assets/images/heroes-v2/replica-tesis-establecimientos-educacionales/teaser-mobile-640x360.webp
visual_id: replica-tesis-establecimientos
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

{% include thesis-series-nav.html current=1 %}

{% include thesis-takeaway.html
  lang="en"
  gloss_hint=true
  lead="Auditing my 2014 thesis on Chilean schools (1992–2012) confirmed the central story: the municipal sector shrank, the subsidised private sector grew, and more vulnerable schools exited. All 34 judgements are now closed against primary sources: 18 supported, 15 corrected 2014 errors or nuances, 1 corrected shared scale error, 0 open errors today, and 0 inconclusive judgements."
  c1="what survived from 1992–2012: 2,168 entries, 2,069 exits, higher vulnerability among exiting schools in Santiago, and 18 supported judgements."
  c2="what the evidence corrected: transcription slips, three-decimal truncation, crossed variances, the concentration-index scale, figure nuances, and the prior decline in pupils per teacher."
  c3="what carries over to the extension: a prioritisation alert pending calibration, a non-causal boundary, and an operational definition of closures."
  status="Critical replication and associational evidence (1992–2012)"
  limit="No finding in this instalment identifies causal effects, nor is it an independent replication: both the thesis and its audit are my own work."
  annex_url="/datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/anexo-metodologico/"
  annex_label="Methodological annex I"
%}

The central story of my 2014 master's thesis on school entry and exit in Chile (1992–2012) withstands a reproducible examination, yet several of its published numbers were wrong.[^tesis] Across the decades covered by this series, the rules of the school system shifted—municipalisation, shared financing, the Preferential School Subsidy (SEP, its Spanish acronym), the Inclusion Law, New Public Education, and Local Public Education Services (SLEP, their Spanish acronym).[^regimenes] Before extending the analysis through 2026 (focusing on 2015–2026 in Part II and longitudinal traceability from 2005 in Parts III and IV), this instalment audits which 2014 results hold up exactly. In Clemens's taxonomy, the exercise combines **verification and reproduction** on the same data and specifications with **robustness tests** when a model requires respecification.[^clemens2015]
{: .text-justify}

The canonical balance covers **34 judgements** across the thesis's **26 visual objects** (8 tables and 18 figures), tested through **50 technical hypotheses** against original primary files: **18 judgements were supported** by a verified independent third source, **15 contained errors or nuances exclusive to 2014** (spanning transcription slips, three-decimal editorial truncation, definitions, and partially supported figure prose—all measured and corrected in the reconstruction), **1 was an inherited match** from adopting the same erroneous concentration scale (corrected), **0 have open errors today**, and **0 remain inconclusive**. A subsequent review refined and closed the remaining cases against original spreadsheets and charts (details in Annex I). This audit is not an independent replication: it reviews my own work with stronger traceability and the inevitable bias of auditing oneself.
{: .text-justify}

Four definitions bound the reading from the outset. "Entry" and "exit" mean appearing in or disappearing from the administrative directory by Rol Base de Datos (RBD), not necessarily an effective closure; "incumbents" are schools that remain active; "IVE" is the School Vulnerability Index aggregated by school; and "SIMCE" is the national standardised learning assessment. The Mundlak equation, the calibration of the hazard model, the verifiable inventory of all 34 judgements, and the definition of inferred closures live in [Methodological annex I]({{ '/datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/anexo-metodologico/' | relative_url }}).
{: .text-justify}

## Spoonful 1: what survived

Between 1992 and 2012 the Chilean school system did not merely add or subtract schools: it underwent a **structural reallocation across sectors** from municipal schools towards subsidised private schools. The reconstruction totals 2,168 entries and 2,069 exits: 346 entries and 1,135 exits in municipal schools; 1,468 and 597 in subsidised private schools; and 354 and 337 in fee-paying private schools.
{: .text-justify}

<figure class="align-center">
  <a class="image-popup" href="{{ '/assets/images/replica-tesis-establecimientos/cara-a-cara-movilidad-en.webp' | relative_url }}" title="Figure 1 — Mobility by sector" aria-label="Open Figure 1 enlarged">
    <img src="{{ '/assets/images/replica-tesis-establecimientos/cara-a-cara-movilidad-en.webp' | relative_url }}" alt="At left, the total mobility figure by administrative sector published in 2014. At right, the 2026 reconstruction: municipal 346 entries and 1,135 exits, subsidised private 1,468 and 597, fee-paying private 354 and 337." loading="lazy" decoding="async">
  </a>
  <figcaption><strong>Figure 1</strong> — Mobility by sector. The reconstruction totals 2,168 entries and 2,069 exits; the 2014 spreadsheet, 2,160 and 2,065. The pattern—municipal exit and subsidised-private entry—survives. Source: Labra Olivares (2014), master's thesis (left), and own recreation on the 1992–2012 school directory (right).</figcaption>
</figure>

The figures in thesis Figure 1 work across two universes that the original manuscript declares separately. The opening overview uses the unfiltered directory (2,704 entries and 2,637 exits): checked against its producer sheet and the manuscript's embedded chart, five of the six 2014 sector shares round exactly (65%, 19%, and 17% of entries; 50% and 33% of exits), and only fee-paying private exits drift by under one point (16.19% written as 17%). Pages later, an explicit footnote introduces the filtered territorial universe (2,160 entries and 2,065 exits), which the reconstruction matches at 2,168 and 2,069 within a cumulative distance of **3.05 percentage points** summed across the six sector shares. Separating both universes prevents mistaking a declared sample filter for an error in the original text.
{: .text-justify}

The second surviving conclusion is distributive. In Greater Santiago (**thesis Table 2**), schools leaving the register served more vulnerable enrolments than incumbents: 87.4% versus 78.3% in municipal schools, 72.2% versus 62.8% in subsidised private schools, and 74.9% versus 68.4% overall. All 42 rebuilt cells match within the published rounding margin, yet the printed sample size (8,089) does not match the universe that reproduces them (8,407 across visible sectors and 8,573 in the total margin): the magnitude survives, not the exact sample identity.
{: .text-justify}

This pattern describes selection (which schools exit), not the effect of closure. Using data from 2002 to 2012, Paredes and Fresard link lower enrolment with a higher probability of exit and track where students go afterwards;[^paredes2018] Núñez, Solís, and Soto document how closing rural schools affects community cohesion.[^nunez2014] A 1992–2012 school directory does not observe student trajectories or local community life.
{: .text-justify}

Specific bounded results survive as well: 10 of the 11 fixed-part coefficients published in thesis Table 7 (all except lagged mathematics SIMCE, out of 12 terms including the constant in the producer output), the five peak years of municipal exits in thesis Figure 6 (1994, 1998, 2003, 2006, and 2011, totalling 290 exits in 2006 and 2011 in the workbook and 253 in the panel when grouped by actual exit year), all six subsidy-growth bars and the right panel of thesis Figure 5 (exact 6/6 and 40/40 match), the SIMCE gap among closing subsidised private schools (−4.3% relative to the municipal mean), average annual gross mobility rates over the lagged stock (6.3% in fee-paying private, 4.5% in subsidised private, and 1.6% in municipal), and the seven municipalities exceeding 5% mean annual mobility (out of 346 municipalities in the text and 345 in the recipe).
{: .text-justify}

{: .table-caption}
**Table 1.** Audit balance and verified findings

| Level | Result | Evidence | Verdict |
|---|---|---|---|
| Overall balance (34 judgements) | 18 supported; 15 errors or nuances exclusive to 2014 (all measured and corrected); 1 inherited match (corrected); 0 open errors today; 0 inconclusive | Independent third source (spreadsheets, embedded charts, Stata outputs, and reruns) across all 34 judgements. | The overall story holds; zero loose ends or open errors. |
| Coverage and subsequent review | 34/34 judgements verified with a third source (23 producers, 9 reruns, and 2 external standards) | Full check across spreadsheets, XML charts, Stata outputs, and panels; includes closing three-decimal truncation (Tables 5, 7, and 8) and thesis Figures 4, 5, 10, 13, 17, and 18. | Complete coverage without forcing agreement. |
| Lagged SIMCE (thesis Table 7) | Published: 0.003; producer output and two engines: 0.001 | 0.000533 rounds to 0.001; the other 10 fixed-part coefficients match. | Transcription error in 2014. |
| Variances (thesis Table 6) | Published: 3.82 and 2.791 | Unexponentiated, crossed log standard deviations (true values: 265.6 and ≈ 2,080). | Interpretation error in 2014. |
| Municipal HHI (thesis Figure 11) | Published Santiago: 1,534; > 2.5 filter flagged 318/337 municipalities | Canonical 0–10,000 scale: Santiago 153.4 in sheet (≈ 152 rebuilt); 66 municipalities > 2,500 and 113 > 1,800. | Scale error (×10) in 2014. |
| Smaller cities (thesis Figure 7) | Published: near 80% in < 15,000 pop. | Actual capital/non-capital split: 78.3%; literal < 15,000 pop. threshold: 11%. | The prose described a different partition. |
| SIMCE gap and mobility | Subsidised gap: −4.3% vs. municipal mean; mean rates: 6.3%, 4.5%, and 1.6% | Producer worksheets recover the percentage gap and all 80/80 mobility points over lagged stock. | Correct match; non-causal reading. |
| Between/within decomposition (thesis Table 7) | Lagged SIMCE and ln(enrolment): between schools 0.012131 (*t* = 16.27); within −0.000048 (*t* = −0.53; 95% CI −0.00023 to +0.00013) | Mundlak device (CRE) in pooled OLS with RBD-clustered SE over 14,704 obs. and 2,640 schools. | Association concentrated between schools; within-school null with sensitivity bounds. |
| Shadow of death (thesis Table 3) | Mean gap −5.90 (municipal) and −6.23 (subsidised); additional fall −0.216 and −0.148 pupils/teacher per year | Retrospective descriptive decomposition (without SE on additional slopes) over 59,808 obs. (2004–2011). | Prior selection and gradual contraction; non-causal. |
| Prospective alert (thesis Table 10) | 2007–2008 training, 2009–2011 test on raw exits: AUC = 0.8517; Brier = 0.008196 vs. 0.008324 null | Top decile captures 43.7% of 151 exits (69.5% in top quintile), yet PPV ≈ 3.7% (lift 4.4) and predicted risk 0.60% vs. 0.84% observed. | Ranks well; many false alarms and underpredicts level. |
{: .table--compact .table--scroll}

The display-level inventory confirms full closure: all 26 tables and figures now have primary third-source verification, with zero unexplained divergences, zero open reconstruction errors, and zero inconclusive judgements.
{: .text-justify}

## Spoonful 2: what the evidence corrected

A discrepancy between the 2014 thesis and its reconstruction does not identify the culprit on its own: it can stem from transcription, code, sample, or a change of estimand. Herndon, Ash, and Pollin could only isolate coding errors and exclusions after obtaining Reinhart and Rogoff's original spreadsheet;[^herndon2013] Christensen and Miguel show that opening data and code puts credibility to the test,[^christensen2018] and Hamermesh warns that pure replication is applauded more often than practised.[^hamermesh2007] The audit therefore brought in the 2014 producer files (Stata outputs, spreadsheets, and charts) as an isolated third source, preventing any technical fix from rewriting the historical record.
{: .text-justify}

<figure class="recreation-pipeline-figure">
  <a href="{{ '/assets/images/replica-tesis-establecimientos/pipeline-recreacion-en.svg' | relative_url }}" target="_blank" rel="noopener">
    <picture>
      <source media="(max-width: 47.99em)" srcset="{{ '/assets/images/replica-tesis-establecimientos/pipeline-recreacion-en-mobile.svg' | relative_url }}">
      <img src="{{ '/assets/images/replica-tesis-establecimientos/pipeline-recreacion-en.svg' | relative_url }}" alt="Three input classes—pieces and data, descriptive statistics, and associational econometrics—pass through one shared chain of custody, execution, comparison, and attribution before the result is classified and the causal boundary declared." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption><strong>Figure 2</strong> — Reconstruction and verification chain. If a check fails, the claim stops; an apparent match does not replace missing evidence. Source: own elaboration.</figcaption>
</figure>

This chain sets an operational rule for public-policy analysis: **rerunnable does not mean rebuildable; rebuildable does not mean matching; matching does not mean correct; correct does not mean causal**.
{: .text-justify}

### Documented 2014 errors and respecifications

The cleanest failures came from transcription, editorial truncation, and reading raw outputs. In thesis Table 7, lagged mathematics SIMCE appeared as 0.003, yet the original Stata output printed 0.001 and re-estimation yields 0.000533 (rounding to 0.001); in the same table the intercept variance was transcribed as 0.001 when the producer gave 0.0018 (rounding to 0.002, yet truncating at three decimals to 0.001). That same editorial pattern of truncating at three decimals rather than rounding explains thesis Tables 5 and 8: in thesis Table 5 (*N* = 30,484), 19 of 20 coefficients and 18 of 20 standard errors match exactly under truncation towards zero (the remaining three cells match standard rounding within 0.000102; the pattern is strongly systematic, with *p* = 1.91 × 10⁻⁶ in a descriptive binomial test assuming independence), and in thesis Table 8 (*N* = 3,414), all 12 terms and all 12 standard errors—including delta-method variance standard errors—match exactly between the 2014 municipal output and Stata 17 once truncation is accounted for. In thesis Table 6, two rows labelled as variances were unexponentiated, crossed log standard deviations: 3.82 and 2.791 actually corresponded to variances of 265.6 (between municipalities) and 2,079.7 (residual, roughly 2,080 given the printed precision).[^fn3]
{: .text-justify}

In Greater Santiago (thesis Table 7: 14,704 observations across 2,640 schools), the random-slope variance sitting on the numerical boundary (2.1 × 10⁻¹⁵) indicated no detectable heterogeneity; the core methodological flaw was the random-effects exogeneity assumption combined with three time-invariant 2006 cross-sectional covariates. Re-estimating log enrolment with the {% include gloss-term.html lang="en" term="Mundlak decomposition" def="Splits an association into two parts: stable differences between schools and changes within the same school over time, by adding each variable's historical school mean (correlated random effects, CRE)." example="It distinguishes whether schools with higher historical scores always enrolled more students from whether an annual score gain is associated with more students the next year." %} via pooled OLS and RBD-clustered standard errors,[^mundlak1978][^chamberlain1982] **the positive association of lagged SIMCE is concentrated between schools** (0.012131; *t* = 16.27), whereas **within the same school no association with next-year enrolment is detected** (−0.000048; *t* = −0.53; 95% CI from −0.00023 to +0.00013). This reading is non-causal and requires three explicit cautions: non-tested SIMCE years were interpolated before lagging, annual school-level score variation contains noise that attenuates the within coefficient towards zero, and the dynamic version with lagged enrolment yields a positive within value (0.000174; *t* = 2.44, exposed to Nickell bias). [Methodological annex I]({{ '/datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/anexo-metodologico/' | relative_url }}) presents both specifications as bounds.
{: .text-justify}

The error with the largest public-policy impact sat in the {% include gloss-term.html lang="en" term="Herfindahl–Hirschman Index (HHI)" def="Measures how concentrated a municipality's enrolment is across few schools. It sums squared enrolment shares and runs from 0 (highly dispersed) to 10,000 (a single school)." example="With two equal-sized schools the HHI is 5,000; with ten equal-sized schools it drops to 1,000." %}, using the municipality as an operational proxy for the local market and taking as reference the high-concentration thresholds of the U.S. Department of Justice and Federal Trade Commission merger guidelines (DOJ/FTC: 2,500 in 2010 and 1,800 since 2023).[^dojftc] The original spreadsheet stored the index times one hundred and applied the formula greater than 2.5—equivalent to 250 on the canonical scale, ten times more permissive—classifying 330 of 346 municipalities in the original sheet and 318 of 337 in the rebuilt panel as highly concentrated, whereas on the correct scale **66 municipalities** exceed 2,500 and **113** exceed 1,800. Santiago appeared at 1,534, while the corrected spreadsheet value is 153.4 and the rebuilt panel sits around 152. Multiplying the index by a constant alters neither the sign nor the *p*-value: the negative slope indistinguishable from zero at 5% (*p* = 0.084 across 337 municipalities) stems from regressing annual mobility on the do-file variable in a bivariate relationship, unlike the positive sign reported by the 2014 municipal hierarchical model (thesis Table 8).
{: .text-justify}

<figure class="align-center">
  <a class="image-popup" href="{{ '/assets/images/replica-tesis-establecimientos/cara-a-cara-ihh-en.webp' | relative_url }}" title="Figure 3 — Concentration and mobility" aria-label="Open Figure 3 enlarged">
    <img src="{{ '/assets/images/replica-tesis-establecimientos/cara-a-cara-ihh-en.webp' | relative_url }}" alt="At left, the 2014 published figure with a concentration index between 0 and 100. At right, the reconstruction on the canonical 0 to 10,000 scale, with a negative slope and p equal to 0.084." loading="lazy" decoding="async">
  </a>
  <figcaption><strong>Figure 3</strong> — Concentration and mobility. In the bivariate regression on the do-file variable (337 municipalities), the slope is negative but not significant at 5% (p = 0.084). The spreadsheet's erroneous filter flagged 318 of 337 municipalities; on the canonical scale, 66 exceed 2,500 and 113 exceed 1,800. Source: Labra Olivares (2014), left, and own recreation, right.</figcaption>
</figure>

Four further errors exclusive to 2014 involved definitions and table assembly: the prose for thesis Figure 7 attributed nearly 80% of mobility in six regions to cities under 15,000 inhabitants, when the figure actually separated regional capitals from the rest (78.3%) and the literal population threshold gave 11%; thesis Table 1 (copayment) mixed means from 5,022 observations with a printed sample size of 5,465; in thesis Figure 10 the text mixed the count of subsidised-private primary and primary-preschool entries (901 of 1,365 = 66.01% in the workbook; 873 of 1,305 = 66.90% rebuilt) with the share of total subsidised-private entries (1,450 of 2,160 = 67.13%; 1,413 of 2,082 = 67.87% rebuilt); and two of four municipalities cited at 1% mobility actually exceeded 3%.
{: .text-justify}

Finally, when testing quantitatively the thesis figures that the original text discussed only in prose or coefficient plots, four claims proved only partially supported:
{: .text-justify}

- **Net mobility and macroeconomic cycle (thesis Figure 4, 80/80 exact points):** fee-paying private sensitivity to lagged GDP growth (*r* = +0.706; *p* = 0.0005) and opposite municipal/subsidised-private paths in 1998, 2003, and 2006 hold, but no evidence of municipal absorption was found under this measure (*r* = −0.018; *p* = 0.94; wide 95% CI from −0.46 to +0.43 across 20 years, and negative municipal net mobility in 18 of 20 years).
- **Stability of SIMCE gaps (thesis Figure 13, 10/10 exact points):** the negative sign holds across all six grade-by-subject pairs (*p* ≤ 0.0017), yet the 8th-grade gap widens significantly from −0.25% in 2000 (non-significant) to −8.06% in 2011 (a −7.81-percentage-point difference; *z* = −5.08; *p* < 0.0001) and 10th-grade municipal schools cross zero.
- **Model sensitivity (thesis Figure 17):** the closure signal is stable across five models (−4.04 to −5.38 points; *p* ≤ 0.019), but the fourth model (Language in the Metropolitan Region) ran on a single regional cluster with missing standard errors, and the second OLS neither dropped controls nor clustered by school.
- **Median imputation (thesis Figure 18):** the closure signal withstands imputation (−5.09 vs. −5.21 and −5.11 points; *p* < 0.001), yet actual coverage rises from 71.9% to 81.3% (80.4% over the code's diagnostic base), never the 90% cited.

All 34 judgements are documented case by case in Table A4 of Annex I.
{: .text-justify}

At the same time, the panel quantifies a {% include gloss-term.html lang="en" term="shadow of death" def="Observable deterioration of a school several years before its permanent exit from the register, a concept introduced in industrial economics by Griliches and Regev (1995)." example="A school that loses students faster than teachers shows fewer pupils per teacher years before closing, without proving what caused the closure." %}—a concept introduced by Griliches and Regev—[^griliches1995] that was left undecomposed in 2014. Among schools with seven observable years prior to exit (retrospective conditioning that excludes early exits), the pupil–teacher ratio declines from 17.95 to 12.22, versus 20.31 among incumbents. Between 2004 and 2011 (59,808 municipal and subsidised-private observations), exiting schools already operated with 5.90 fewer pupils per teacher in municipal schools and 6.23 fewer in subsidised private schools, adding a descriptive contraction—without standard errors—of 0.216 and 0.148 pupils per teacher per year, a drop that is partly mechanical when enrolment falls faster than teaching staff.
{: .text-justify}

<figure class="align-center">
  <a class="image-popup" href="{{ '/assets/images/replica-tesis-establecimientos/sombra-de-la-muerte.webp' | relative_url }}" title="Figure 4 — The shadow of death" aria-label="Open Figure 4 enlarged">
    <img src="{{ '/assets/images/replica-tesis-establecimientos/sombra-de-la-muerte.webp' | relative_url }}" alt="Series with confidence intervals for the pupil–teacher ratio of exiting schools: falling from 17.95 to 12.22 over the seven preceding years, versus 20.31 among incumbents." loading="lazy" decoding="async">
  </a>
  <figcaption><strong>Figure 4</strong> — The "shadow of death": fewer pupils per teacher during the seven years prior to exit. Retrospective descriptive pattern conditioned on seven prior years, not a causal estimate. Source: own elaboration on the thesis data (1992–2012).</figcaption>
</figure>

## Spoonful 3: what carries over to the 2026 extension

Before adding more than a new decade, the audit separates which results pass on a common basis, how useful the early-warning model is, and how to tell genuine closures apart from administrative code removals. The carousel compares six recoverable pieces side by side.
{: .text-justify}

{% include evidence-carousel.html %}

All 34 judgements are closed with a verified independent third source (23 via original producer files, 9 via traceable reruns, and 2 via external discipline standards). The subsequent review completed the check on the most complex tables and figures without forcing a favourable verdict where evidence does not support it: thesis Figure 5 was verified as supported (6/6 bars and 40/40 points exact), while thesis Tables 5 and 8 and thesis Figures 4, 10, 13, 17, and 18 were resolved as 2014 editorial, specification, or partial-prose discrepancies, preserving honest archival limits (such as the original duration document storing predicted probabilities rather than coefficients).
{: .text-justify}

The thesis's predictive model (thesis Table 10) uses a {% include gloss-term.html lang="en" term="hazard rate (cloglog)" def="A discrete-time duration model (complementary log-log) that estimates the probability of leaving the register in a given year, conditional on remaining open the year before." example="It prevents negative probabilities or values above one when the annual event is rare." %} across 30,484 school-year observations in 7,460 RBDs and **237 raw RBD exits** (not confirmed effective closures). Trained on 2007–2008 (12,495 rows, 86 exits) with a fixed *ridge* penalty (parameter equal to 1) and evaluated prospectively on 2009–2011 (17,989 rows, 151 exits) while keeping the historical 2014 specification, the trade-off between {% include gloss-term.html lang="en" term="AUC and positive predictive value (PPV)" def="AUC measures how well a model ranks risk from highest to lowest (0.50 is chance and 1.00 is perfect ordering). PPV tells what share of flagged alerts corresponds to an actual exit." example="With an annual exit rate below 1%, a model with an AUC of 0.85 can still produce about 26 false alarms per true exit in the top decile (PPV near 3.7%)." %} is decisive. The model ranks risk well—AUC = 0.8517; the top decile captures 43.7% of exits (66 of 151) and the top quintile 69.5%, a lift of 4.4—yet in that top decile it flags roughly 1,799 rows to catch 66 (**PPV ≈ 3.7%**, about **26 false alarms per hit**), underpredicts the level (0.60% predicted vs. 0.84% observed), and improves the Brier score by barely 1.5% (0.008196 vs. 0.008324 without a model). Moreover, because it predicts raw RBD exits, part of that ranking ability may reflect administrative recodings.
{: .text-justify}

To move beyond the 1992–2012 raw count (2,069 RBD exits), longitudinal student linkage from 2004 onward enabled the {% include gloss-term.html lang="en" term="inferred closure rule (RCID v1)" def="A three-stage nested filter that cleans administrative RBD exits using longitudinal student trajectories, removing annexes, code replacements, and block absorptions." example="If nearly all students from a disappearing school reappear together in a single stable receiving school, the rule classifies it as an absorption rather than an effective closure." %}, **defined in this instalment and subject to empirical validation in Part II**. Over 2005–2025, level D0 totals 1,981 permanent closures with prior enrolment; D1 deducts directory continuities, annexes, and RBD replacements (1,807); and D2 further removes block absorptions (at least 70% of students transferred to a single stable receiving school, among schools with 10 or more baseline and assigned students, with a destination HHI of at least 5,000), leaving **1,678 inferred closures** including 2025 censored events (1,382 in 2005–2015 and 296 in 2016–2025) and **1,648** in the strict version with a complete observed following year (1,382 and 266, deducting 30 recent still-censored events). It is an auditable empirical inference, not the legal certainty of a ministerial resolution.
{: .text-justify}

## Closing: from verification to extension

The audit closes the 2014 results into three third-source-verified groups: 18 supported findings, 15 errors or nuances exclusive to 2014 already measured and corrected, and 1 corrected shared scale error, with zero open errors today and zero inconclusive judgements.
{: .text-justify}

{: .table-caption}
**Table 2.** What public use holds up and where the evidence ends

| Result | Reasonable public use | What it does not authorise |
|---|---|---|
| Reallocation across sectors, 1992–2012 | Historical diagnosis of sectoral change | Attributing it causally to a reform |
| Vulnerability in Greater Santiago (thesis Table 2) | Describing the prior vulnerability gap between exiting and incumbent schools | Generalising to all of Chile or attributing closure effects |
| Lagged SIMCE and enrolment (thesis Table 7) | Separating permanent between-school differences from within-school changes (CRE) | Interpreting between-school association as a causal demand response |
| Pupil–teacher ratio and *cloglog* hazard rate | Candidate to prioritise preventive monitoring only after recalibration and distributive audit; validated only on 2009–2011 raw exits (AUC = 0.8517; PPV ≈ 3.7% in the top decile) | Using them as an automatic closure rule or inferring causality |
| Corrected HHI | Describing municipal concentration on the canonical 0–10,000 scale | Inferring the effect of competition on closures or mobility |
{: .table--compact .table--scroll}

### From describing exit to evaluating the transition

An administrative panel describes flows and risk signals, yet adding controls or more years **does not build the missing counterfactual** (what would have happened without the reform or closure). The next instalments follow three routes under explicit conditions:
{: .text-justify}

{: .table-caption}
**Table 3.** Analytical routes of the series and minimum conditions

| Route | Question and design | Minimum condition for interpretation |
|---|---|---|
| **Descriptive/predictive alert** | Model transitions across active, hollowing, temporary suspension, and closure; evaluate out of sample. | Temporal validation, probability calibration, and distributive audit; guides monitoring, does not estimate effects. |
| **Staggered reform** | Evaluate changes associated with SLEP or the School Admission System (SAE, its Spanish acronym) via difference-in-differences and cohort event studies. | Verified dates, plausible parallel trends, no anticipation, and control of network interference. |
| **Consequences of closure** | Track individual trajectories of school progress, enrolment, and higher education with comparable groups. | Auditable closure rule, sufficient common support, and control of prior selection before speaking of causal harm. |
{: .table--compact .table--scroll}

In a school market where some schools close and others open, so-called "creative destruction" promises to renew supply, yet Chilean evidence warns of costs in grade repetition, dropout, and community cohesion.[^grau2018][^nunez2014] The public-policy problem is neither preventing every closure nor celebrating every turnover, but finding out **who absorbs the cost of transition**.
{: .text-justify}

{% assign part_five_post = site.posts | where: 'ref', 'vaciamiento-escolar-reconversion-cuidados' | where: 'lang', 'en' | first %}From this audited 1992–2012 baseline, the series moves forward in four instalments: [Part II]({{ '/datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/' | relative_url }}) examines school turnover and territorial networks between 2015 and 2026 and puts RCID v1 to an empirical test; [Part III]({{ '/datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/' | relative_url }}) follows the school trajectories of displaced students from 2005 onward; [Part IV]({{ '/datos/educacion/politica-publica/cierre-escolar-educacion-superior-causal-ml/' | relative_url }}) evaluates their transition to higher education; and {% if part_five_post %}[Part V]({{ part_five_post.url | relative_url }}){% else %}Part V (forthcoming){% endif %} maps school hollowing and public conversion towards care services.
{: .text-justify}

An RBD may disappear from the official directory. **A student's trajectory does not restart when that happens.**
{: .text-justify}

*Revision note (2026-12-13):* revised edition with full closure of all 34 judgements documented in [Methodological annex I]({{ '/datos/educacion/politica-publica/replica-tesis-establecimientos-educacionales/anexo-metodologico/' | relative_url }}); individual Ministry of Education microdata are access-restricted (audited aggregated summaries are published on this site) and the accompanying Spanish podcast ([Spotify](https://open.spotify.com/episode/7ho9naqSgAotsTfcsBmOwc), [Apple Podcasts](https://podcasts.apple.com/cl/podcast/id6811713988)) reflects the 2026-10-17 edition.
{: .text-justify}

---

## References

[^tesis]: Labra Olivares, Cristián A. *Patrones de entrada y salida de establecimientos educacionales en Chile (1992-2012)*, master's thesis, Universidad de Chile, 2014. Advisor: Daniel Hojman T.

[^fn3]: In the Stata output for thesis Table 6, the printed parameters are log standard deviations: the between-municipality (random-intercept) variance is 265.6—that is, $$e^{2 \times 2.791}$$—and the residual variance is 2,079.7—that is, $$e^{2 \times 3.82}$$—which were left unexponentiated and crossed in the original 2014 RTF table. Because 2,079.7 is derived from a logarithm rounded to two decimal places (3.82 ± 0.005), the effective figure is roughly 2,080.

[^grau2018]: Grau, Nicolás; Hojman, Daniel; Labra, Cristián; Mizala, Alejandra. [Destructive Creation: School Turnover and Educational Attainment]({{ '/assets/docs/doc_trabajo_destruccion_labra_mizala_hojman_grau.pdf' | relative_url }}), working paper SDT 396, Department of Economics, Universidad de Chile, 2014; Grau, Nicolás; Hojman, Daniel; Mizala, Alejandra. [School closure and educational attainment: Evidence from a market-based system](http://www.econ.uchile.cl/uploads/publicacion/b5a96b0864935586496a4959e10220c588993d2b.pdf), *Economics of Education Review* 65, 1–17, 2018. [DOI](https://doi.org/10.1016/j.econedurev.2018.05.003) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closure+and+educational+attainment%3A+Evidence+from+a+market-based+system&doi=10.1016%2Fj.econedurev.2018.05.003)

[^paredes2018]: Paredes, Ricardo D.; Fresard, Matías. Voucher y cierre de escuelas en Chile, *Estudios Públicos* 151, 7–27, 2018.

[^nunez2014]: Núñez, Carmen Gloria; Solís, Camila; Soto, Rodrigo. [¿Qué sucede en las comunidades cuando se cierra la escuela rural?](https://revistas.javeriana.edu.co/index.php/revPsycho/article/download/3602/8527), *Universitas Psychologica* 13(2), 615–625, 2014. [DOI](https://doi.org/10.11144/Javeriana.UPSY13-2.qscc) · [Scholar](https://scholar.google.com/scholar_lookup?title=%C2%BFQu%C3%A9+sucede+en+las+comunidades+cuando+se+cierra+la+escuela+rural%3F+Un+An%C3%A1lisis+Psicosocial+de+la+Pol%C3%ADtica+de+Cierre+de+las+Escuelas+Rurales+en+Chile&doi=10.11144%2FJaveriana.UPSY13-2.qscc)

[^regimenes]: Biblioteca del Congreso Nacional de Chile. [History of Decree-Law No. 3063](https://www.bcn.cl/historiadelaley/historia-de-la-ley/vista-expandida/8363/); [Law No. 19247](https://www.bcn.cl/leychile/navegar?idNorma=127911); [Law No. 20248](https://www.bcn.cl/leychile/navegar?idNorma=269001); [Law No. 20845](https://www.bcn.cl/leychile/Navegar?idNorma=1078172&idParte=9605200&idVersion=2222-02-02); [Law No. 21040](https://www.bcn.cl/leychile/Navegar?idNorma=1111237&idParte=9853075).

[^christensen2018]: Christensen, Garret; Miguel, Edward. [Transparency, Reproducibility, and the Credibility of Economics Research](https://doi.org/10.1257/jel.20171350), *Journal of Economic Literature* 56(3), 920–980, 2018. [Scholar](https://scholar.google.com/scholar_lookup?title=Transparency%2C+Reproducibility%2C+and+the+Credibility+of+Economics+Research&doi=10.1257%2Fjel.20171350)

[^clemens2015]: Clemens, Michael A. [The Meaning of Failed Replications: A Review and Proposal](https://doi.org/10.1111/joes.12139), *Journal of Economic Surveys* 31(1), 326–342, 2017 (online 2015). [Scholar](https://scholar.google.com/scholar_lookup?title=THE+MEANING+OF+FAILED+REPLICATIONS%3A+A+REVIEW+AND+PROPOSAL&doi=10.1111%2Fjoes.12139)

[^herndon2013]: Herndon, Thomas; Ash, Michael; Pollin, Robert. [Does high public debt consistently stifle economic growth?](https://doi.org/10.1093/cje/bet075), *Cambridge Journal of Economics* 38(2), 257–279, 2014 (online 2013). [Scholar](https://scholar.google.com/scholar_lookup?title=Does+high+public+debt+consistently+stifle+economic+growth%3F+A+critique+of+Reinhart+and+Rogoff&doi=10.1093%2Fcje%2Fbet075)

[^hamermesh2007]: Hamermesh, Daniel S. [Viewpoint: Replication in economics](https://doi.org/10.1111/j.1365-2966.2007.00428.x), *Canadian Journal of Economics* 40(3), 715–733, 2007. [Scholar](https://scholar.google.com/scholar_lookup?title=Viewpoint%3A+Replication+in+economics&doi=10.1111%2Fj.1365-2966.2007.00428.x)

[^mundlak1978]: Mundlak, Yair. [On the Pooling of Time Series and Cross Section Data](https://doi.org/10.2307/1913646), *Econometrica* 46(1), 69–85, 1978. [Scholar](https://scholar.google.com/scholar_lookup?title=On+the+Pooling+of+Time+Series+and+Cross+Section+Data&doi=10.2307%2F1913646)

[^chamberlain1982]: Chamberlain, Gary. [Multivariate Regression Models for Panel Data](https://doi.org/10.1016/0304-4076(82)90094-X), *Journal of Econometrics* 18(1), 5–46, 1982. [Scholar](https://scholar.google.com/scholar_lookup?title=Multivariate+regression+models+for+panel+data&doi=10.1016%2F0304-4076%2882%2990094-X)

[^dojftc]: U.S. Department of Justice; Federal Trade Commission. *Horizontal Merger Guidelines*, 2010 (high-concentration threshold at HHI = 2,500), and *Merger Guidelines*, 2023 (updated threshold at HHI = 1,800).

[^griliches1995]: Griliches, Zvi; Regev, Haim. [Firm productivity in Israeli industry 1979–1988](https://doi.org/10.1016/0304-4076(94)01601-U), *Journal of Econometrics* 65(1), 175–203, 1995. [Scholar](https://scholar.google.com/scholar_lookup?title=Firm+productivity+in+Israeli+industry+1979%E2%80%931988&doi=10.1016%2F0304-4076%2894%2901601-U)
