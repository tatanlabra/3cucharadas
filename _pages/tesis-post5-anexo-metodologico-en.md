---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Part V methodological annex: IVCO protocol, sensitivities, and territorial traceability"
description: "Formal definition of the IVCO index, anti-PIE/SEP guard, Jaccard sensitivity checks, Care Map WFS overlay (2023–2024 cutoff), 2015–2026 data sources, and 16-region summary for Chile."
permalink: /datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/anexo-metodologico/
ref: tesis-post5-anexo-metodologico
lang: en
author: clabra
author_profile: true
math: true
toc: true
toc_sticky: true
table_contract: explicit-v1
last_modified_at: 2026-12-18 19:00:00 -0300
published: true
scientific_status: DESCRIPTIVE_ONLY
readiness: READY_FOR_PUBLICATION
---

<!-- SCIENTIFIC_STATUS: DESCRIPTIVE_ONLY; READINESS: READY_FOR_PUBLICATION. -->

{% include thesis-series-nav.html current=5 %}

The [main article]({{ '/datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/' | relative_url }}) presents the sustained school enrollment-decline diagnosis, the regional shortlist, indicative pathways for co-use or adaptive reuse into care infrastructure, and its institutional anchoring in Chile's SNAC Law 21,805. This annex documents the universe, the IVCO formula (Spanish acronym *Índice de Vaciamiento y Capacidad Ociosa*, retained for protocol traceability), anti-false-positive guards, the five sensitivity tests (S1–S5), the community safeguard flag, distance auditing, and measurement boundaries.

## 1. Official data sources and epistemic boundaries

The diagnosis integrates public administrative sources dated through December 2026, with zero personal identifiers or microdata in any public artifact:

| Source | Coverage | Role in the screening |
|---|---|---|
| MINEDUC Enrollment, Directory, Classes & Teachers | 2015–2026 (including official 2026 cut) | Regular enrollment trajectories, active classes, classroom teaching hours (`HH_A`), total teacher headcount (`DC_TOT`), governance sector, and coordinates |
| MINEDUC School Admission System (SAE 2025) | 2025 process / 2026 admission | Offered vacancies, first-choice applications, and unfilled seats at nearby tuition-free receiving schools |
| MINEDUC Early Childhood Education | 2025 | Municipal enrollment in nursery and middle levels (ages 0–3) to benchmark coverage gaps |
| INE Population & Housing Census | 2024 (18,480,432 residents) | Municipal population by urban/rural area across ages 0–3, 6–17, 65+, and 80+, disability, and self-care difficulty |
| MDSF CASEN Household Survey | 2024 (218,367 respondents) | Functional dependency prevalence (65+) and share lacking external care support by region and urban/rural area |
| IDE Chile / Ministry of National Assets — Care Map (WFS) | 2023–2024 cutoff (11 georeferenced layers) | Existing care infrastructure (ELEAM, CEDIAM, Referral Centers, CCCP, PRLAC 90, Chile Cuida 140, SENADIS, 4-to-7 Program, HEPI) to rank operational supply gaps |
{: .table--compact .table--scroll}

**Declared boundaries.** First, this exercise is a descriptive screening to prioritize on-site technical assessments; it does not recommend closing any school and it estimates no causal effects. Routes 1 and 3 describe scenarios that, if adopted, would imply closing the school; here they only indicate where a tuition-free receiver with verified slack exists in registries, always subject to on-site inspection and community decision. Second, MINEDUC does not publish floor area, structural condition, or blueprints: "proxy seats" are the gap between the historical Top-3 mean enrollment and 2026 enrollment, an indirect indicator not validated against physical plans that counts students who are no longer there, not available space. Third, the aggregate-only reporting rule (national and regional) for private-subsidized schools governs **schools in critical enrollment decline** (the State does not own those buildings), without precluding naming verified tuition-free private-subsidized schools as candidate local receivers in the shortlist; sensitivity `S5` (§4) quantifies the effect of requiring strictly public receivers. Fourth, the locally available CASEN 2024 file provides regional-by-area expansion weights, so fine-grained municipal demand relies on the full 2024 Census (no sampling error). Fifth, the Care Map WFS layers reflect the 2023–2024 cutoff (prior to the 2025 expansion announced to 215 PRLAC municipalities), and the 729 ELEAM records combine private authorized, subsidized, and public SENAMA residences without reporting available beds or fees.

## 2. Eligible universe, robust peaks, and IVCO formula

The eligible universe covers schools active in 2026 (`ESTADO_ESTAB = 1`) with positive regular primary/secondary enrollment (excluding adult-only and special-education-only schools), at least five years of observed history in 2015–2025, and a historical reference enrollment of at least 40 students. To avoid single-year anomalies, reference enrollment, classes, and classroom hours are defined as the **mean of the three highest years** in 2015–2025 (*Top-3 peak*), and the baseline student-teacher ratio is evaluated at the peak enrollment year.

