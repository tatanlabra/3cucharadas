---
layout: single
classes: [thesis-extension-post, post3-evidence]
title: "Extending my thesis in 3 spoonfuls (part V): public school enrollment decline and adaptive reuse for care"
subtitle: "A 2015–2026 national screening identifies 331 public schools facing critical enrollment decline, crosses them with Chile's official Care Map, and frames 154 priorities under Chile's SNAC Law 21,805."
date: 2026-12-18 18:00:00 -0300
categories: [data, education, public-policy]
tags: [education, school-closure, demographics, care-economy, public-policy, administrative-data]
description: "2015–2026 diagnosis of public schools with sustained enrollment and staffing decline across Chile's 16 regions, overlay with existing care supply (ELEAM, CEDIAM, Chile Cuida), SNAC Law 21,805 policy anchoring, and interactive map."
excerpt: "Crossing 2026 enrollment, the 2024 Census, and the official Care Map, the screening identifies 331 public schools in critical enrollment decline and orders 154 priorities into indicative pathways, rural protection, and a three-step SNAC Law 21,805 sequence."
author: clabra
lang: en
ref: vaciamiento-escolar-reconversion-cuidados
permalink: /datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/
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
last_modified_at: 2026-12-19 18:45:00 -0300
header:
  teaser: /assets/images/heroes-v2/vaciamiento-escolar-reconversion-cuidados/teaser-1280x720.webp
  og_image: /assets/images/heroes-v2/vaciamiento-escolar-reconversion-cuidados/og-1200x630.webp
  og_image_alt: "Conceptual night-time illustration of a public school beneath the Andes whose spaces connect into three warm hubs: an active classroom, a community nursery, and an accessible day-care center for older adults."
  overlay_image: /assets/images/heroes-v2/vaciamiento-escolar-reconversion-cuidados/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/vaciamiento-escolar-reconversion-cuidados/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.12) 72%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser_mobile: /assets/images/heroes-v2/vaciamiento-escolar-reconversion-cuidados/teaser-mobile-640x360.webp
visual_id: vaciamiento-escolar-reconversion-cuidados
editorial_contract: societal-contribution-v1
table_contract: explicit-v1
distribution:
  social: false
  republish: []
  skip_reason: "Diffusion published manually with custom Dark Cyberpunk carousel."
published: true
scientific_status: DESCRIPTIVE_ONLY
readiness: READY_FOR_PUBLICATION
---

<!-- SCIENTIFIC_STATUS: DESCRIPTIVE_ONLY; READINESS: READY_FOR_PUBLICATION. -->

{% include thesis-series-nav.html current=5 %}

{% include thesis-takeaway.html
  lang="en"
  gloss_hint=true
  lead="In 2026 national school enrollment fell by **74,816 students**, with **331 critical public schools** (9.9%). Across 154 priorities tested with road routing and care supply, **sharing space without closure** is the most common path (67)."
  c1="**Separating drivers:** distinguishing student loss from staff growth switches off the alert in 839 schools (11 stay critical)."
  c2="**Where it clusters:** critical decline concentrates in the Center-South (19.4% in Biobío) versus 0% in Tarapacá."
  c3="**What to evaluate under SNAC Care Law 21,805:** 67 point to shared use, 55 have a nearby receiving school, and 25 are rural protected."
  annex_url="/datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/anexo-metodologico/"
  annex_label="Methodological annex V"
  viewer_url="#visor-reconversion"
%}

In 2026 national enrollment totals 3,467,024 students versus 3,541,840 in 2025: **74,816 fewer students in one year**, across 4,512 active regular public schools. After reconstructing past closures and trajectories in the four earlier parts, the focus shifts to a current question: **which public schools face sustained enrollment decline today, and what alternatives warrant evaluation before a disorderly closure?**

The screening crosses Ministry of Education (**MINEDUC**) records (2015–2026), the School Admission System (**SAE** 2025), 2025 early-childhood data, the 2024 National Statistics Institute (**INE**) Census, the **CASEN** 2024 household survey, and the official Care Map (IDE Chile and National Assets; 2023–2024 cutoff). Across the 295 municipalities with published 2024 Census age detail (99.2% of residents; 51 small ones withheld under INE statistical secrecy), there are 2,560,690 residents aged 65+, 2,911,505 aged 6–17, and 668,159 aged 0–3: **88 older adults per 100 school-age residents**, with documented care gaps (Aranco 2020[^aranco2020]).

Three guardrails bound this reading. First, **this is a descriptive screening to prioritize site visits: it recommends closing no school and estimates no causal effects**; Routes 1 and 3 only mark verifiable alternatives subject to community decision. Second, MINEDUC reports neither blueprints nor floor area: {% include gloss-term.html lang="en" term="proxy seats" def="Gap between the 2015–2025 Top-3 mean enrollment and 2026; counts missing students, not empty rooms or square meters." example="A 600 baseline and 200 students today equal 400 proxy seats." %} count missing students, not empty rooms. Third, the **63 provisional 2026 exits** (46 closed, 12 in recess, and 5 other status changes or absences) and **29 closures in 2025** (Part II) fall outside the active filter (`ESTADO_ESTAB = 1`) and warrant a parallel audit ([methodological annex]({{ '/datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/anexo-metodologico/' | relative_url }})).

## Spoonful 1: separating true enrollment decline from pedagogical hiring

Looking only at the {% include gloss-term.html lang="en" term="student-teacher ratio" def="Average students per teacher across the school (OECD indicator); not equivalent to class size, because it includes classroom teachers plus support specialists such as PIE staff." example="Dropping from 22 to 15 may reflect hiring PIE specialists or losing one-third of enrollment." %} misleads: dropping from 22 to 15 may reflect student loss or added staff through the School Integration Program (**PIE**), the Preferential School Subsidy (**SEP**), or Law 20,903 (Teaching Career Law). **Confusing both would penalize schools that strengthened their teams.**