**Universe boundaries relative to Part II.** Out of **4,512 active regular public schools** in 2026, the eligibility filter excludes **1,170 schools (25.9%)**: **1,169** record a Top-3 mean below 40 students (**1,160 rural** and **9 urban**, five of them also with fewer than five years of history) and **1** exceeds 40 students but has fewer than five observed years. By design, IVCO omits historically small rural micro-schools—which resemble the low-enrollment pre-closure profile documented in Part II—because small student counts create extreme percentage swings. Likewise, the `ESTADO_ESTAB = 1` filter excludes the **29 closures in 2025** and **63 provisional 2026 exits** (46 closed, 12 in recess, and 5 other status changes or absences) documented in Part II: those 92 exit records merit a parallel audit of title, actual occupancy, and RBD-to-building mapping before intervening in schools with active students.

Across **3,342 eligible public schools** (Municipal Corporations, DAEM, and SLEP) and **2,917 eligible private-subsidized schools**, IVCO combines four components on a 0–100 scale:

$$\text{IVCO} = 100 \times \left(0.35\,C_1 + 0.25\,C_2 + 0.25\,C_3 + 0.15\,C_4\right)$$

- **$$C_1$$ (35% weight):** relative 2026 regular enrollment contraction vs. Top-3 mean, clipped to $$[0, 1]$$: $$C_1 = \text{clip}\!\left((P_{\text{mat}} - M_{2026}) / P_{\text{mat}},\ 0,\ 1\right)$$.
- **$$C_2$$ (25% weight):** relative active-class contraction vs. Top-3 mean, clipped to $$[0, 1]$$: $$C_2 = \text{clip}\!\left((P_{\text{classes}} - K_{2026}) / P_{\text{classes}},\ 0,\ 1\right)$$.
- **$$C_3$$ (25% weight):** guarded dual teacher signal (`AFP-01`): $$C_3 = 0.60\,C_{3,\text{hh}} + 0.40\,\mathbb{I}_{\text{AFP-01}}\,C_{3,\text{md}}$$, where $$C_{3,\text{hh}} = \text{clip}\!\left((P_{\text{hh}} - HH_{2026}) / P_{\text{hh}},\ 0,\ 1\right)$$, $$C_{3,\text{md}} = \text{clip}\!\left((R_{\text{peak}} - R_{2026}) / R_{\text{peak}},\ 0,\ 1\right)$$, and $$\mathbb{I}_{\text{AFP-01}} = 1$$ **only when simultaneously $$\Delta M \le -15\%$$ and $$\Delta DC_{\text{tot}} \le 0\%$$**. If headcount grew—through PIE, SEP, Law 20,903, or any unobserved source—$$\mathbb{I}_{\text{AFP-01}} = 0$$ while $$C_{3,\text{hh}}$$ keeps operating. Missing values or zero denominators map to 0.
- **$$C_4$$ (15% weight):** recent decline persistence ($$C_{4,\text{slope}} = \text{clip}(-\beta_{2021\text{–}2026} / 0.15,\ 0,\ 1)$$, with annualized relative linear slope $$\beta$$) combined with low SAE 2025 demand ($$C_{4,\text{sae}} = \text{clip}(1 - \min(\text{apps}_{p1}/\text{vacancies},\ 1),\ 0,\ 1)$$): $$C_4 = 0.50\,C_{4,\text{slope}} + 0.50\,C_{4,\text{sae}}$$; when vacancies are missing or 0 (`sae_missing_flag`), $$C_4 = C_{4,\text{slope}}$$.

Under sensitivity `S4`, scores scale by:

$$\text{IVCO}_{S4} = \text{IVCO}\times\left(0.70 + 0.30\,\text{clip}\!\left(\ln(1+\text{seats})/\ln(1+q_{95}),\ 0,\ 1.2\right)\right)$$

### Empirical threshold calibration and anti-false-positive guard

Because no physical floor-area ground truth exists in public registries, thresholds were calibrated to empirical quantiles of the eligible public network ($$N = 3{,}342$$: $$p_{50} = 12.76$$, $$p_{75} = 22.33$$, $$p_{85} = 28.24$$, $$p_{90} = 32.70$$, $$p_{95} = 39.69$$):