To separate them, the screening builds the {% include gloss-term.html lang="en" term="IVCO" def="Idle Capacity and Enrollment Contraction Index (Spanish acronym: Índice de Vaciamiento y Capacidad Ociosa, 0–100) weighting enrollment, classes, teacher hours, and recent trend." example="A score ≥ 30 places a school in the most contracted 13%." %}[^nota-ivco] over active regular schools with at least five years of history and a Top-3 mean (average of their three highest enrollment years in 2015–2025) of 40+ students: **3,342 public schools** (municipal or Local Public Education Services, **SLEP**; 1,170 active schools are excluded as micro-schools < 40—1,160 rural—or under five years old) and 2,917 private-subsidized schools. The index weights enrollment (35%), classes (25%), the teacher signal (25%), and recent persistence plus SAE demand (15%).

Anti-false-positive guard **AFP-01** enforces a strict rule: **a falling student-teacher ratio scores only if the school lost at least 15% of enrollment and did not expand its teaching staff**. It switched that signal off in **839 public schools** (1,432 including private-subsidized): 768 carry no alert, 60 fall into **edge cases** (early-watch schools clearing the lower threshold without meeting every critical rule), and 11 stay critical on the other hard signals. The screening does not observe what funded each hire, and PIE student share does not distinguish both groups (median 32.3% in guarded vs. 35.0% in critical schools): **the joint enrollment and staffing path does**.

<figure class="post3-figure data-visualization" id="fig2-pie-guard-ivco">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/tesis-post5/fig2-pie-guard-ivco-en-light-desktop.svg' | relative_url }}" data-light-href="{{ '/assets/images/tesis-post5/fig2-pie-guard-ivco-en-light-desktop.svg' | relative_url }}" data-dark-href="{{ '/assets/images/tesis-post5/fig2-pie-guard-ivco-en-dark-desktop.svg' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" srcset="{{ '/assets/images/tesis-post5/fig2-pie-guard-ivco-en-light-mobile.svg' | relative_url }}" data-light-srcset="{{ '/assets/images/tesis-post5/fig2-pie-guard-ivco-en-light-mobile.svg' | relative_url }}" data-dark-srcset="{{ '/assets/images/tesis-post5/fig2-pie-guard-ivco-en-dark-mobile.svg' | relative_url }}">
      <img class="post3-theme-image" width="706" height="416" src="{{ '/assets/images/tesis-post5/fig2-pie-guard-ivco-en-light-desktop.svg' | relative_url }}" data-light-src="{{ '/assets/images/tesis-post5/fig2-pie-guard-ivco-en-light-desktop.svg' | relative_url }}" data-dark-src="{{ '/assets/images/tesis-post5/fig2-pie-guard-ivco-en-dark-desktop.svg' | relative_url }}" alt="Scatter plot of 3,342 eligible public schools showing 2026 enrollment change vs. Top-3 peak on the horizontal axis and classroom teaching hours change on the vertical axis, distinguishing 331 critical-decline schools, 465 edge cases, and 839 schools whose ratio signal was switched off by guard AFP-01." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figure 1.</strong> Critical decline (331 public schools with IVCO ≥ 30), edge cases (465), and 839 public schools guarded by AFP-01 (828 non-critical and 11 critical).
    <span class="figure-source">Source: MINEDUC 2015–2026.</span>
    <span class="figure-data"><a href="{{ '/assets/images/tesis-post5/fig2_pie_guard_scatter.csv' | relative_url }}">CSV</a> · <a href="{{ '/assets/images/tesis-post5/fig2-pie-guard-ivco-en-light-desktop.png' | relative_url }}">PNG light</a> · <a href="{{ '/assets/images/tesis-post5/fig2-pie-guard-ivco-en-dark-desktop.png' | relative_url }}">PNG dark</a></span>
  </figcaption>
</figure>

The critical tier requires IVCO ≥ 30 (87th percentile), enrollment drop ≥ 25%, non-positive trend, and ≥ 25 proxy seats. **331 public schools** meet it (**9.9% of 3,342 eligible**, 62,789 proxy seats), plus 174 private-subsidized schools (6.0% of 2,917; 33,001 proxy seats, reported in aggregate because the state does not own those buildings). **The national average hides a stark territorial contrast.**

## Spoonful 2: a steep gradient from the Far North to the Center-South

Ordered north to south, Chile's 16 regions reveal **highly uneven enrollment contraction**. In the Far North it barely registers: **Tarapacá records zero critical public schools and zero edge cases** (four of 42 eligible schools top IVCO 20 without meeting the other rules), and Arica & Parinacota and Antofagasta have one critical case each. Mining and recent migration are plausible explanations not tested here.

From Atacama southward no region falls below 4.9%. **Biobío** leads with **19.4%** (69 of 356), followed by **Los Lagos** (15.8%, 44 of 279), **Aysén** (13.2%, 5 of 38), **Metropolitan** (12.1%, 78 of 647), and **Magallanes** (11.4%, 4 of 35). **Metropolitan, Biobío, Los Lagos, and Valparaíso hold 73% of public proxy seats.**