1. **Tier 1 — Critical enrollment decline ($$\text{IVCO} \ge 30.0$$, approx. $$p_{87}$$ of the eligible public network: 12.7% of schools reach that value):** requires enrollment loss $$\ge 25\%$$, at least 25 proxy seats, non-positive 2021–2026 slope, at least two year-on-year drops in 2022–2026, and effective contraction in classes ($$\ge 1$$) or teacher hours/headcount ($$\le -10\%$$)—or an enrollment loss $$\ge 40\%$$ even when classes, hours, and headcount hold (the "fixed staff" label: 14 of the 331 critical schools).
2. **Tier 2 — Edge / early-watch cases ($$\text{IVCO} \ge 20.0$$ without meeting every Tier 1 condition):** requires enrollment loss $$\ge 20\%$$, at least 20 lost seats, slope $$\le 0$$, and at least two drops in 2022–2026. Of the 424 eligible public schools with $$\text{IVCO} \ge 30.0$$, 331 classify into Tier 1, 36 move to edge cases (out of 465 public edge cases), and **57 carry no alert** because they do not meet Tier 2 operational criteria (**47** accumulate fewer than 20 proxy seats, **18** show a positive 2021–2026 slope, **4** record fewer than two drops in 2022–2026, and **2** drop by less than 20%; non-exclusive criteria). In the shortlist, edge cases only fill up to 5 rows in regions with fewer than 5 critical schools, always explicitly labeled as edge cases.

Guard **AFP-01** switched off the ratio term in **839 public schools** (**1,432** including private-subsidized) whose student-teacher ratio (distinct from *class size*) fell by 15% or more while they lost less than 15% of enrollment or expanded their teaching staff. The guard does not remove them from the universe: 768 carry no alert, 60 are edge cases, and 11 are critical on the remaining signals. The PIE student share does not distinguish the two groups (median of 32.3% in guarded public schools and 35.0% in critical public schools); the "support hiring" reading is consistent with the pattern, but the screening does not observe what funded each hire.

## 3. Precedence rules for indicative territorial pathways

Shortlist pathways are mutually exclusive and exhaustive, applied in strict precedence order over a hardened pool of tuition-free receiving schools (excluding critically contracting schools, SAE-oversubscribed schools where `first-preference applications > vacancies`, micro-schools outside the consolidated universe, and private-subsidized schools charging fees or lacking tuition-free verification). Every receiver must cover **every education level** taught by the origin school (subset coverage for Basic and Secondary) and available slack is **deducted sequentially** in descending IVCO order to eliminate double-counting and mutual cycles:

1. **Rural Territorial Protection / Community Co-Use (`AFP-02`):** any rural school without a valid tuition-free receiving school holding verified remaining slack ($$\ge 1.2\times$$ origin enrollment) within 5.0 km on the real road network **among up to the eight nearest valid same-region tuition-free candidates** (or lacking any land road link, such as island schools under `use_ferry = 0`) is shielded from transfer. Confirming definitive isolation on site requires expanding the search beyond eight candidates and checking cross-border municipal options.
2. **Route 3 · Assess reuse (subject to receiver & consultation):** verified nearby tuition-free receiver with remaining slack within operational road radius (2.5 km urban / 5.0 km rural in Valhalla), severe enrollment contraction ($$\le 50$$ students or $$\ge 55\%$$ drop), and elevated territorial care demand at the municipal or regional (CASEN) level (Census 2024 `65+/6–17` ratio $$\ge \max(0.95,\ \text{median } 0.922)$$, or CASEN 65+ dependency $$\ge 17.41\%$$ with `pob_80_mas >= 800`, or 0–3 ECEC coverage—Sala Cuna + Nivel Medio—below the national median of **47.19%** with `pob_0_3 >= 300`). Both this route and Route 1 describe scenarios that, if adopted, would imply closing the school; the receiver-with-slack condition is a registry feasibility filter, never a settled transfer. Any potential reuse remains subject to community consultation and an on-site building-code and physical-plant audit (MINSAL Decree 20/2021 in force since October 2025, OGUC, and Law 20,422; Yu, Ishii, and Qu 2026).
3. **Route 1 — Voluntary Transfer to Nearby Receiving School:** verified receiver with $$\ge 1.2\times$$ remaining slack within operational radius, enrollment $$\le 80$$ or $$\ge 45\%$$ drop, not assigned to Route 3.
4. **Route 2 — Shared Co-Use (School-Complex):** retains $$> 80$$ students or lacks a single receiver with sufficient remaining slack within road radius, while losing at least two classes (or one in schools with $$\le 5$$ baseline classes). Informed by South Korea's *School Complex Facilities* model (Jeong and Yoo 2026), subject to on-site physical separation verification.
5. **On-Site Technical Assessment (No Pre-Assigned Route):** exhaustive residual category for all remaining cases.

> **Note on 2024 Census statistical age secrecy.** In INE's public person microdata (`personas_censo2024.parquet`), age is suppressed in **51 small rural municipalities** (`151,199` residents = `0.82%` of Chile's `18,480,432` population), so the national age totals cited (`2,560,690` aged 65+, `2,911,505` aged 6–17, and `668,159` aged 0–3) cover the **295 municipalities** with non-suppressed age microdata (`99.18%` of residents). Four shortlisted rural schools (*Empedrado*, *Ninhue*, *Lago Verde*, and *Cisnes*) belong to suppressed municipalities (`n=150` in Figure 3 Panel B); the explorer explicitly discloses INE secrecy and shows the complementary `60+/6–17` ratio from aggregated `zona_localidad` counts without mixing age definitions.