<figure class="post3-figure data-visualization" id="fig1-regional-hollowing">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/tesis-post5/fig1-regional-hollowing-en-light-desktop.svg' | relative_url }}" data-light-href="{{ '/assets/images/tesis-post5/fig1-regional-hollowing-en-light-desktop.svg' | relative_url }}" data-dark-href="{{ '/assets/images/tesis-post5/fig1-regional-hollowing-en-dark-desktop.svg' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" srcset="{{ '/assets/images/tesis-post5/fig1-regional-hollowing-en-light-mobile.svg' | relative_url }}" data-light-srcset="{{ '/assets/images/tesis-post5/fig1-regional-hollowing-en-light-mobile.svg' | relative_url }}" data-dark-srcset="{{ '/assets/images/tesis-post5/fig1-regional-hollowing-en-dark-mobile.svg' | relative_url }}">
      <img class="post3-theme-image" width="706" height="469" src="{{ '/assets/images/tesis-post5/fig1-regional-hollowing-en-light-desktop.svg' | relative_url }}" data-light-src="{{ '/assets/images/tesis-post5/fig1-regional-hollowing-en-light-desktop.svg' | relative_url }}" data-dark-src="{{ '/assets/images/tesis-post5/fig1-regional-hollowing-en-dark-desktop.svg' | relative_url }}" alt="Horizontal bar chart ordered north to south across Chile's 16 regions comparing the share of public and private-subsidized schools in critical enrollment decline against national averages of 9.9% and 6.0%." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figure 2.</strong> North–south gradient of critical decline (2015–2026) by region and sector. Tarapacá stays at 0% public (3 critical private-subsidized).
    <span class="figure-source">Source: MINEDUC 2015–2026.</span>
    <span class="figure-data"><a href="{{ '/assets/images/tesis-post5/fig1_regional_hollowing.csv' | relative_url }}">CSV</a> · <a href="{{ '/assets/images/tesis-post5/fig1-regional-hollowing-en-light-desktop.png' | relative_url }}">PNG light</a> · <a href="{{ '/assets/images/tesis-post5/fig1-regional-hollowing-en-dark-desktop.png' | relative_url }}">PNG dark</a></span>
  </figcaption>
</figure>

To avoid regional-size bias, the shortlist joins **up to five critical schools per region** with **every critical school above regional <em>p</em><sub>95</sub>**, filling with labeled edge cases where fewer than five exist (Arica & Parinacota, Antofagasta, Magallanes): **154 public schools** (34,138 proxy seats), keyed by school code (**RBD**) in [post5_regional_shortlist.csv]({{ '/assets/data/tesis-post5/post5_regional_shortlist.csv' | relative_url }}).

The table lists the **#1 critical public school** by IVCO per region (in Magallanes, *Puerto Harris* has higher IVCO but stays an edge case at 23.7 < 25 proxy seats). The last column previews Spoonful 3 pathways; no row recommends closure.

| Region | #1 Critical Public School (RBD · Municipality) | Top-3 ref. → 2026 (Δ %) | IVCO | Indicative pathway |
|---|---|---:|---:|---|
| Arica & Par. | Esc. República de Francia (10 · Arica) | 184 → 86 (−53.3%) | 39.3 | Route 1 · Nearby transfer |
| Tarapacá | *No critical or edge cases* | — | — | — |
| Antofagasta | Esc. Japón (288 · Antofagasta) | 1,224 → 844 (−31.0%) | 30.1 | Route 2 · Shared use |
| Atacama | Esc. Básica España (459 · Vallenar) | 571 → 319 (−44.1%) | 41.9 | Route 2 · Shared use |
| Coquimbo | Esc. de Las Cardas (641 · Coquimbo) | 54 → 19 (−65.0%) | 48.4 | Rural protection |
| Valparaíso | Esc. Alemania (1533 · Valparaíso) | 673 → 151 (−77.6%) | 65.5 | Route 3 · Assess reuse |
| Metropolitan | Liceo N.º 4 Isaura Dinator (8488 · Santiago) | 688 → 216 (−68.6%) | 65.3 | Route 2 · Shared use |
| O'Higgins | Col. República Argentina (2121 · Rancagua) | 1,268 → 525 (−58.6%) | 53.8 | Route 2 · Shared use |
| Maule | Esc. María Olga Vega (3134 · Empedrado) | 48 → 17 (−64.8%) | 61.3 | Rural protection |
| Ñuble | Esc. Colton Variante (3899 · San Ignacio) | 64 → 28 (−56.5%) | 53.7 | Route 3 · Assess reuse |
| Biobío | Esc. García Hurtado (5145 · Cañete) | 47 → 8 (−82.9%) | 80.8 | Rural protection |
| Araucanía | Esc. Chacaimapu (5385 · Ercilla) | 60 → 18 (−69.8%) | 58.8 | Rural protection |
| Los Ríos | Esc. México (6762 · Valdivia) | 794 → 292 (−63.2%) | 52.3 | Route 2 · Shared use |
| Los Lagos | Esc. Rural Los Pinos (8186 · Quinchao) | 57 → 24 (−58.1%) | 65.7 | Rural protection |
| Aysén | Esc. Víctor Domingo Silva (8346 · Coyhaique) | 302 → 152 (−49.6%) | 44.3 | Route 1 · Nearby transfer |
| Magallanes | Esc. Portugal (8436 · Punta Arenas) | 466 → 197 (−57.7%) | 41.1 | Route 3 · Assess reuse |
{: .table--compact .table--scroll}

Varying weights, year window, and teacher signal across the regional Top 5 **preserves 61 to 63 of 74 schools**: *Jaccard* index[^nota-jaccard] stays between **0.701 and 0.741** (regional minimum: three of five).

## Spoonful 3: policy pathways and the real care-supply gap

The literature frames a dilemma: operating below scale raises per-student costs (Andrews, Duncombe, and Yinger 2002[^andrews2002]; Schiltz and De Witte 2017[^schiltz2017]; Epple, Jha, and Sieg 2018[^epple2018]; Duncombe and Yinger 2020[^duncombe2020]), yet closing without nearby alternatives shifts transport and disruption onto families—in Chile, unequal access and higher repetition and dropout (Elacqua et al. 2012[^elacqua2012]; Grau, Hojman, and Mizala 2018[^grau2018]); outside Chile, effects that depend on the receiving school (Engberg et al. 2012[^engberg2012]; Brummet 2014[^brummet2014]; Beuchert et al. 2018[^beuchert2018]).

Two comparative cases expand options without copying their fiscal rules. In **Japan** (Hara 2015[^hara2015]), the Ministry of Education (MEXT) May 2024 survey[^mext2025] counted 8,850 closed public schools across fiscal years 2004–2023: of 7,612 standing buildings, **5,661 (74.4%) have some active use** (educational, community, social, or business) **and 1,503 (19.7%) remain without a defined use** despite the national reuse portal *Minna no Haikō*. In **South Korea** (press cites over 4,000 closures[^koreatimes2025]), **School Complex Facilities** (Jeong and Yoo 2026[^jeong2026]) **embed community services inside active schools before closure**.

Using that logic, the **154 shortlisted schools** were classified into five mutually exclusive categories via real road routing (*Valhalla*/OpenStreetMap, checking up to eight non-critical, level-matched, non-oversubscribed tuition-free receivers per school within the same region, deducting seats sequentially so no capacity is double-counted). Among the 55 schools in transfer pathways (26 Route 1, 29 Route 3), the verified receiver is public in 30 cases, tuition-free private-subsidized in 24 (43.6%), and delegated administration in 1. Under sensitivity **S5** (strictly public receivers only), 30 of 55 (18 Route 1, 12 Route 3) retain a transfer route and 25 would shift to shared use or assessment; a community safeguard flag—**4-to-7 Program** (after-school childcare), **PIE ≥ 40%**, or **fixed staff** (≥ 40% enrollment drop without cutting classes or hours)—triggers in 30 of 55 (7 with 4-to-7, 27 with PIE ≥ 40%, 3 fixed staff; unique union), **leaving 17 of 55 (12 Route 1, 5 Route 3) with a public receiver and no safeguard** (annex §4):

| Indicative pathway (Valhalla) | Schools | Proxy seats | Operational rule | Emblematic case |
|---|---:|---:|---|---|
| **Route 2 · Shared use** | 67 | 22,523 | Retains enrollment or receiver > 2.5 km urban; share space without closing. | Col. República Argentina (Rancagua, 525 students) |
| **Route 3 · Assess reuse** | 29 | 5,554 | Severe decline, tuition-free receiver with slack (≤ 2.5 / 5 km), high care demand; subject to consultation. | Esc. Alemania (Valparaíso, 151 students) |
| **Route 1 · Nearby transfer** | 26 | 4,070 | Tuition-free receiver with slack within road radius; assess with community. | Esc. Carlos Condell (Osorno, 195 students; −51.7%, 7 fewer classes, public receiver 1.51 km) |
| **Rural protection** | 25 | 985 | Rural without tuition-free road alternative ≤ 5 km or island; shielded from transfer. | Esc. Rural San Francisco (Isla Meulín, Quinchao) |
| **On-site assessment** | 7 | 1,007 | Intermediate urban cases requiring physical inspection. | Mixed urban cases (CSV) |
{: .table--compact .table--scroll}

<figure class="post3-figure data-visualization" id="fig3-pathways-care-demand">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/tesis-post5/fig3-pathways-care-demand-en-light-desktop.svg' | relative_url }}" data-light-href="{{ '/assets/images/tesis-post5/fig3-pathways-care-demand-en-light-desktop.svg' | relative_url }}" data-dark-href="{{ '/assets/images/tesis-post5/fig3-pathways-care-demand-en-dark-desktop.svg' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" srcset="{{ '/assets/images/tesis-post5/fig3-pathways-care-demand-en-light-mobile.svg' | relative_url }}" data-light-srcset="{{ '/assets/images/tesis-post5/fig3-pathways-care-demand-en-light-mobile.svg' | relative_url }}" data-dark-srcset="{{ '/assets/images/tesis-post5/fig3-pathways-care-demand-en-dark-mobile.svg' | relative_url }}">
      <img class="post3-theme-image" width="770" height="412" src="{{ '/assets/images/tesis-post5/fig3-pathways-care-demand-en-light-desktop.svg' | relative_url }}" data-light-src="{{ '/assets/images/tesis-post5/fig3-pathways-care-demand-en-light-desktop.svg' | relative_url }}" data-dark-src="{{ '/assets/images/tesis-post5/fig3-pathways-care-demand-en-dark-desktop.svg' | relative_url }}" alt="Two-panel chart: on the left, distribution of the 154 shortlisted public schools across indicative pathways using real Valhalla road routing (67 Route 2, 29 Route 3, 26 Route 1, 25 Rural Protection, 7 On-Site Assessment); on the right, their position by 2024 Census 65+/6-17 ratio and municipal 0-3 ECEC coverage (150 schools with non-suppressed INE age data)." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figure 3.</strong> Valhalla pathways (N=154) and municipal care demand (n=150; 4 rural communes under INE secrecy).
    <span class="figure-source">Source: MINEDUC 2015–2026, Valhalla/OSM, 2024 Census, and 2025 ECEC.</span>
    <span class="figure-data"><a href="{{ '/assets/images/tesis-post5/fig3_pathways_care_demand.csv' | relative_url }}">CSV</a> · <a href="{{ '/assets/images/tesis-post5/fig3-pathways-care-demand-en-light-desktop.png' | relative_url }}">PNG light</a> · <a href="{{ '/assets/images/tesis-post5/fig3-pathways-care-demand-en-dark-desktop.png' | relative_url }}">PNG dark</a></span>
  </figcaption>
</figure>

### Where care centers are actually missing: crossing with the official Care Map

Overlaying the 154 schools (80 municipalities) with the official **Care Map** (2023–2024 cutoff)[^nota-mapa-cuidados] validates **729** senior long-term care residences (**ELEAM**; without separating private from public supply, so "no ELEAM" is a conservative floor on shortage), **127** senior day centers (**CEDIAM** under the National Senior Service, **SENAMA**; 130 records), and **34** pipeline Community Care and Protection Centers (**CCCP**, planned or under construction, not yet operating). This layer ranks gaps without altering Valhalla routes; care distances are **straight-line**.