## 4. Sensitivity tests (S1–S5), community safeguard, and road-distance audit

To check whether the shortlist depends on arbitrary weights, four independent perturbations first tested Top-5 regional stability ($$N = 74$$ RBDs across the 15 regions with cases, as Tarapacá has 0 critical and 0 edge cases):

| Perturbation | Description | Global Top-5 Jaccard | Mean regional Jaccard | Spearman rank corr. | Overlap |
|---|---|---:|---:|---:|---:|
| S1 · Equal weights | 25% weight for each IVCO component | 0.741 | 0.768 | 0.993 | 63 / 74 |
| S2 · 2018–2026 window | Top-3 peak restricted to 2018–2025 | 0.701 | 0.724 | 0.891 | 61 / 74 |
| S3 · Hours/headcount only | Removes student–teacher ratio from $$C_3$$ | 0.701 | 0.730 | 0.964 | 61 / 74 |
| S4 · Absolute scale | Additional weight for $$\ln(1 + \text{idle seats})$$ | 0.741 | 0.768 | 0.988 | 63 / 74 |
{: .table--compact .table--scroll}

The *Jaccard* index divides matches by all schools appearing in either list (for example, $$63 / (74 + 74 - 63) = 0.741$$). Across the four perturbations, global Jaccard stays between **0.701 and 0.741** (above the prespecified 0.60 threshold), and the Spearman rank correlation, computed over the whole eligible universe, ranges from **0.891 to 0.993** (0.8905 to 0.9927). Stability holds in aggregate: the minimum regional Jaccard is 0.429 in all four perturbations, meaning that in the least stable region three of five schools match.

**Road-network distance audit (Valhalla 3.9.3) and sequential capacity allocation.** Real road routing (`sources_to_targets` in driving and pedestrian modes, `use_ferry = 0`) was run across all 154 shortlisted public schools against up to eight nearest valid same-region tuition-free receiving schools (strict level-subset coverage, non-critical, non-oversubscribed in SAE), deducting assigned enrollment sequentially in descending IVCO order to guarantee simultaneous feasibility (zero mutual cycles, zero overbooked receivers). The engine routed **149 schools** on the land road network; the **remaining 5** are island schools or very distant reference pairs (`> 68–138 km`, already in Route 2 or `AFP-02`). Evaluating eight candidates changed the optimal receiving school in **40 cases** compared with straight-line proximity, and sequential slack accounting reassigned **5 schools** once the first candidate's slack was consumed. The measured empirical road-circuity ratio (148 pairs with geodesic distance ≥ 100 m and valid ratio in [0.8, 10.0]: 118 urban and 30 rural) has an overall median of **1.39×** (**1.40×** urban, **1.36×** rural; 90th percentile **1.87×**). Reclassifying on real road distance (`<= 2.5 km` urban / `<= 5.0 km` rural) and remaining slack shifted **22 of the 154 schools (14.3% of the shortlist; 28.6% of the 77 geodesic transfer or reuse routes)**—compared with 16 (10.4%) under the uniform 1.30×/1.45× circuity check: **8 rural schools** moved to Rural Protection (including *García Hurtado* in Cañete, 4.47 to 6.61 km; *Santa Margarita* in Galvarino, 4.42 to 5.72 km; and *Berta Hidalgo* in Salamanca, 3.26 to 5.13 km), **13 urban schools** moved to Route 2 Shared Co-Use (including *Liceo N.º 4 Isaura Dinator* in Santiago under strict Basic+Secondary level matching, and *Colegio Miraflores* in Viña del Mar, 2.39 to 4.41 km), and **1 urban school** moved to On-Site Assessment. The final road-verified counts are **67** Route 2 (22,523 proxy seats), **29** Route 3 (5,554), **26** Route 1 (4,070), **25** Rural Protection (985), and **7** On-Site Assessment (1,007). Two operational nuances accompany these counts: first, **13 of the 154 schools** sit within **$$\pm 10\%$$** of the road cutoff (`near_distance_threshold` in the public CSV); second, across the **55 schools** in transfer-based pathways (26 Route 1 and 29 Route 3), the verified tuition-free candidate is public in **30** cases (19 SLEP, 9 Municipal DAEM, 2 Municipal Corp.), **tuition-free private-subsidized in 24 (43.6%)**, and **delegated administration in 1 (1.8%)** (`nearest_receiver_depe` in the CSV and `rec_depe` in the viewer). The open CSV preserves `rural_isolated_protected` (25, Valhalla basis), `rural_isolated_protected_geodesic` (17, prior geodesic traceability), and `modalidad_a_evaluar` (working hypothesis for on-site review).