Three patterns stand out:

- **Rural gap in day-care centers:** among the 25 Rural Protection schools, **21 (84.0%)** sit in municipalities without an ELEAM and **all 25 (100%)** exceed 5 km to the nearest CEDIAM—an observed overlap between rural school isolation and missing senior day centers—reinforcing on-site community shared-use review.
- **Operating gap and active governance (2023–2024 WFS cutoff):** across the shortlist, **43 (27.9%)** sit in municipalities without an ELEAM (36 municipalities) and **52 (33.8%)** without a CEDIAM (37 municipalities). **72 schools (46.8%)** across 50 municipalities fall {% include gloss-term.html lang="en" term="without nearby day-care coverage" def="Physical distance indicator (> 5 km to a CEDIAM day center, or a municipality with none and no neighbor within 2 km). Adapts the care/education deserts literature, measuring proximity rather than slots per dependent resident." example="All 25 rural protected schools fall here." %} (adapting the *access-deserts* literature; Hillman 2016[^hillman2016]; Malik et al. 2018[^malik2018]), avoiding the {% include gloss-term.html lang="en" term="border effect (MAUP)" def="Distortion from municipal boundaries when a nearby facility sits across the border." example="A neighboring day center within 2 km prevents flagging a coverage gap." %}: **43** inside the 140 prioritized *Chile Cuida* municipalities (*Chile Cuida 140*) and **29** outside (2023–2024 cutoff). Of the other 82, **52 (33.8%)** have partial or distant supply and **30 (19.5%)** have ELEAM and CEDIAM within 2 km (only **9** coincide with a CCCP ≤ 5 km; 131 exceed 5 km to any CCCP, median 26.9 km). The regional CASEN median for 65+ dependency is **17.4%**.
- **Hosted childcare:** **16 of 154 schools** appeared in 2023–2024 with the National Women and Gender Equity Service's (**SERNAMEG**) **4-to-7 Program**—including *Esc. República de Francia* (Arica), which also has 48.8% PIE and fixed staff, illustrating why the community safeguard requires on-site inspection before any transfer.

**Does approved 2024–2027 public investment close this gap?** Because the official Care Map WFS remains frozen at its 2023–2024 snapshot, the 80 municipalities were crossed against Chile's {% include gloss-term.html lang="en" term="BIP (2026-11-30 cutoff)" def="MDSF's Integrated Project Bank (BIDAT); records public investment initiatives with favorable technical approval (RS) or active budget by municipality." example="As of Nov. 30, 2026 it lists 158 care or early-childhood initiatives across 54 of the 80 municipalities." %} (59,216 rows for 2024–2027 in [post5_bip_care_2024_2027.csv]({{ '/assets/data/tesis-post5/post5_bip_care_2024_2027.csv' | relative_url }})) and 2026 SNAC regulations:

- **Older adults (`ELEAM`/`CEDIAM`): BIP does not close the gap.** Across the 36 municipalities without an ELEAM, only **2** initiatives hold `RS` or active funding (San Ignacio in execution, Coyhaique in design—both replacements of existing homes, **0** new facilities; 3 across the 80 municipalities and 5 nationwide). Across the 37 municipalities without a CEDIAM, only **1** funded project appears (Villa Alegre) and **2** across the 50 municipalities with schools lacking nearby day care (Villa Alegre and Pencahue; 5 in the 80 municipalities, 22 nationwide). There are also **16** Tutored Housing Condominiums (CVT, 14 municipalities; 34 nationwide) and **3** community senior centers (3 municipalities; 6 nationwide)—housing or social hubs distinct from clinical day centers or 24/7 ELEAMs.
- **Early childhood (`JUNJI`/`Integra`/municipalities): substantial pipeline.** BIP records **131** `RS` or funded initiatives across **46 of the 80 municipalities** (112 schools; 281 nationwide)—84 in execution across 36 municipalities and **52 new-capacity builds, retrofits, or expansions** across **33 municipalities** (77 schools), including 13 across 6 of the 22 rural-protected municipalities. Planners must check this pipeline before proposing nurseries inside underused schools.
- **2025–2026 rollout outside BIP (`PRLAC` and `CCCP`):** BIP lists **0** funded CCCPs because they run through MINVU and MDSF agreements; official reports exceed **76** inaugurated CCCPs in 2026 toward a **100**-center target, though no open 2026 georeferenced registry is published yet. Meanwhile, MDSF **Resolution 2 of January 2026**[^res2prlac] expanded the Local Care Network (**PRLAC**) from **215** continuing municipalities (2025, roughly 37,000 households) to a projected **309** in 2026 (94 new). Because PRLAC delivers home-based care rather than day or residential buildings, it **does not close the physical CEDIAM/ELEAM gap**, yet it makes the legacy "inside/outside Chile Cuida 140" split outdated by widening municipal counterparts for shared-use review (annex §5B).

<figure class="post3-figure data-visualization" id="fig4-care-supply-gap">
  <a class="image-popup post3-theme-link" href="{{ '/assets/images/tesis-post5/fig4-care-supply-gap-en-light-desktop.svg' | relative_url }}" data-light-href="{{ '/assets/images/tesis-post5/fig4-care-supply-gap-en-light-desktop.svg' | relative_url }}" data-dark-href="{{ '/assets/images/tesis-post5/fig4-care-supply-gap-en-dark-desktop.svg' | relative_url }}">
    <picture class="post3-theme-picture">
      <source class="post3-theme-source" media="(max-width: 47.99em)" srcset="{{ '/assets/images/tesis-post5/fig4-care-supply-gap-en-light-mobile.svg' | relative_url }}" data-light-srcset="{{ '/assets/images/tesis-post5/fig4-care-supply-gap-en-light-mobile.svg' | relative_url }}" data-dark-srcset="{{ '/assets/images/tesis-post5/fig4-care-supply-gap-en-dark-mobile.svg' | relative_url }}">
      <img class="post3-theme-image" width="776" height="433" src="{{ '/assets/images/tesis-post5/fig4-care-supply-gap-en-light-desktop.svg' | relative_url }}" data-light-src="{{ '/assets/images/tesis-post5/fig4-care-supply-gap-en-light-desktop.svg' | relative_url }}" data-dark-src="{{ '/assets/images/tesis-post5/fig4-care-supply-gap-en-dark-desktop.svg' | relative_url }}" alt="Two-panel chart: on the left, the share of shortlisted schools by pathway in municipalities without CEDIAM, without ELEAM, and inside Chile Cuida 140; on the right, straight-line distance to the nearest CEDIAM highlighting that 25 of 25 protected rural schools exceed 5 km." loading="lazy" decoding="async">
    </picture>
  </a>
  <figcaption>
    <strong>Figure 4.</strong> Existing care supply (Care Map, 2023–2024) against the 154 shortlisted schools by pathway.
    <span class="figure-source">Source: Care Map (IDE Chile / National Assets, 2023–2024) and MINEDUC 2026.</span>
    <span class="figure-data"><a href="{{ '/assets/images/tesis-post5/fig4_care_supply_gap.csv' | relative_url }}">CSV</a> · <a href="{{ '/assets/images/tesis-post5/fig4-care-supply-gap-en-light-desktop.png' | relative_url }}">PNG light</a> · <a href="{{ '/assets/images/tesis-post5/fig4-care-supply-gap-en-dark-desktop.png' | relative_url }}">PNG dark</a></span>
  </figcaption>
</figure>

The standalone explorer filters all 154 schools by region, municipality, route, gap, or 2024–2027 BIP pipeline, toggles ELEAM, CEDIAM, and CCCP, and opens each profile:

{% include thesis-post5-explorer.html %}

## Anchoring in the SNAC Law (21,805) and what to verify before moving a single brick

Chile's **Law 21,805** (enacted February 2 and published February 16, 2026)[^ley21805] establishes the right to care, to be cared for, and to self-care (art. 1) and creates the {% include gloss-term.html lang="en" term="SNAC (Law 21,805)" def="Chile's National System of Supports and Care, coordinating services for children and adolescents, people with disabilities, older adults, dependent persons, and caregivers (art. 8)." example="Operates locally via the Local Care Network (PRLAC) and CCCPs." %}, amending Law 20,530 (Ministry of Social Development and Family, **MDSF**) to establish the Care Secretariat and an **Interministerial Committee on Social Development, Family, and Care where MINEDUC holds a formal seat**. Repurposing underused school buildings fits that mandate, but only under a prudent three-step sequence—assessed candidly on costs and legal constraints:

1. **Audit the 92 recent exit records first (2025–2026):** before touching any active school, auditing the 63 provisional 2026 exits and 29 closures from 2025 (Part II)—verifying title, occupancy, and RBD-to-building mapping—clarifies which public buildings are genuinely vacant without displacing students.
2. **Prioritize ground-floor shared use with segregated entrances over 24/7 residences:** in active schools, sharing ground-floor space (67 Route 2 and 25 Rural Protection) for **CCCP**, **CEDIAM**, National Kindergarten Board (**JUNJI**, including municipal fund-transfer VTF) nurseries, or the **4-to-7 Program** avoids student transfers and limits construction. Converting multi-story schools into new 24/7 **ELEAM** residences triggers steep elevator, evacuation, and accessibility requirements under **Ministry of Health Decree 20/2021** (in force since October 2025, replacing Decree 14/2010 and separating new facilities from transitional rules for pre-existing homes)[^ds20minsal], the General Building Ordinance (**OGUC**, Decree 50), and **Law 20,422** on universal accessibility—consistent with Yu, Ishii, and Qu (2026[^yu2026]); moreover, only **5** Route 3 schools have a strictly public receiver (`S5`) and zero community safeguards.
3. **Verify the SLEP post-transfer legal regime and enabling instrument:** in 2026 nearly half of active regular public schools depend on a SLEP (2,159 of 4,512 = 47.9%; 2,320 of 4,839 including adult and special). **Law 21,040**[^ley21040] bars destination changes until transfer (transitory provisions 11th and 12th) and places transferred assets under each Local Service's public-purpose regime and Comptroller oversight. Before any shared use or change of destination, the **Interministerial Committee (MINEDUC + MDSF)** should verify the exact legal mechanism alongside the Public Education Directorate (**DEP**), SLEPs, and municipalities—safeguarding child coexistence, reversibility, and indigenous consultation (ILO Convention 169) where applicable.

Finally, on-site verification remains indispensable: Valhalla road routing (median {% include gloss-term.html lang="en" term="road circuity" def="Ratio of real road distance to straight-line distance between two schools." example="1.39× means a route is 39% longer." %} 1.39×; p90 of 1.87×) reclassified **22 of 154 schools (14.3%; 28.6% of the 77 schools whose route depends on the 2.5 or 5 km road cutoff)**—8 rural protected, such as *García Hurtado* in Cañete (4.5 to 6.6 km) or *Santa Margarita* in Galvarino (4.4 to 5.7 km), 13 urban shifted to shared use, and 1 to assessment—so field teams still must confirm transit routes and separate public from private beds inside ELEAM homes. As a scale benchmark, even in Japan **19.7%** of the 7,612 standing closed school buildings remain without a defined use[^mext2025].

The five parts trace a transition: **from measuring past closures to anticipating the map left by nearly 75,000 fewer students in one year**. The prudent lesson from Japan and South Korea is buying time: **knowing which schools lose scale, where care centers are missing, and where shared use under SNAC warrants review before a disorderly closure**.