**Sensitivity `S5` (strictly public receivers only) and community safeguard flag.** Without altering the prespecified primary classification (`67/29/26/25/7`), two complementary filters audit the **55 schools** in transfer pathways (26 Route 1 and 29 Route 3):

1. **Sensitivity `S5` (strictly public receiver—SLEP, Municipal DAEM, or Municipal Corp.):** **30 of 55 (54.5%)** retain a strictly public receiver (18 in Route 1 and 12 in Route 3), while **25 (45.5%)**—**24** with a tuition-free private-subsidized receiver (43.6%) and **1** delegated administration (1.8%)—would shift to Route 2 co-use or on-site technical assessment if public policy ruled out transferring students to private or delegated operators.
2. **Community safeguard flag (`resguardo_comunitario_flag`):** activates in schools hosting SERNAMEG's **4-to-7 Program**, recording **PIE $$\ge 40\%$$** in 2026, or classified as **Critical (fixed staff)** (enrollment $$\le -40\%$$ with no reduction in classes or teaching hours). Across the full 154-school shortlist, **64** trigger at least one safeguard (16 with 4-to-7 Program, 51 with PIE $$\ge 40\%$$, and 4 fixed staff; 90 unflagged). Among the **55** schools in transfer pathways, **30 (54.5%)** trigger a safeguard—for example, *Esc. República de Francia* in Arica meets all three criteria (4-to-7 Program, 48.8% PIE, and fixed staff)—requiring priority review before any transfer; combining both filters (strictly public `S5` **and** no safeguard flag) leaves **17 of 55** schools (**12** in Route 1 and **5** in Route 3).

| Transfer-route subset | Total | Public receiver (`S5`) | Non-public → co-use/eval. (`S5`) | 4-to-7 Program | PIE ≥ 40% | Fixed staff | Safeguard (union) | Public & unflagged |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Route 1 · Voluntary transfer | 26 | 18 (11 SLEP, 6 DAEM, 1 Corp.) | 8 (8 priv.-sub.) | 4 | 7 | 2 | 9 | 12 |
| Route 3 · Assess reuse | 29 | 12 (8 SLEP, 3 DAEM, 1 Corp.) | 17 (16 priv.-sub., 1 deleg. adm.) | 3 | 20 | 1 | 21 | 5 |
| **Total transfer routes** | **55** | **30 (54.5%)** | **25 (45.5%)** | **7** | **27** | **3** | **30 (54.5%)** | **17 (30.9%)** |
{: .table--compact .table--scroll}

## 5. Existing care supply from the official Care Map (2023–2024 cutoff)

To benchmark demographic demand (where the CASEN 2024 median across region-by-area territories for 65+ functional dependency is **17.4%**, `17.41%` in `post5_hollowing_national_summary_v1.json`) against recorded care infrastructure, 11 official OGC WFS layers from Chile's **Care Map** (IDE Chile / Ministry of National Assets / ECLAC GeoServer, 2023–2024 cutoff, SHA-256 cached locally) were overlaid with canonical municipality normalization (`AISÉN→AYSÉN`, stripping parenthetical sector suffixes in CCCP) and a **spatial plausibility check (`<= 20 km` to schools in the declared municipality)**: **729** ELEAM residences (correcting *ELEAM Sanatorio Santa Elisa (Mariquina)*'s miscoded municipality label from La Unión to Mariquina; all records omit private-vs-public and bed-fee splits, so "no ELEAM" acts as a conservative lower bound on shortage), **127** spatially validated CEDIAM and referral day centers (out of 130 municipal records; 3 misgeocoded pins—Quintero in Valparaíso, Pozo Almonte in Chaitén, and San Ignacio—were excluded from distances/map while preserving municipal counts), **43** Tutored Housing Condominiums, **37** Home-Care Centers, **90** baseline PRLAC municipalities, **140** prioritized *Chile Cuida* municipalities, **45** Community Care and Protection Center progress records (**34** with spatially validated coordinates: **26** under construction, **7** qualified, and **1** under evaluation; 7 lack valid coordinates and 4 out-of-municipality pins in Illapel, Chanco, Padre Las Casas, and Melipeuco were excluded from distances/map; median geodesic distance to any validated CCCP: **26.9 km** across the 154 schools, with 131 over 5 km), **31** SENADIS residences, **327** schools with SERNAMEG's **4-to-7 Program** (matched by RBD), and **39** HEPI spaces. All distances to care facilities are measured **in straight-line (geodesic) distance** to keep them distinct from Valhalla road routing between schools. Complementarily, the 2025 MINEDUC Early Childhood dataset (Sala Cuna + Nivel Medio, filtered on official numeric `DEPENDENCIA` codes) shows that across the 80 shortlisted municipalities, strictly public and state-delegated providers (JUNJI, Integra, VTF, Municipal, SLEP; codes 1, 4, 5, 6) account for a median **82.6%** of 0–3 enrollment (mean **82.0%**, min **44.5%**), while tuition-free provision including private-subsidized providers (excluding only private fee-charging code 3) has a median of **100.0%** (mean **99.1%**).