*Revision note (2026-12-19):* edition built on 2026 Enrollment, the Care Map (2023–2024 WFS), the 2024–2027 BIP investment sensitivity (2026-11-30 cutoff), Valhalla, SNAC Law 21,805, PRLAC Resolution 2/2026, and MINSAL Decree 20/2021 anchoring, plus primary bibliographic verification ([Methodological annex V]({{ '/datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/anexo-metodologico/' | relative_url }})); the accompanying Spanish podcast ([Spotify](https://open.spotify.com/episode/4Rw3HNBHzd0RpG8aK6IeKG), [Apple Podcasts](https://podcasts.apple.com/cl/podcast/id6811713988)) covers this edition.

[^nota-ivco]: IVCO (0–100): enrollment (35%), classes (25%), classroom hours and AFP-01 student-teacher ratio (25%), 2021–2026 slope and SAE (15%). Public quantiles: p50 = 12.76; p75 = 22.33; p95 = 39.69 (annex §2).
[^nota-jaccard]: Overlap index from 0 to 1: Jaccard = matches / union = 63 / (74 + 74 − 63) = 0.741.
[^nota-mapa-cuidados]: Care Map layers (IDE Chile / National Assets, 2023–2024 cutoff) are detailed in annex §5; its sensitivity check against the 2024–2027 BIP pipeline, PRLAC expansion (215 to 309 municipalities), and 2026 CCCPs is documented in annex §5B.

## References

[^andrews2002]: Andrews, Matthew, William Duncombe, and John Yinger. 2002. ["Revisiting Economies of Size in American Education: Are We Any Closer to a Consensus?"](https://doi.org/10.1016/s0272-7757(01)00006-1) *Economics of Education Review* 21 (3): 245–262. [Scholar](https://scholar.google.com/scholar_lookup?title=Revisiting+economies+of+size+in+American+education%3A+are+we+any+closer+to+a+consensus%3F&doi=10.1016%2Fs0272-7757%2801%2900006-1)

[^aranco2020]: Aranco, Natalia. 2020. ["Panorama of Aging and Long-Term Care: Summary Chile."](https://doi.org/10.18235/0002770) Inter-American Development Bank (IDB). [Scholar](https://scholar.google.com/scholar_lookup?title=Panorama+of+Aging+and+Long-Term+Care%3A+Summary+Chile&doi=10.18235%2F0002770)

[^beuchert2018]: Beuchert, Louise, Maria Knoth Humlum, Helena Skyt Nielsen, and Nina Smith. 2018. ["The Short-Term Effects of School Consolidation on Student Achievement: Evidence of Disruption?"](https://doi.org/10.1016/j.econedurev.2018.05.004) *Economics of Education Review* 65: 31–47. [Scholar](https://scholar.google.com/scholar_lookup?title=The+short-term+effects+of+school+consolidation+on+student+achievement%3A+Evidence+of+disruption%3F&doi=10.1016%2Fj.econedurev.2018.05.004)

[^brummet2014]: Brummet, Quentin. 2014. ["The Effect of School Closings on Student Achievement."](https://doi.org/10.1016/j.jpubeco.2014.06.010) *Journal of Public Economics* 119: 108–124. [Scholar](https://scholar.google.com/scholar_lookup?title=The+effect+of+school+closings+on+student+achievement&doi=10.1016%2Fj.jpubeco.2014.06.010)

[^ds20minsal]: Ministry of Health of Chile (MINSAL). 2022. ["Decreto Supremo N.º 20 de 2021: Aprueba reglamento de establecimientos de larga estadía para personas mayores (ELEAM)."](https://www.bcn.cl/leychile/navegar?idNorma=1182129) Published September 30, 2022; in force since October 1, 2025 (replacing Decree 14/2010). Library of the National Congress of Chile (BCN).

[^duncombe2020]: Duncombe, William, and John Yinger. 2020. ["Does School District Consolidation Cut Costs?"](https://doi.org/10.1142/9789811201615_0019) In *Poverty and Proficiency*, World Scientific, 561–598. [Scholar](https://scholar.google.com/scholar_lookup?title=Does+School+District+Consolidation+Cut+Costs%3F&doi=10.1142%2F9789811201615_0019)

[^elacqua2012]: Elacqua, Gregory, Matías Martínez, Humberto Santos, and Daniela Urbina. 2012. ["School Closures in Chile: Access to Quality Alternatives in a School Choice System."](http://www.scielo.cl/pdf/ede/v39n2/art05.pdf) *Estudios de Economía* 39 (2): 179–202. [DOI](https://doi.org/10.4067/S0718-52862012000200005) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closures+in+Chile%3A+Access+to+quality+alternatives+in+a+school+choice+system&doi=10.4067%2FS0718-52862012000200005)

[^engberg2012]: Engberg, John, Brian Gill, Gema Zamarro, and Ron Zimmer. 2012. ["Closing Schools in a Shrinking District: Do Student Outcomes Depend on Which Schools Are Closed?"](https://doi.org/10.1016/j.jue.2011.10.001) *Journal of Urban Economics* 71 (2): 189–203. [Scholar](https://scholar.google.com/scholar_lookup?title=Closing+schools+in+a+shrinking+district%3A+Do+student+outcomes+depend+on+which+schools+are+closed%3F&doi=10.1016%2Fj.jue.2011.10.001)

[^epple2018]: Epple, Dennis, Akshaya Jha, and Holger Sieg. 2018. ["The Superintendent's Dilemma: Managing School District Capacity as Parents Vote with Their Feet."](https://doi.org/10.3982/qe592) *Quantitative Economics* 9 (1): 483–520. [Scholar](https://scholar.google.com/scholar_lookup?title=The+superintendent%27s+dilemma%3A+Managing+school+district+capacity+as+parents+vote+with+their+feet&doi=10.3982%2Fqe592)

[^grau2018]: Grau, Nicolás, Daniel A. Hojman, and Alejandra Mizala. 2018. ["School Closure and Educational Attainment: Evidence from a Market-Based System."](http://www.econ.uchile.cl/uploads/publicacion/b5a96b0864935586496a4959e10220c588993d2b.pdf) *Economics of Education Review* 65: 1–17. [DOI](https://doi.org/10.1016/j.econedurev.2018.05.003) · [Scholar](https://scholar.google.com/scholar_lookup?title=School+closure+and+educational+attainment%3A+Evidence+from+a+market-based+system&doi=10.1016%2Fj.econedurev.2018.05.003)

[^hara2015]: Hara, Toshihiko. 2015. ["Demographic Transition and Child/Elderly Care Cost."](https://doi.org/10.1007/978-4-431-54810-2_3) In *A Shrinking Society: Post-Demographic Transition in Japan*, SpringerBriefs in Population Studies, 25–30. [Scholar](https://scholar.google.com/scholar_lookup?title=Demographic+Transition+and+Child%2FElderly+Care+Cost&doi=10.1007%2F978-4-431-54810-2_3)

[^hillman2016]: Hillman, Nicholas W. 2016. ["Geography of College Opportunity: The Case of Education Deserts."](https://doi.org/10.3102/0002831216653204) *American Educational Research Journal* 53 (4): 987–1021. [Scholar](https://scholar.google.com/scholar_lookup?title=Geography+of+College+Opportunity%3A+The+Case+of+Education+Deserts&doi=10.3102%2F0002831216653204)

[^jeong2026]: Jeong, Jiwon, and Haeyeon Yoo. 2026. ["A Data-Informed, Rule-Based Decision-Support Framework for School Complex Facility Planning: Integrating Demographics, Surrounding Facilities, and Local Context."](https://link.springer.com/content/pdf/10.1007/s44515-026-00020-2.pdf) *Architectural Research* 28 (1): art. 18. [DOI](https://doi.org/10.1007/s44515-026-00020-2) · [Scholar](https://scholar.google.com/scholar_lookup?title=A+Data-Informed%2C+Rule-Based+Decision-Support+Framework+for+School+Complex+Facility+Planning%3A+Integrating+Demographics%2C+Surrounding+Facilities%2C+and+Local+Context&doi=10.1007%2Fs44515-026-00020-2)

[^ley21040]: Library of the National Congress of Chile (BCN). 2017. ["Ley N.º 21.040: Crea el Sistema de Educación Pública."](https://www.bcn.cl/leychile/navegar?idNorma=1111237) Published in the Official Gazette, November 24, 2017.

[^ley21805]: Library of the National Congress of Chile (BCN). 2026. ["Ley N.º 21.805: Reconoce el derecho al cuidado y crea el Sistema Nacional de Apoyos y Cuidados (SNAC)."](https://www.bcn.cl/leychile/navegar?idNorma=1221443) Enacted February 2 and published in the Official Gazette, February 16, 2026.

[^malik2018]: Malik, Rasheed, Katie Hamm, Leila Schochet, Cristina Novoa, Simon Workman, and Steven Jessen-Howard. 2018. ["America's Child Care Deserts in 2018."](https://www.americanprogress.org/article/americas-child-care-deserts-2018/) Center for American Progress. Think-tank report.

[^mext2025]: Ministry of Education, Culture, Sports, Science and Technology of Japan (MEXT). 2025. ["Survey on the Utilization of Closed School Facilities as of May 1, 2024 (令和6年度 廃校施設活用状況実態調査)."](https://www.mext.go.jp/content/20250331-mxt_sisetujo-000012748_9.pdf) *Minna no Haikō* portal: <https://www.mext.go.jp/a_menu/shotou/zyosei/1296809.htm>. Official ministry report.

[^res2prlac]: Undersecretariat of Social Services (Ministry of Social Development and Family, MDSF). 2026. "Resolución N.º 2, de 30 de enero de 2026: Modifica Resolución N.º 5, de 2025, sobre ejecución, componentes y beneficiarios de la Asignación 24-03-351 Red Local de Apoyos y Cuidados (PRLAC)." Library of the National Congress of Chile (BCN) / BIDAT BIP 2024–2027 (cutoff 2026-11-30): <https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/registro-de-proyectos-de-inversion>.

[^schiltz2017]: Schiltz, Fritz, and Kristof De Witte. 2017. ["Estimating Scale Economies and the Optimal Size of School Districts: A Flexible Form Approach."](https://doi.org/10.1002/berj.3312) *British Educational Research Journal* 43 (6): 1048–1067. [Scholar](https://scholar.google.com/scholar_lookup?title=Estimating+scale+economies+and+the+optimal+size+of+school+districts%3A+A+flexible+form+approach&doi=10.1002%2Fberj.3312)

[^koreatimes2025]: The Korea Times. 2025. ["Over 4,000 schools shut down in Korea amid declining student population."](https://www.koreatimes.co.kr/southkorea/society/20250223/over-4000-schools-shut-down-in-korea-amid-declining-student-population) February 23, 2025. News report (non-peer-reviewed) citing Ministry of Education figures for South Korea.

[^yu2026]: Yu, Xiaolian, Satoshi Ishii, and Yi Qu. 2026. ["A Study on the Conversion of Schools into Senior Care Facilities in China: Analysis from Building Codes and Conversion Cases."](https://www.jstage.jst.go.jp/article/aija/91/844/91_1260/_pdf) *Journal of Architecture and Planning (Transactions of AIJ)* 91 (844): 1260–1271. [DOI](https://doi.org/10.3130/aija.91.1260) · [Scholar](https://scholar.google.com/scholar_lookup?title=A+STUDY+ON+THE+CONVERSION+OF+SCHOOLS+INTO+SENIOR+CARE+FACILITIES+IN+CHINA%3A+Analysis+from+building+codes+and+conversion+cases&doi=10.3130%2Faija.91.1260)