This supply layer **does not alter** the five prespecified Valhalla pathways (67 Route 2, 29 Route 3, 26 Route 1, 25 Rural Protection, and 7 On-Site Assessment); instead, it adds a gap layer over **existing operating supply** (`ELEAM` and `CEDIAM`, tracking the `34` spatially validated planned or under-construction CCCPs as a separate pipeline indicator):

| Indicative pathway (Valhalla) | Schools | No ELEAM in mun. | No CEDIAM in mun. | > 5 km CEDIAM | > 5 km CCCP (pipeline) | In Chile Cuida 140 | Median CEDIAM dist. |
|---|---:|---:|---:|---:|---:|---:|---:|
| Route 2 · Shared co-use | 67 | 10 (14.9%) | 16 (23.9%) | 16 (23.9%) | 53 (79.1%) | 53 (79.1%) | 2.61 km |
| Route 3 · Assess reuse | 29 | 6 (20.7%) | 10 (34.5%) | 13 (44.8%) | 25 (86.2%) | 21 (72.4%) | 4.38 km |
| Route 1 · Voluntary transfer | 26 | 3 (11.5%) | 10 (38.5%) | 8 (30.8%) | 23 (88.5%) | 23 (88.5%) | 2.94 km |
| Rural Protection (AFP-02) | 25 | 21 (84.0%) | 14 (56.0%) | 25 (100.0%) | 24 (96.0%) | 14 (56.0%) | 18.88 km |
| On-Site Assessment | 7 | 3 (42.9%) | 2 (28.6%) | 3 (42.9%) | 6 (85.7%) | 5 (71.4%) | 4.18 km |
| **Shortlist total** | **154** | **43 (27.9%)** | **52 (33.8%)** | **65 (42.2%)** | **131 (85.1%)** | **116 (75.3%)** | **3.60 km** |
{: .table--compact .table--scroll}

The `care_gap_tier` classification applies four **mutually exclusive boolean rules in strict precedence order** over operating supply (`com_has_cediam`, `d_cediam_km`, and `d_eleam_km`, without mixing pipeline CCCPs), adapting the *access-deserts* literature (Hillman 2016; Malik et al. 2018) as a **physical distance indicator to the nearest day center** (not beds or slots per dependent resident) and incorporating an anti-MAUP safeguard so urban schools with a neighboring CEDIAM within $$\le 2.0\text{ km}$$ across a municipal boundary are not flagged as lacking nearby coverage:

1. **No nearby day-care coverage inside Chile Cuida 140 (43 schools; 27.9%):** `((not com_has_cediam AND d_cediam_km > 2.0) OR d_cediam_km > 5.0) AND in_chile_cuida_140`.
2. **No nearby day-care coverage outside Chile Cuida 140 (29 schools; 18.8%):** `((not com_has_cediam AND d_cediam_km > 2.0) OR d_cediam_km > 5.0) AND not in_chile_cuida_140`.
3. **Partial or distant operating supply (52 schools; 33.8%):** covered under the distance rule above, yet `d_eleam_km > 2.0 OR d_cediam_km > 2.0`.
4. **Nearby operating supply (≤ 2 km) (30 schools; 19.5%):** `d_cediam_km <= 2.0 AND d_eleam_km <= 2.0`. As a separate pipeline indicator, only **9** of these 30 schools (5.8% of the shortlist) also lie within 5 km of a validated planned or under-construction CCCP.

In addition, exact RBD matching against SERNAMEG's layer identifies **16 shortlisted schools that appeared in the 2023–2024 cutoff with the 4-to-7 Program** (8 in Route 2, 4 in Route 1, 3 in Route 3, and 1 in On-Site Assessment—including *Esc. República de Francia* in Arica, *Esc. España* in Valparaíso, *Esc. Ramón Vinay Sepúlveda* in Chillán, and *Esc. Pudeto* in Ancud). Regarding national denominators cited in the main article: total national enrollment (3,467,024 in 2026 vs. 3,541,840 in 2025, a net drop of 74,816 students; 74,762 across active-directory schools) comes from official 2025–2026 MINEDUC enrollment tables (all schools and modalities), while the **4,512** active regular public schools (2,159 under SLEPs = 47.9%; vs. 2,320 of 4,839 when adult-only and special-education schools are included) come from the 2026 MINEDUC Directory filtered in `post5_hollowing_national_summary_v1.json`. The enriched dataset is published in the open CSV, in [viewer_data.json]({{ '/assets/data/tesis-post5/viewer_data.json' | relative_url }}), and in the standalone public anchors file [post5_audit_anchors.json]({{ '/assets/data/tesis-post5/post5_audit_anchors.json' | relative_url }}).

### 5B. Cutoff lag sensitivity (2025–2026): BIP pipeline as of Nov. 30, 2026, PRLAC (309), and CCCPs (76+)

Because the official WFS services behind `mapa-cuidados.mbienes.cl` remain frozen at their 2023–2024 cutoff (verified in December 2026), we tested whether subsequent approved or funded public investment narrows the observed gap. Annual **Integrated Project Bank (BIP) 2024–2027** tables published by MDSF on BIDAT (cutoff **2026-11-30**; **59,216** rows) were filtered to unique initiatives (`EBI_CODIGO`) with favorable technical approval (`RS`) or active/disbursed budget > 0, excluding non-building items (vehicles, buses, solar panels, bicycle racks, or clubhouses). Exact municipal matching (`CMN_CLAVE == cut_com`) across the **80** shortlisted municipalities identifies **158 initiatives** in **54 municipalities** (**121** of 154 schools), published in open format at [post5_bip_care_2024_2027.csv]({{ '/assets/data/tesis-post5/post5_bip_care_2024_2027.csv' | relative_url }}):

| BIP category (2024–2027, cutoff 2026-11-30) | National (`RS` / funded) | In 80 mun. (IDIs · mun.) | New cap. / exp. / retrofit in 80 mun. | Overlap on 2023–2024 deficit municipalities |
|---|---:|---:|---:|---|
| **ELEAM / Senior residences** | 5 (3 exec.) | 3 · 3 mun. | 1 · 1 mun. (`Linares`) | **2 of 36 no-ELEAM mun.** (`San Ignacio` exec., `Coyhaique` design); **0** new facilities (both replacements) |
| **CEDIAM / Senior Day Centers** | 22 (22 exec.) | 5 · 5 mun. | 3 · 3 mun. | **1 of 37 no-CEDIAM** (`Villa Alegre`) and **2 of 50 without nearby day care** (`Villa Alegre`, `Pencahue`) |
| **Community Care Centers (CCCP)** | 0 | 0 · 0 mun. | 0 · 0 mun. | Funded outside traditional BIP (MINVU Decree 27 & MDSF agreements) |
| **Tutored Housing (CVT)** | 34 (26 exec.) | 16 · 14 mun. | 14 · 12 mun. | 8 municipalities with schools lacking nearby day care; housing model distinct from CEDIAM/ELEAM |
| **Other Senior Centers** | 6 (6 exec.) | 3 · 3 mun. | 3 · 3 mun. | `Salamanca`, `Cabildo`, and `Pedro Aguirre Cerda`; community hubs distinct from clinical CEDIAM |
| **Nurseries & Kindergartens** | 281 (190 exec.) | 131 · 46 mun. (112 sch.) | **52 · 33 mun. (77 sch.)** | **13 IDIs in 6 of 22 rural-protected mun.** and 60 IDIs in 22 of 50 lacking nearby day care |
{: .table--compact .table--scroll}

Outside BIP, two SNAC expansions progressed rapidly in 2025–2026 without an open georeferenced 2026 registry on BIDAT or WFS yet: (1) the **Local Supports and Care Network (PRLAC)** expanded from 90/140 municipalities to **215** continuing municipalities in 2025 (roughly 37,000 households) and projects **309** in 2026 (Undersecretariat of Social Services **Resolution 2 of Jan. 30, 2026**, amending Res. Ex. 5/2025, Budget Item 24-03-351); because PRLAC provides home-based care, it widens municipal counterparts for shared-use review without closing the physical facility gap; and (2) **Community Care Centers (CCCP)** built via MINVU/MDSF surpassed **76** inaugurated sites in 2026 toward a **100**-center goal (versus 34 validated in the 2023–2024 WFS). In the territorial explorer, the BIP pipeline is surfaced at municipal level without altering the five Valhalla pathways or the 2023–2024 WFS gap rules.

## 6. Complete 16-region inventory

The table summarizes the eligible public universe ($$N_r$$), the size of critical enrollment decline, edge cases, the regional $$p_{95}$$ cutoff, the total selected for the downloadable shortlist, and the aggregate comparison with the private-subsidized sector. All counts refer to **educational establishments from the open MINEDUC Directory (public institutional entities by RBD, never individual student or person counts)**, so individual-privacy small-cell suppression does not apply to cells of 1 to 9 schools. The full dataset of **154 shortlisted public RBDs** is available for direct download in an open format: [post5_regional_shortlist.csv]({{ '/assets/data/tesis-post5/post5_regional_shortlist.csv' | relative_url }}).

| Region | Public eligible ($$N_r$$) | Critical public | % critical | Public proxy seats | Edge cases | $$p_{95}$$ cutoff | CSV selected | Priv.-sub. critical (agg.) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Arica & Parinacota | 37 | 1 | 2.7% | 98 | 3 | 21.8 | 4 | 0 (0.0%) |
| Tarapacá | 42 | 0 | 0.0% | 0 | 0 | 26.9 | 0 | 3 (4.8%) |
| Antofagasta | 91 | 1 | 1.1% | 380 | 4 | 22.6 | 5 | 0 (0.0%) |
| Atacama | 79 | 6 | 7.6% | 1,473 | 16 | 34.0 | 5 | 1 (4.2%) |
| Coquimbo | 199 | 13 | 6.5% | 1,675 | 33 | 35.2 | 7 | 2 (1.6%) |
| Valparaíso | 377 | 27 | 7.2% | 5,209 | 46 | 33.5 | 18 | 14 (4.1%) |
| Metropolitan | 647 | 78 | 12.1% | 21,344 | 88 | 40.3 | 33 | 70 (6.8%) |
| O'Higgins | 288 | 14 | 4.9% | 3,287 | 28 | 32.4 | 10 | 5 (3.7%) |
| Maule | 352 | 25 | 7.1% | 3,589 | 35 | 34.6 | 15 | 1 (0.7%) |
| Ñuble | 167 | 12 | 7.2% | 1,252 | 20 | 41.2 | 5 | 4 (5.6%) |
| Biobío | 356 | 69 | 19.4% | 13,235 | 71 | 49.4 | 17 | 19 (7.9%) |
| La Araucanía | 241 | 20 | 8.3% | 1,705 | 32 | 38.4 | 10 | 35 (9.9%) |
| Los Ríos | 114 | 12 | 10.5% | 2,098 | 17 | 38.9 | 5 | 8 (7.8%) |
| Los Lagos | 279 | 44 | 15.8% | 5,983 | 53 | 44.5 | 10 | 10 (5.8%) |
| Aysén | 38 | 5 | 13.2% | 613 | 10 | 41.7 | 5 | 2 (9.5%) |
| Magallanes | 35 | 4 | 11.4% | 847 | 9 | 40.3 | 5 | 0 (0.0%) |
| **National total** | **3,342** | **331** | **9.9%** | **62,789** | **465** | — | **154** | **174 (6.0%)** |
{: .table--compact .table--scroll}

*Rounding note:* proxy seats are computed per school as `Top-3 mean − 2026 enrollment` (unrounded) and rounded to integers when displayed by group or row; hence the displayed regional integers sum to 62,788 versus the unrounded national total of 62,789, and across the 154-school shortlist the unrounded total is **34,138** versus **34,139** summing rounded pathway rows, **34,137** summing rounded regional rows, and **34,140** summing rounded per-school rows in the viewer table.

## 7. Comparative evidence and legal framework: epistemic source separation

- **Journal articles (Crossref-verified DOI):** Andrews, Duncombe, and Yinger (2002); Elacqua et al. (2012); Engberg et al. (2012); Brummet (2014); Hillman (2016); Schiltz and De Witte (2017); Beuchert et al. (2018); Epple, Jha, and Sieg (2018); Grau, Hojman, and Mizala (2018); Jeong and Yoo (2026); Yu, Ishii, and Qu (2026).
- **Academic book chapters (Crossref-verified DOI):** Hara (2015); Duncombe and Yinger (2020).
- **Chilean statutory & regulatory framework (BCN LeyChile):** Law 21,805 (enacted Feb. 2, published Feb. 16, 2026; creates the SNAC, the Care Secretariat, and the Interministerial Committee with a formal MINEDUC seat); Law 21,040 (creates the Public Education System, restricts destination changes until transfer under transitory provisions 11th and 12th, and governs post-transfer SLEP public-purpose assets under Comptroller oversight); MINSAL Supreme Decree 20/2021 (published Sept. 30, 2022, in force since Oct. 1, 2025, replacing Decree 14/2010 for ELEAM senior residences and distinguishing new facilities from transitional rules), alongside OGUC (Decree 50) and Law 20,422 on universal accessibility.
- **Official ministry, multilateral & think-tank reports:** Japan Ministry of Education (MEXT) official May 2024 closed-school utilization survey (published March 2025: 8,850 cumulative closures FY2004–2023, 7,612 standing facilities, 5,661 reused = 74.4%, 1,503 undecided = 19.7%); Inter-American Development Bank (Aranco 2020); Center for American Progress (Malik et al. 2018).
- **Verified press (non-peer-reviewed):** *The Korea Times* (February 23, 2025), reporting cumulative Ministry of Education closure counts exceeding 4,000 schools in South Korea (4,008; over 91% elementary).
