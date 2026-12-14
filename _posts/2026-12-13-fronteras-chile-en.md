---
layout: single
classes:
  - post-editorial-hero-v2
title: "Borders in 3 Spoonfuls: What Does Chile Look Like Without Communes and Regions?"
subtitle: "SIVUST's public value (available via BIDAT) and what happens when challenging municipal maps: all 19 official series, Voronoi lenses, MAUP scale drift, and a 7D applied policy agenda across 6,862 Neighborhood Units"
date: 2026-12-13 10:00:00 -0300
last_modified_at: 2026-12-13 10:15:00 -0300
categories: [datos, politica-publica, territorio]
tags: [chile, open-data, sivust, igvust, bidat, administrative-boundaries, maup, voronoi, census-2024]
description: "Sharing Chile's 19 official SIVUST series (publicly available on BIDAT), testing how far communes and regions cut vulnerability clusters, and outlining concrete 7D uses for public policy, research, and local investment."
excerpt: "With SIVUST's 19 series publicly available on BIDAT, Chile adds a rare monthly small-area data resource. Opening its 6,862 Neighborhood Units shows breaks both at borders and inside communes alongside concrete 7D policy uses."
author: clabra
author_profile: true
comments: true
published: true
data_provenance: official
lang: en
ref: fronteras-chile
permalink: /fronteras-chile/
toc: true
toc_sticky: true
math: false
visual_id: fronteras-chile
visual_ref: fronteras-chile
entorno: "Python (scipy, shapely, geopandas, networkx, scikit-learn, pyogrio), R (r-geo: sf, arrow), DuckDB, QGIS 4.4 (cli-anything-qgis + PyQGIS), Blender 5.3.1 (Cycles), ECharts, and INE/BIDAT/SII/SUBDERE/OSM cartography; reproducible descriptive analysis with independent R replication"
repo: null
ai_disclosure:
  level: some_ai
  components:
    text: assisted
    hero: human
  detail: "Multi-agent AI assistance (Gemini, Codex, Claude, and independent Python/R replications) for code, spatial econometrics, QGIS 4.4 cartography, deterministic Blender 5.3.1 3D hero rendering (zero AI-generated pixels), and adversarial auditing; methodological design, verification, and interpretation remain the author's responsibility."
header:
  overlay_image: /assets/images/heroes-v2/fronteras-chile/hero-1600x900.webp
  overlay_image_mobile: /assets/images/heroes-v2/fronteras-chile/hero-mobile-800x450.webp
  overlay_filter: linear-gradient(90deg, rgba(9,11,24,0.94) 0%, rgba(9,11,24,0.68) 42%, rgba(9,11,24,0.14) 74%, rgba(9,11,24,0.08) 100%)
  show_overlay_excerpt: false
  teaser: /assets/images/heroes-v2/fronteras-chile/teaser-1280x720.webp
  teaser_mobile: /assets/images/heroes-v2/fronteras-chile/teaser-mobile-640x360.webp
  og_image: /assets/images/heroes-v2/fronteras-chile/og-1200x630.webp
  og_image_alt: "Deterministic 3D relief of Greater Santiago's urban core rendered in Blender 5.3.1 Cycles on a deep night-blue backdrop: 1,063 Neighborhood Units extruded by official November 2026 IGVUST vulnerability beneath translucent cyan walls tracing current municipal DPA borders."
distribution:
  social: true
  republish: [dev]
  feeds: [geo, python, r]
---

<style>
  :root {
    --fc-surface: #fffaf0;
    --fc-surface-sub: #f4efe4;
    --fc-ink: #26354c;
    --fc-muted: #526176;
    --fc-border: rgba(38, 53, 76, 0.16);
    --fc-teal: #176b7b;
    --fc-accent: #1d4e89;
    --fc-bubble-bg: #f1f7f8;
  }
  html[data-theme="dark"],
  html[data-theme="academic-night"],
  body.dark-theme {
    --fc-surface: #20242c;
    --fc-surface-sub: #161920;
    --fc-ink: #f2f5f8;
    --fc-muted: #b5beca;
    --fc-border: rgba(242, 245, 248, 0.14);
    --fc-teal: #64d8e9;
    --fc-accent: #7cc4fa;
    --fc-bubble-bg: #1b242c;
  }
  .page__content > p,
  .page__content > ul > li,
  .page__content > ol > li {
    text-align: justify;
    hyphens: auto;
  }
  .page__content .fc-spoiler {
    margin: 1.25rem 0 1.45rem;
    padding: 1rem 1.15rem;
    border-radius: 10px;
    background: var(--fc-surface);
    border: 1px solid var(--fc-border);
    border-left: 4px solid var(--fc-teal);
    text-align: left;
  }
  .page__content .fc-spoiler p {
    margin: 0 0 0.65rem;
    text-align: left;
  }
  .page__content .fc-spoiler ol {
    margin: 0.45rem 0 0;
    padding-left: 1.25rem;
  }
  .page__content .fc-spoiler li {
    margin-bottom: 0.4rem;
    text-align: left;
  }
  .page__content .fc-spoiler li:last-child {
    margin-bottom: 0;
  }
  .page__content .fc-spoiler-title {
    margin: 0 0 0.5rem;
    font-size: 0.9rem;
    font-weight: 700;
    letter-spacing: 0.02em;
    text-transform: uppercase;
    color: var(--fc-teal);
  }
  .page__content .fc-table-caption {
    margin: 1.25rem 0 0.4rem;
    font-size: 0.9rem;
    line-height: 1.45;
    color: var(--fc-muted);
    text-align: left;
  }
  .page__content .fc-gloss {
    display: inline;
  }
  .page__content .fc-term {
    appearance: none;
    -webkit-appearance: none;
    background: none;
    border: 0;
    border-bottom: 1.5px dotted var(--fc-teal);
    padding: 0 0.06rem;
    margin: 0;
    font: inherit;
    font-weight: 600;
    color: inherit;
    cursor: pointer;
    display: inline;
    line-height: inherit;
    border-radius: 2px;
    transition: background-color 120ms ease, color 120ms ease;
  }
  .page__content .fc-term::after {
    content: " ⓘ";
    font-size: 0.72em;
    font-weight: 600;
    color: var(--fc-teal);
    vertical-align: super;
    opacity: 0.9;
  }
  .page__content .fc-term:hover,
  .page__content .fc-term:focus-visible,
  .page__content .fc-gloss.is-open .fc-term {
    background: var(--fc-bubble-bg);
    color: var(--fc-teal);
    outline: 2px solid transparent;
  }
  .page__content .fc-term:focus-visible {
    outline: 2px solid var(--fc-teal);
    outline-offset: 2px;
  }
  .page__content .fc-bubble {
    display: none;
  }
  .page__content .fc-gloss.is-open .fc-bubble {
    display: block;
    margin: 0.5rem 0 0.7rem;
    padding: 0.65rem 0.9rem;
    border-radius: 8px;
    background: var(--fc-bubble-bg);
    border: 1px solid var(--fc-border);
    border-left: 3.5px solid var(--fc-teal);
    color: var(--fc-ink);
    font-size: 0.89rem;
    font-weight: 400;
    line-height: 1.5;
    text-align: left;
    hyphens: none;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.07);
  }
  .page__content .fc-gloss-hint {
    margin: 0.4rem 0 1.1rem;
    font-size: 0.84rem;
    color: var(--fc-muted);
    text-align: left;
  }
  .page__content figure.fronteras-figure {
    width: 100%;
    box-sizing: border-box;
    margin: 1.4rem 0 1.65rem;
    padding: 0.75rem;
    border-radius: 10px;
    background: var(--fc-surface);
    border: 1px solid var(--fc-border);
    transition: border-color 140ms ease;
  }
  .page__content figure.fronteras-figure:hover {
    border-color: var(--fc-teal);
  }
  .page__content figure.fronteras-figure figcaption {
    margin-top: 0.65rem;
    font-size: 0.88rem;
    line-height: 1.45;
    color: var(--fc-muted);
    text-align: left;
  }
  .page__content figure.fronteras-figure .figure-source,
  .page__content figure.fronteras-figure .figure-data {
    display: inline-block;
    margin-right: 0.5rem;
    font-size: 0.82rem;
  }
  .page__content .fc-explorer-callout {
    margin: 1.35rem 0 1.5rem;
    padding: 0.95rem 1.1rem;
    border-radius: 10px;
    background: var(--fc-surface-sub);
    border: 1px solid var(--fc-border);
    border-left: 4px solid var(--fc-accent);
    text-align: left;
  }
  .page__content .fc-explorer-callout p {
    margin: 0;
    text-align: left;
  }
  @media print {
    .page__content .fc-term {
      border-bottom: 0;
      font-weight: inherit;
    }
    .page__content .fc-term::after,
    .page__content .fc-bubble,
    .page__content .fc-gloss-hint {
      display: none !important;
    }
  }
</style>

On December 10, 2026, Chile released a rare open government dataset: the Undersecretariat of Social Evaluation at the Ministry of Social Development and Family (MDSF) published the complete **Socioterritorial Vulnerability Indicator System (SIVUST)**, November 2026 release, through the [Integrated Data Bank (BIDAT)](https://bidat.gob.cl/) portal ([November 2026 dataset](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/bases-de-datos-noviembre-2026)). Any commune (Chilean municipality), regional government, journalist, researcher, or resident can freely download all **19 territorial series** in Excel or CSV, together with an official PDF variable dictionary: 18 component indicators across 7 dimensions plus the composite Global Index of Socioterritorial Vulnerability (IGVUST), expressed from 0 to 100 in the official documentation (where higher scores mark greater relative vulnerability). The package also provides <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain 57 quintile columns">57 quintile columns</button><span class="fc-bubble" role="note">Classifications published for all 19 series across three scales: national, regional, and communal (19 × 3 = 57), ordered with quintile 1 as highest vulnerability and quintile 5 as lowest vulnerability. Ties or small counts can create unequal or empty tiers, and code 0 flags zero within-commune variance (as in FCM and YPLL).</span></span> across all 6,862 <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain Neighborhood Units (UVs)">Neighborhood Units (UVs)</button><span class="fc-bubble" role="note">Chile&#x27;s official sub-municipal territorial subdivisions (for instance, urban neighborhoods or rural localities and sectors). The November 2026 SIVUST release covers 6,862 UVs with assigned RSH residents.</span></span> with assigned <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain Social Registry of Households (RSH)">Social Registry of Households (RSH)</button><span class="fc-bubble" role="note">MDSF&#x27;s self-enrolled administrative registry: it totals 17,102,717 people in the November 2026 communal and regional files, of whom 16,126,873 are assigned to a UV (roughly 87% of the 2024 Census; 975,844 have no UV assignment and upper-income households are underrepresented relative to universal censuses).</span></span> residents (16,126,873 residents in UVs out of 17,102,717 in communal tables; the commune of Antártica has zero RSH population).

To put SIVUST in perspective, compare it with international small-area benchmarks (not as methodological equivalents, but to contrast granularity and update frequency). In England, the classic reference is the *English Indices of Deprivation* (IoD, whose composite index is the IMD), measuring multiple deprivation across 7 domains over 33,755 <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain LSOAs">LSOAs</button><span class="fc-bubble" role="note">Lower-layer Super Output Areas: England&#x27;s small-area statistical units averaging roughly 1,670 residents each (2021 Census).</span></span> averaging roughly 1,670 residents (Noble et al. 2006; MHCLG 2025). Despite its depth (55 indicators in the 2025 edition), England's IoD updates on an irregular **4- to 6-year cycle** (2015, 2019, and October 2025). In the United States, the *Area Deprivation Index* (ADI) in the *Neighborhood Atlas* (Kind and Buckingham 2018; 17 census block-group indicators) and the *Social Vulnerability Index* (SVI) from the Centers for Disease Control and Prevention and ATSDR (CDC/ATSDR 2024; 16 variables in its current edition, up from 15 in Flanagan et al. 2011, at the census-tract level) rely on 5-year rolling *American Community Survey* estimates, released biennially for SVI.

In Oceania and Latin America, the update-frequency gap is even wider. The Australian Bureau of Statistics (ABS 2023) publishes *Socio-Economic Indexes for Areas* (SEIFA) down to Statistical Area Level 1 (SA1, 200 to 800 residents), but strictly tied to the **5-year national census** (aggregating to local governments via weighted averages). In South America, indices like Brazil's *Índice Brasileiro de Privação* (IBP / BrazDep; Allik et al. 2020) started with three 2010 Census variables and incorporated 2022 Census data in 2026. One caveat matters: IoD, ADI, SVI, and SEIFA draw on universal census populations, whereas SIVUST builds on Chile's self-enrolled RSH (covering roughly 87% of the 2024 Census in UVs). Even with that distinction, SIVUST stands out by pairing **sub-municipal granularity** (6,862 UVs), **18 open indicators plus 57 quintile columns**, and **monthly releases** integrating administrative registries of varying refresh cycles.

I wrote this first installment to **spread awareness of SIVUST** so more local teams, researchers, and residents download and use its tables from BIDAT. I also test a central question: **how far do communal or regional borders actually cut vulnerability clusters?** Opening all 19 series produces a more complex picture than municipal rankings imply, and one sensitive to spatial aggregation: the classic <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain MAUP">MAUP</button><span class="fc-bubble" role="note">Modifiable Areal Unit Problem: the effect where averages, correlations, or rankings change depending on how boundaries are drawn or how large zones are. Example: grouping the exact same households by commune or by a hexagonal grid can change who tops a ranking without any family&#x27;s real situation changing.</span></span> (Fotheringham and Wong 1991; Horner and Murray 2002; Wong 2009).

<p class="fc-gloss-hint"><em>Reading tip:</em> click or tap any dotted term marked <strong>ⓘ</strong> to open a plain-language definition (with an everyday example for complex concepts).</p>

<div class="fc-spoiler">
  <div class="fc-spoiler-title">What you will discover in these 3 spoonfuls (and where to start)</div>
  <p><strong>Chile now publishes open monthly vulnerability data for 6,862 Neighborhood Units on BIDAT. Moving past a single municipal ranking reveals two sides of the map: some borders mark steep street-level cliffs, yet nearly half of the sharpest gaps sit inside communes themselves.</strong></p>
  <ol>
    <li><strong><a href="#spoonful-1">Spoonful 1 (Opening all 18 pieces):</a></strong> Why does the headline score exaggerate the jump when crossing a municipal line? Two indicators measured only at the commune level (FCM and YPLL) drive nearly 30% of index variance. Removing them cuts the average border jump by 82.7%, yet the 16 UV-native indicators still reveal real contrasts both across borders (1.86x chance) and inside communes (62.7% of top breaks).</li>
    <li><strong><a href="#spoonful-2">Spoonful 2 (Erasing communes and regions from the map):</a></strong> What happens when Chile's official boundaries compete against blind geometry and data-driven maps? Communes still beat random maps and match sharp street-level cliffs like La Florida vs. La Pintana or La Serena vs. Coquimbo, whereas Chile's 16 regions do not stand apart from random blocks on the scalar score and changing scale shifts factor weights by up to 35 points.</li>
    <li><strong><a href="#spoonful-3">Spoonful 3 (Putting SIVUST to work today):</a></strong> If redrawing municipal borders by statute is not the goal, what does Chile gain from this release? A practical guide to moving beyond communal averages across 7 dimensions for policy evaluation, spatial geography, urban planning, and locally tailored public and private investment.</li>
  </ol>
</div>

All results are **strictly descriptive** (neither causal estimates nor a municipal redistricting proposal), aligning with Chilean research showing that labor markets (Casado-Díaz, Martínez-Bernabéu, and Rowe 2017), urban-rural territories (Berdegué et al. 2015), and residential segregation (Sabatini, Cáceres, and Cerda 2001) routinely cross administrative boundaries.

## Spoonful 1: Why opening all 18 indicators changes what appears at every border {#spoonful-1}

SIVUST ([Exempt Resolution No. 41 of 2026](https://www.bcn.cl/leychile/navegar?idNorma=1225980), November 2026 release) summarizes **18 indicators** across **7 dimensions** (Income, Work & Pensions, Health & Dependency, Education, Housing, Accessibility, and Safety) via 1-factor <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain Exploratory Factor Analysis (EFA)">Exploratory Factor Analysis (EFA)</button><span class="fc-bubble" role="note">A statistical method that condenses multiple indicators into one composite score by giving higher weight to indicators that covary most strongly with the common factor. Example: if low income, weak employment, and pension gaps coincide in the same UVs, EFA weights them more heavily.</span></span>. Its construction is fully documented and auditable: MDSF publishes its weights and releases all 18 series individually via BIDAT.

One documented design choice carries major weight when reading territorial maps. Because of statistical and budgetary constraints, two indicators are measured at the commune level and assigned identically to every UV in the same commune: <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain Municipal Common Fund (FCM) share">Municipal Common Fund (FCM) share</button><span class="fc-bubble" role="note">A fiscal-dependence indicator (inside SIVUST&#x27;s Income dimension) measuring the share of total municipal revenue coming from Chile&#x27;s inter-municipal equalization fund; as a municipal budget metric, it is measured per commune rather than per UV.</span></span>, placed inside Income (9.0% nominal weight), and <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain Years of Potential Life Lost (YPLL)">Years of Potential Life Lost (YPLL)</button><span class="fc-bubble" role="note">A premature mortality indicator (inside Health &amp; Dependency) calculated at the communal level because annual deaths in small UVs are too sparse for stable rates.</span></span>, placed inside Health & Dependency (4.6%) (SIVUST Methodological Report, p. 86, Note 54). Because they do not vary within a commune, 100% of their variation occurs right at municipal borders.

<figure class="fronteras-figure" id="fig1-blackbox">
  <a class="image-popup post3-theme-link" href="/assets/images/fronteras-chile/sivust19-blackbox-weights-en.svg" data-light-href="/assets/images/fronteras-chile/sivust19-blackbox-weights-en.svg" data-dark-href="/assets/images/fronteras-chile/sivust19-blackbox-weights-en-dark.svg" title="Figure 1: Anatomy of IGVUST across 19 official series" aria-label="Open enlarged Figure 1">
    <img class="post3-theme-image" src="/assets/images/fronteras-chile/sivust19-blackbox-weights-en.svg" data-light-src="/assets/images/fronteras-chile/sivust19-blackbox-weights-en.svg" data-dark-src="/assets/images/fronteras-chile/sivust19-blackbox-weights-en-dark.svg" width="1260" height="680" loading="eager" decoding="async" alt="Two-panel chart showing the anatomy of IGVUST: nominal EFA weight vs. mean score share and Shorrocks variance share across 7 dimensions on the left, and controlled communal border jump drop from 18 full indicators to 16 UV-native indicators on the right.">
  </a>
  <figcaption><strong>Figure 1.</strong> Nominal EFA weights vs. mean score share and exact Shorrocks variance share by dimension (left), and controlled communal border jump across 18,717 contiguous borders with and without FCM and YPLL (right). Click to enlarge. <span class="figure-source">Data: SIVUST Nov. 2026 via BIDAT (6,862 valid UVs).</span> <span class="figure-data"><a href="/assets/data/fronteras-chile/fig1_blackbox_7d.csv" download>Download data (CSV)</a></span></figcaption>
</figure>

Applying unweighted <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain Shorrocks decomposition">Shorrocks decomposition</button><span class="fc-bubble" role="note">An exact accounting method splitting 100% of a composite index&#x27;s variance across its ingredients, capturing weight, spread, and shared linear covariance. Example: if one exam counts for only 15% of a grade but everyone scores similarly on everything else, that 15% drives almost all differences between students.</span></span> across all 6,862 valid UVs (Shorrocks 1982; Figure 1 and Table 1) shows what drives index variation. Together, FCM (in Income) and YPLL (in Health & Dependency) represent 20.3% of the mean score and **28.7% of total IGVUST variance**, more than twice their nominal weight. Meanwhile, urban dimensions such as Safety (-5.4%), Education (-3.8%), and Housing (-1.3%) post negative shares: they dampen part of the overall gap because they tend to rise in urban UVs whose composite score (driven largely by income, work, and rural access) is lower.

<p class="fc-table-caption"><strong>Table 1.</strong> Official nominal EFA weights, mean score shares, and exact Shorrocks variance shares across SIVUST's 7 dimensions on 6,862 valid UVs (FCM sits in Income; YPLL sits in Health & Dependency).</p>

| SIVUST Dimension | Nominal EFA Weight | Mean Score Share | Variance Share (Shorrocks) |
|---|---:|---:|---:|
| Income | 19.5% | 40.6% | 46.0% |
| Work & Pensions | 29.1% | 33.1% | 41.6% |
| Accessibility | 11.3% | 3.7% | 16.9% |
| Health & Dependency | 14.4% | 10.9% | 6.0% |
| Housing | 6.5% | 1.5% | -1.3% |
| Education | 12.1% | 7.4% | -3.8% |
| Safety | 7.2% | 2.7% | -5.4% |
{: .table--compact .table--scroll}

To measure how much municipal borders matter, I modeled the **absolute score contrast** across all 18,717 contiguous UV pairs, controlling for centroid distance, urbanicity gap, log RSH population, and macrozone. Using all 18 indicators (IGVUST-18), crossing a communal border adds **0.74 points** on a 0–100 scale above typical within-commune pairs (95% CI [0.50, 0.97]). Isolating the **16 UV-native indicators (IGVUST-UV16)** to focus strictly on sub-municipal deprivations (as a complement to the full index) drops that scalar jump to **0.13 points** (95% CI [-0.07, 0.32], *p* = 0.195): a point reduction of **82.7%** relative to the 0.74-point full-index jump, compared with 12.41 points for FCM and YPLL alone.

Yet the scalar UV-16 average captures only part of the gap. Evaluating the **multivariate jump** across those same 16 UV-native indicators (preventing opposing signs from canceling out), crossing a commune still adds **+0.64 points** (95% CI [0.37, 0.92], *p* < 0.0001), and 6 of 7 dimensions jump significantly. The near-zero scalar UV-16 jump stems partly from opposite-signed shifts (notably negative Accessibility) canceling in the average.

Indicator by indicator with <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain Benjamini-Hochberg adjustment (q)">Benjamini-Hochberg adjustment (q)</button><span class="fc-bubble" role="note">A multiple-testing correction (Benjamini and Hochberg 1995) that controls the expected false discovery rate (q-values) when testing many indicators simultaneously.</span></span> (Figure 2), permeability varies sharply. Municipal Common Fund share (17.29 points) and Years of potential life lost (5.94) mechanically lead municipal jumps. Among the 16 UV-native indicators, 12 cross the adjusted threshold (*q* < 0.05): 10 positive and 2 negative in accessibility, Distance to primary health care (-1.49 points) and Distance to primary school (-1.42), a sign reversal that appears after linearly controlling for distance and urbanicity (raw inter-commune jumps are positive: +4.3 and +4.1 points). The remaining 4 show no significant border jump (*q* ≥ 0.05): Grade-for-age lag (0.15), Lack of drinking water (-0.39), Out-of-school children and youth (0.42), and External doubling-up (0.43). Across regional borders, 9 of 18 contrasts are significant (7 positive and 2 negative: Lack of drinking water at -2.79 and Weighted crime at -3.16).

<figure class="fronteras-figure" id="fig2-permeability" data-fronteras-chart="fig2-permeability" data-chart-data="/assets/data/fronteras-chile/sivust19_interactive.json">
  <div class="fc-mount"></div>
  <div data-fronteras-fallback>
    <a class="image-popup post3-theme-link" href="/assets/images/fronteras-chile/sivust19-border-permeability-en.svg" data-light-href="/assets/images/fronteras-chile/sivust19-border-permeability-en.svg" data-dark-href="/assets/images/fronteras-chile/sivust19-border-permeability-en-dark.svg" title="Figure 2: Border permeability across all 18 SIVUST indicators" aria-label="Open enlarged Figure 2">
      <img class="post3-theme-image" src="/assets/images/fronteras-chile/sivust19-border-permeability-en.svg" data-light-src="/assets/images/fronteras-chile/sivust19-border-permeability-en.svg" data-dark-src="/assets/images/fronteras-chile/sivust19-border-permeability-en-dark.svg" width="1240" height="740" loading="lazy" decoding="async" alt="Forest plot of controlled communal border jumps for all 18 SIVUST indicators sorted from lowest to highest, separating 2 communal indicators from 10 UV-level RSH indicators and 6 built-environment indicators with 95% CIs and adjusted significance.">
    </a>
  </div>
  <figcaption><strong>Figure 2.</strong> Interactive border permeability across all 18 SIVUST indicators on 18,717 contiguous borders (toggle communal vs. regional borders, filter indicators, and inspect 95% CIs). <span class="figure-data"><a href="/assets/data/fronteras-chile/fig2_permeability_18ind.csv" download>Download data (CSV)</a></span></figcaption>
</figure>

The same balance appears under multivariate <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain Wombling">Wombling</button><span class="fc-bubble" role="note">A spatial method that detects steep socio-territorial cliffs by locating the sharpest jumps between adjacent UVs, ignoring political lines. Example: instead of assuming shifts happen at municipal lines, it flags which shared UV boundaries exhibit the steepest changes.</span></span> (Womble 1951; top decile of weighted absolute differences summed on 0–100). Accounting for the **base rate** is essential: **80.0%** of all contiguous borders (14,967 of 18,717) sit inside communes and only **20.0%** cross a municipal line. Consequently, communal borders **do concentrate extreme breaks well above chance** (**2.62x** expected in 18D and **1.86x** even in UV-16). At the same time, in absolute volume, **47.5%** of 18D breaks (890 of 1,872) and **62.7%** of UV-16 breaks occur **inside the same commune**, creating internal gaps invisible to municipal averages.

<details class="fronteras-audit" markdown="1">
<summary>Technical details: index reconstruction, factor structure, official quintiles, RSH sensitivity, and daily flows</summary>

- **Exact IGVUST reconstruction and factor structure:** after capping extremes at the 99th percentile (winsorizing without dropping UVs) on four heavy-tailed variables (drinking water, crime, and health/school distances), the unrounded MDSF weighted sum reproduces official IGVUST within 10⁻¹². Across all 6,862 valid UVs, a single factor explains 23.4% of common variance (off-diagonal RMSE = 0.088), with 5 urban indicators loading negatively (-0.13 to -0.54) before absolute-value normalization, which is the algebraic source of negative Shorrocks shares for Safety, Education, and Housing.
- **Conservative standard errors (SEs) and interior placebos:** unweighted edge regressions over 18,717 contiguous pairs (shared land boundary over one meter; geographic-discontinuity framework in Keele and Titiunik 2015) take the maximum of two-way dyadic commune-cluster and symmetric commune block-bootstrap SEs. Interior placebo lines bisecting each multi-UV commune yield point jumps of -0.09 points (18D) and -0.10 (UV-16).
- **Official quintiles and p2 rule:** in the November 2026 release, 100.0% of the 6,862 valid UVs record code zero for the communal quintile of FCM and YPLL (official convention when within-commune variance is zero). Isolating UV-16 shifts 39.8% of UVs across national quintiles, and 69.5% differ between national and communal quintiles (31.1% by two or more quintiles). Because downloadable files do not include per-UV p2 imputation flags (which impute UVs below the national 2nd percentile of RSH population from same-commune neighbors), I tested size strata: restricting to RSH ≥ 250 (14,827 borders; 79.2% of total) and RSH ≥ 1,000 (7,817 borders; 41.8% of total) moves the UV-16 communal jump from 0.13 to 0.15 and 0.20 points, while the regional UV-16 jump at RSH ≥ 1,000 turns negative (-1.36 points, *p* = 0.011).
- **Daily cross-border flows (Census 2024 & Ministry of Education, MINEDUC 2025):** in the 2024 Census (7,791,748 valid commuting links), 46.19% of workers employed outside their home cross a municipal border daily; in MINEDUC 2025 enrollment (3,541,117 students), 26.41% attend school outside their home commune.

</details>

## Spoonful 2: Erasing the DPA to see how borders and scale reshape clusters {#spoonful-2}

Spoonful 1 uncovered an instructive tension: communal lines concentrate sharp breaks above chance, yet most steep UV-16 breaks sit inside communes themselves. That leads to a straightforward question: **how well do Chile's communes and regions actually organize the geography of vulnerability?**

Because there is no absolute grade for a map, the point of this exercise is to **benchmark Chile's Political-Administrative Division (DPA) against two clear yardsticks** across all 6,862 valid UVs (not as a redistricting proposal, but to measure how much territorial structure current borders capture):

- **A lower yardstick (blind geometric maps, ignoring social data):** five <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain Voronoi diagrams">Voronoi diagrams</button><span class="fc-bubble" role="note">A blind geometric partition that groups every UV with its nearest center without looking at municipal borders or social data. Example: dividing a city by assigning each house to its closest subway station or plaza.</span></span> that partition Chile purely by proximity or population balance (346 municipal seats; DPA-free Centroidal Voronoi via Lloyd's algorithm, Xin et al. 2016; RSH-balanced <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain Laguerre-Voronoi">Laguerre-Voronoi</button><span class="fc-bubble" role="note">A power-diagram variant of Voronoi that adjusts each center&#x27;s reach so zones end up with balanced populations. Example: drawing school catchment zones so no school overflows while another sits half empty.</span></span>, Aurenhammer 1987; employment multiplicative Voronoi; and three real OpenStreetMap road-network pilots, Okabe et al. 2008), alongside **100 size-matched random contiguous maps**. If an administrative map fails to beat blind geometry or chance, its boundaries add little statistical value.
- **An upper yardstick (data-driven maps built from the indicators themselves):** heuristic spatial regionalization algorithms (<span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain SKATER, Ward, and Louvain">SKATER, Ward, and Louvain</button><span class="fc-bubble" role="note">Three heuristic spatial regionalization algorithms that group similar neighboring UVs without obeying administrative lines. SKATER prunes a minimum spanning tree of similar neighbors; Ward merges adjacent zones that add the least internal mix; and Louvain (Blondel et al. 2008) detects dense communities at a chosen resolution parameter (here γ = 1.0, yielding 101 zones).</span></span>; Assunção et al. 2006) that group similar neighboring UVs across all 18 or 16 series without obeying municipal or regional lines. Because they optimize on the very indicators being evaluated, they act as **in-sample upper benchmarks** showing how much homogeneity a map could capture, not as blind competitors or global optima.

Figure 3 makes this test visible at a glance. **Panel 1** maps current communes in sequential shades of blue using official IGVUST (darker blue signals higher relative vulnerability). **Panels 2 and 3** draw two alternative lenses (blind Laguerre-Voronoi and data-driven SKATER-18D), coloring each new zone distinctly while keeping current DPA municipal borders overlaid as dotted lines: wherever one color crosses a dotted line, the method merges UVs from neighboring communes; wherever several colors sit inside a dotted line, it splits an internally diverse commune.

<figure class="fronteras-figure" id="fig3-qgis-lenses">
  <a class="image-popup post3-theme-link" href="/assets/images/fronteras-chile/chile-without-dpa-voronoi-en.svg" data-light-href="/assets/images/fronteras-chile/chile-without-dpa-voronoi-en.svg" data-dark-href="/assets/images/fronteras-chile/chile-without-dpa-voronoi-en-dark.svg" title="Figure 3: Three territorial lenses in QGIS (DPA, Laguerre-Voronoi, and SKATER-18D)" aria-label="Open enlarged Figure 3">
    <img class="post3-theme-image" src="/assets/images/fronteras-chile/chile-without-dpa-voronoi-en.svg" data-light-src="/assets/images/fronteras-chile/chile-without-dpa-voronoi-en.svg" data-dark-src="/assets/images/fronteras-chile/chile-without-dpa-voronoi-en-dark.svg" width="1280" height="860" loading="lazy" decoding="async" alt="QGIS 2x3 cartographic mosaic over Greater Santiago's consolidated urban core and the Gran Concepción–Chillán corridor: Panel 1 shows current DPA in a sequential blue official 0-100 IGVUST choropleth; Panels 2 and 3 show Laguerre-Voronoi RSH and SKATER-18D in distinct categorical zone colors with dotted DPA communal boundaries and the red Ñuble–Biobío regional border overlaid.">
  </a>
  <figcaption><strong>Figure 3.</strong> The same territory under three lenses in QGIS 4.4 (Greater Santiago urban core top; Gran Concepción–Chillán corridor bottom). Panel 1 shows official IGVUST (0–100) in sequential blue as reference; Panels 2 and 3 assign each new zone a distinct hue (adjacent zones never share a color) with dotted DPA communal borders and the red Ñuble–Biobío regional border overlaid. Click to enlarge.</figcaption>
</figure>

To score every partition fairly (weighted by RSH population in UVs), Table 2 tracks three practical questions: **how much UV inequality each map summarizes** via scalar <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain variance explained (η²)">variance explained (η²)</button><span class="fc-bubble" role="note">The share of UV-level differences explained simply by knowing which zone a UV belongs to (0% to 100%). Example: an η² of 42% means less than half of UV inequality sits between communes; the remaining 58% lies inside them.</span></span> and <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain multivariate cohesion">multivariate cohesion</button><span class="fc-bubble" role="note">Extends η² to all 18 or 16 indicators at once: it measures the share of total variance across all series explained simultaneously by zone averages, weighted by SIVUST weights and RSH population.</span></span> across all 18 or 16 series; **how balanced and spatially continuous its zones are** (population coefficient of variation, CV, where lower is more even, and share of spatially connected zones, since fragmented islands are impractical); and **how closely it matches the current DPA (communes or regions)** via <span class="fc-gloss"><button type="button" class="fc-term" aria-expanded="false" aria-label="Explain AMI and VI">AMI and VI</button><span class="fc-bubble" role="note">Metrics comparing two territorial maps: Adjusted Mutual Information (AMI, 0 to 1) measures agreement above chance, while Variation of Information (VI, in bits) measures information lost between partitions (0 bits means identical maps).</span></span> (Romano et al. 2016), plus agreement between 18D and 1D partitions. For exact counts: DPA has 345 active communes (Antártica commune has zero RSH residents vs. 346 seats), employment multiplicative Voronoi retains 338 active cells after absorbing 8 small seeds, and Louvain-18D yields 101 emergent zones (γ = 1.0), so it is not directly comparable to 346-zone maps.

<p class="fc-table-caption"><strong>Table 2.</strong> Current DPA compared against blind geometric Voronoi partitions and in-sample optimized spatial regionalization benchmarks (SKATER, Ward, and Louvain) across 6,862 valid UVs, weighted by RSH population in UVs.</p>

| Partition (6,862 UVs; active K) | η² IGVUST-18 | η² UV-16 | 18D / UV-16 Cohesion | Pop. CV | Connected | DPA Agreement (AMI / VI bits) | 18D vs. 1D (AMI) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Current DPA: Communes (345)** | **67.8%** | 41.8% | 66.3% / 53.3% | 1.43 | 95.4% | 1.000 / 0.00 | n/a |
| Municipal Seats Voronoi (346) | 61.1% | 40.3% | 61.4% / 52.7% | 1.33 | 81.8% | 0.846 / 1.41 | n/a |
| **Laguerre-Voronoi RSH (346)** | 62.0% | **46.2%** | 63.7% / 58.9% | **0.25** | 63.3% | 0.670 / 3.01 | n/a |
| DPA-free CVT Lloyd (346) | 59.3% | 41.6% | 59.2% / 52.1% | 1.56 | 83.8% | 0.804 / 1.82 | n/a |
| Employment Multiplicative (338) | 58.2% | 37.1% | 58.9% / 49.6% | 1.49 | 81.7% | 0.844 / 1.45 | n/a |
| *SKATER-18D (346, in-sample)* | 81.7% | 68.4% | **83.7%** / 79.0% | 1.16 | 96.8% | 0.757 / 2.36 | 0.728 |
| *SKATER-UV16 (346)* | 78.4% | 70.6% | 79.3% / **80.2%** | 1.46 | 96.8% | 0.682 / 3.11 | 0.705 |
| *Spatial Ward-18D (346)* | 75.5% | 58.4% | 78.5% / 72.3% | 1.38 | 96.2% | 0.777 / 2.11 | 0.709 |
| *Louvain-18D emergent (101)* | 42.3% | 22.3% | 42.7% / 34.5% | 1.42 | 100.0% | 0.755 / 2.59 | 0.835 |
| **Current DPA: Regions (16)** | 14.8% | 8.6% | 19.5% / 20.5% | 1.38 | 62.5% | 1.000 / 0.00 | n/a |
| Laguerre-Voronoi RSH (16) | 25.3% | 10.9% | 27.5% / 23.9% | **0.26** | 43.8% | 0.748 / 1.84 | n/a |
| *SKATER-18D (16)* | 36.2% | 18.8% | 41.2% / 35.9% | 0.86 | 81.2% | 0.615 / 2.55 | 0.610 |
{: .table--compact .table--scroll}

Reading Table 2 alongside 100 size-matched random contiguous maps and the scale-drift test (Figure 4) yields three clear takeaways in plain terms:

1. **Communes capture real structure above chance, but lose their cushion without FCM and YPLL:** on full IGVUST-18, knowing the commune explains **67.8%** of UV variation, yet removing FCM and YPLL cuts that figure by **26.0 points** to **41.8%**. Put simply, nearly six out of ten points of sub-municipal inequality (UV-16) sit **inside** communes rather than between them. Communes still beat all 100 size-matched random contiguous maps (41.8% vs. 95th-percentile null 32.3%; 67.8% vs. 48.4% in 18D). Blind CVT Lloyd nearly ties them (41.6%), while Laguerre-Voronoi RSH beats them (46.2%, CV 0.25) by placing more cells where residents live, at the cost of disconnecting **36.7%** of its cells (63.3% connected vs. 95.4% for communes).
2. **Across Chile's 16 regions, the headline score performs no better than random blocks:** against 100 random ways of cutting Chile into 16 size-matched contiguous blocks, official regions land right in the middle of the distribution (**percentile 55** on UV-16 and **percentile 50** on IGVUST-18). In other words, regional averages explain no more headline variance than random contiguous blocks. On 16D multivariate cohesion (20.5%), regions do beat size-matched nulls (100th percentile), yet removing the size constraint drops them back below the 95th-percentile threshold (percentile 83 in 16D and 59 in 18D).
3. **Changing scale shifts the index weights themselves (MAUP):** re-estimating SIVUST's 1-factor EFA on communal averages rather than all 6,862 UVs shifts factor weights by **27.0 cumulative points** (largest move in Distance to primary health care: 4.3 points), and by **35.0 points** on 140 50-kilometer hexagons. Likewise, clustering on all 18 series in SKATER-18D diverges from 1D clustering (AMI = 0.728), reassigning **48.3%** of RSH residents in UVs. In short, the magnifying glass shapes the picture.

<figure class="fronteras-figure" id="fig4-maup-efa">
  <a class="image-popup post3-theme-link" href="/assets/images/fronteras-chile/sivust19-maup-efa-drift-en.svg" data-light-href="/assets/images/fronteras-chile/sivust19-maup-efa-drift-en.svg" data-dark-href="/assets/images/fronteras-chile/sivust19-maup-efa-drift-en-dark.svg" title="Figure 4: MAUP zoning effect and 1-factor EFA scale drift" aria-label="Open enlarged Figure 4">
    <img class="post3-theme-image" src="/assets/images/fronteras-chile/sivust19-maup-efa-drift-en.svg" data-light-src="/assets/images/fronteras-chile/sivust19-maup-efa-drift-en.svg" data-dark-src="/assets/images/fronteras-chile/sivust19-maup-efa-drift-en-dark.svg" width="1260" height="680" loading="lazy" decoding="async" alt="Two-panel MAUP chart across 18 indicators: 346-zone variance explained comparing 18 vs. 16 indicators against 100 size-matched random contiguous zonings on the left, and cumulative 1-factor EFA weight drift across spatial scales from UV to 50-kilometer hexagons and regions on the right.">
  </a>
  <figcaption><strong>Figure 4.</strong> Zoning effect at 346 zones comparing 18 vs. 16 UV-native indicators against 100 size-matched contiguous random zonings (left), and 1-factor EFA weight drift when aggregating from UV to communes and hexagons (right; the 16-region point is illustrative only as fewer observations than variables make the model unidentified). Click to enlarge. <span class="figure-data"><a href="/assets/data/fronteras-chile/fig4_maup_efa_drift.csv" download>Download EFA drift data (CSV)</a></span></figcaption>
</figure>

National averages show that municipal borders mix sharp breaks with wide internal dispersion, but **what does a strong cross-border break look like on the ground?** To avoid cherry-picking examples, I applied one fixed selection rule across all urban cross-commune UV pairs nationwide (at least 1,500 RSH residents per side and centroids within 3.5 kilometers) and extracted the largest IGVUST-18 jump inside Greater Santiago and the largest outside the Metropolitan Region (RM) (Figure 5):

- **Greater Santiago (La Florida vs. La Pintana):** UV 131105551 (La Florida, 5,081 RSH residents, quintile 5) and UV 131125582 (La Pintana, 24,574 residents, quintile 1) share a municipal border with centroids just **0.85 kilometers** apart. Crossing that border raises IGVUST-18 by **+13.6 points** (24.9 to 38.5, jumping **5,481 spots** in the national ranking), where Income (+21.4, including +38.8 in FCM) and Health (+7.0) add the municipal gap. Far from being purely a fiscal artifact, removing FCM and YPLL leaves a **+10.8-point** UV-16 jump (23.4 to 34.2), led by UV-native indicators: Safety (+76.6 points), overcrowding (+13.7), Work & Pensions (+8.9), and the RSH socioeconomic rating (CSE, +6.5).
- **La Serena–Coquimbo conurbation (outside RM):** UV 4101535 (La Serena, 9,445 RSH residents, quintile 5) and UV 4102449 (Coquimbo, 50,997 residents, quintile 1) meet along the municipal line with centroids **2.36 kilometers** apart. The gap reaches **+10.2 points** in IGVUST-18 (24.8 to 34.9; **4,680 spots**; Income +18.5 with +23.1 in FCM) and **+9.3 points** in UV-16 (24.5 to 33.8): over 90% of the jump survives without FCM or YPLL, driven in the UV-16 layer by Safety (+63.9), CSE (+14.6), overcrowding (+8.8), and Work (+5.7).

<figure class="fronteras-figure" id="fig5-uv-border-cases">
  <a class="image-popup post3-theme-link" href="/assets/images/fronteras-chile/sivust19-uv-border-cases-en.svg" data-light-href="/assets/images/fronteras-chile/sivust19-uv-border-cases-en.svg" data-dark-href="/assets/images/fronteras-chile/sivust19-uv-border-cases-en-dark.svg" title="Figure 5: Two sharp breaks across contiguous cross-commune Neighborhood Units" aria-label="Open enlarged Figure 5">
    <img class="post3-theme-image" src="/assets/images/fronteras-chile/sivust19-uv-border-cases-en.svg" data-light-src="/assets/images/fronteras-chile/sivust19-uv-border-cases-en.svg" data-dark-src="/assets/images/fronteras-chile/sivust19-uv-border-cases-en-dark.svg" width="1280" height="860" loading="lazy" decoding="async" alt="Two-case figure of sharp cross-commune Neighborhood Unit border breaks: top, Greater Santiago comparing La Florida (UV 131105551, Q5) and La Pintana (UV 131125582, Q1) 0.85 km apart with a +13.6-point IGVUST-18 jump and +10.8-point UV-16 jump; bottom, La Serena (UV 4101535, Q5) and Coquimbo (UV 4102449, Q1) 2.36 km apart with a +10.2-point IGVUST-18 jump and +9.3-point UV-16 jump. Local micro-maps on the left highlight the shared border; dumbbell charts on the right decompose IGVUST-18, UV-16, and all 7 SIVUST dimensions.">
  </a>
  <figcaption><strong>Figure 5.</strong> Two sharp breaks across contiguous cross-commune Neighborhood Units chosen under a fixed rule (largest urban IGVUST-18 jump with ≥ 1,500 RSH residents per side and centroids ≤ 3.5 km, inside Greater Santiago and outside RM). In both pairs the cliff persists after removing FCM and YPLL, and all three alternative partitions (SKATER-18D, SKATER-UV16, and Laguerre-Voronoi) also place a boundary right on this border. Click to enlarge. <span class="figure-source">Data: SIVUST Nov. 2026 via BIDAT.</span> <span class="figure-data"><a href="/assets/data/fronteras-chile/fig5_uv_border_cases.csv" download>Download cases (CSV)</a></span></figcaption>
</figure>

What makes both pairs telling is that **both data-driven partitions (SKATER-18D and SKATER-UV16) split both pairs along the exact same municipal border**, and the data-blind geometric partition (Laguerre-Voronoi) also coincides on that boundary. Here, the statutory boundary aligns with a deep urban fracture spanning safety, income, work, and housing. Still, these extreme pairs illustrate what a real border cliff looks like rather than a universal national rule: as Spoonful 1 showed, 62.7% of top UV-16 breaks still happen inside communes.

If communes mix real cliffs with deep internal gaps and regions barely group the composite score better than chance, the practical closing question is not which map to redraw, but how to put this sub-municipal granularity to work today.

<details class="fronteras-audit" markdown="1">
<summary>Technical details: OSM road-network pilots, regional EFA rank limit, and property-value drift</summary>

- **Real road-network Voronoi pilots (OpenStreetMap, UV-16 η² metric):** in the Ñuble–Biobío corridor (445 UVs), road-distance (34.7%) and travel-time cells (34.2%) slightly outperform DPA communes (34.0%), though DPA retains the lead on IGVUST-18 (62.9% vs. 62.1% and 61.5%). In Greater Santiago (1,133 UVs in the full metropolitan pilot), road-distance cells reach 44.5% vs. 47.0%; and in the rural Maule–Ñuble corridor (229 UVs), travel-time reaches 22.5% (road-distance 21.8%) vs. 25.2% for DPA.
- **Regional EFA rank limit:** with 16 regions and 18 indicators, the correlation matrix is singular and 1-factor EFA is unidentified; full-rank drift is therefore reported on 345 communes (27.0 points) and 140 50-kilometer hexagons (35.0 points).
- **Scale drift on external correlations:** Spearman's rank correlation (*ρ*) between IGVUST and mean property assessments from Chile's Internal Revenue Service (SII) shifts from -0.602 on 2-kilometer hexagons to -0.546 on 50-kilometer hexagons (Pearson: -0.558 to -0.490). In SKATER-18D (346 zones), 28.0% of zones cross municipal borders and 6.9% cross regional borders.

</details>

## Spoonful 3: Public policy, applied research, and local investment across 7 dimensions {#spoonful-3}

The practical takeaway is direct: **SIVUST's main value lies in using its 7 dimensions per Neighborhood Unit, not in redrawing municipal maps**. Fiscal-federalism scholarship (Oates 1999) warns that reorganizing municipalities to sort homogeneous areas risks deepening fiscal gaps unless equalization via FCM is reformed, besides requiring presidential organic constitutional legislation ([Constitution](https://www.bcn.cl/leychile/navegar?idNorma=242302), Arts. 65 and 110; [Decree with Force of Law, DFL, No. 1 of 2006, Law No. 18,695](https://www.bcn.cl/leychile/navegar?idNorma=251693); [DFL No. 3-18,715](https://www.bcn.cl/leychile/navegar?idNorma=30236); Undersecretariat for Regional and Administrative Development, SUBDERE, [Exempt Resolution No. 3,874 of 2025](https://www.bcn.cl/leychile/navegar?idNorma=1214813)).

Opening **all 7 dimensions and 18 indicators at the Neighborhood Unit level** (the November 2026 release with 57 quintile columns on [BIDAT](https://bidat.gob.cl/), building on monthly IGVUST cuts since 2025) changes how Chile can study, target, and invest across space. Moving past single municipal rankings opens concrete work for four groups:

- **Economists and policy evaluators:** pairing 6,862 UVs with periodic releases supports sharper quasi-experimental studies (such as difference-in-differences or geographic border discontinuities) on how local labor shocks, transit infrastructure, or social programs play out across small areas. Joined with Census 2024, SII property assessments, MINEDUC enrollment, or administrative registries, it also lets teams audit subsidy targeting and measure inclusion and exclusion errors hidden by communal averages.
- **Quantitative geographers and spatial scientists:** 18 standardized indicators published at Neighborhood Unit scale (16 measured natively at UV scale plus 2 communal indicators assigned to UVs) and refreshed between censuses enable local spatial autocorrelation, soft-boundary analysis, real road-network accessibility studies, and MAUP sensitivity audits before public funds are allocated.
- **Urban planners, municipalities, and regional governments:** reading IGVUST-18, the strictly sub-municipal layer (UV-16), and all 7 dimensions side by side avoids applying identical prescriptions to opposite realities. It separates urban UVs strained by crime, external doubling-up, or school absenteeism from rural UVs facing primary-care distance, school travel, or drinking-water gaps. Where clusters cross administrative lines, the data back inter-municipal agreements, metropolitan coordination, and regional investment portfolios along functional corridors (echoing Duque, Anselin, and Rey 2012), far faster than statutory boundary changes.
- **Public and private investment with local relevance:** deciding where to site care centers, preschools, primary clinics, transit routes, digital infrastructure, or socially targeted private services and public-private partnerships improves substantially when anchored to UV-level needs rather than blunt communal averages. For example, a mid-ranked commune can contain one UV with high unpaid-caregiver density alongside another facing connectivity and health-access isolation.

<div class="fc-explorer-callout">
  <p><strong>Quick-start guide to put SIVUST to work today via BIDAT (in 15 minutes):</strong></p>
  <ul style="margin:0.45rem 0 0;padding-left:1.2rem;">
    <li><strong>Direct download (no coding required):</strong> open the official <a href="https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/bases-de-datos-noviembre-2026">November 2026 SIVUST dataset on BIDAT</a> for Excel and CSV tables at UV (6,862 valid units), commune (345 valid), and regional (16) scales, plus the official PDF variable dictionary. To map them in QGIS, join the UV key to open Neighborhood Unit boundaries from Chile's National Statistics Institute (INE) or the portal.</li>
    <li><strong>7D local diagnosis:</strong> filter a commune in the UV table and compare all 18 indicators and 57 quintile columns (remembering quintile 1 marks highest vulnerability) to separate income and work gaps from rural accessibility or urban safety and housing pressures.</li>
    <li><strong>Useful open-data joins:</strong> match UV and commune keys with Census 2024, MINEDUC enrollment, Chile's Care Map (Mapa de Cuidados), or SII property assessments to back public or private projects with fine-grained territorial evidence.</li>
  </ul>
</div>

All chart CSVs are downloadable directly from this post, and every calculation was verified with automated invariant and power tests plus independent R replication (discrepancy under 10⁻¹⁰ on index reconstruction and under 10⁻⁶ on Shorrocks, η², and cross-scale correlations).

The data is already available, time to explore: you can start with [Diego de Almagro](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/db2e9eb0-aa11-49cd-94a0-70ec2822aa3a/resource/a38aee24-5d97-444e-93a4-7cacbb7af2dd/download/03202_diego_de_almagro.pdf) ;)

## References

- Allik, Mirjam, Dandara de Oliveira Ramos, Marilyn Agranonik, Elzo Pereira Pinto, Maria Yury Ichihara, Maurício L. Barreto, Alastair H. Leyland, and Ruth Dundas. 2020. ["Developing a Small-Area Deprivation Measure for Brazil"](https://eprints.gla.ac.uk/215898/1/215898.pdf). Glasgow: University of Glasgow / CIDACS-Fiocruz (BrazDep / IBP). [DOI](https://doi.org/10.36399/gla.pubs.215898) · [Scholar](https://scholar.google.com/scholar_lookup?title=Developing+a+Small-Area+Deprivation+Measure+for+Brazil&doi=10.36399%2Fgla.pubs.215898)
- Assunção, Renato M., Marcos Corrêa Neves, Gilberto Câmara, and Corina da Costa Freitas. 2006. ["Efficient regionalization techniques for socio-economic geographical units using minimum spanning trees"](http://urlib.net/sid.inpe.br/ePrint@80/2006/08.02.19.20). *International Journal of Geographical Information Science* 20 (7): 797–811. [DOI](https://doi.org/10.1080/13658810600665111) · [Scholar](https://scholar.google.com/scholar_lookup?title=Efficient+regionalization+techniques+for+socio%E2%80%90economic+geographical+units+using+minimum+spanning+trees&doi=10.1080%2F13658810600665111)
- Aurenhammer, Franz. 1987. ["Power Diagrams: Properties, Algorithms and Applications"](https://doi.org/10.1137/0216006). *SIAM Journal on Computing* 16 (1): 78–96. [Scholar](https://scholar.google.com/scholar_lookup?title=Power+Diagrams%3A+Properties%2C+Algorithms+and+Applications&doi=10.1137%2F0216006)
- Australian Bureau of Statistics (ABS). 2023. [*Socio-Economic Indexes for Areas (SEIFA), Australia*](https://www.abs.gov.au/statistics/people/people-and-communities/socio-economic-indexes-areas-seifa-australia). Canberra: ABS.
- Benjamini, Yoav, and Yosef Hochberg. 1995. ["Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing"](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x). *Journal of the Royal Statistical Society Series B* 57 (1): 289–300. [Scholar](https://scholar.google.com/scholar_lookup?title=Controlling+the+False+Discovery+Rate%3A+A+Practical+and+Powerful+Approach+to+Multiple+Testing&doi=10.1111%2Fj.2517-6161.1995.tb02031.x)
- Berdegué, Julio A., Fernando Carriazo, Benjamín Jara, Félix Modrego, and Isidro Soloaga. 2015. ["Cities, Territories, and Inclusive Growth: Unraveling Urban–Rural Linkages in Chile, Colombia, and Mexico"](https://doi.org/10.1016/j.worlddev.2014.12.013). *World Development* 73: 56–71. [Scholar](https://scholar.google.com/scholar_lookup?title=Cities%2C+Territories%2C+and+Inclusive+Growth%3A+Unraveling+Urban%E2%80%93Rural+Linkages+in+Chile%2C+Colombia%2C+and+Mexico&doi=10.1016%2Fj.worlddev.2014.12.013)
- Blondel, Vincent D., Jean-Loup Guillaume, Renaud Lambiotte, and Etienne Lefebvre. 2008. ["Fast unfolding of communities in large networks"](https://pure.unamur.be/ws/files/1384844/fast.pdf). *Journal of Statistical Mechanics: Theory and Experiment* 2008 (10): P10008. [DOI](https://doi.org/10.1088/1742-5468/2008/10/p10008) · [Scholar](https://scholar.google.com/scholar_lookup?title=Fast+unfolding+of+communities+in+large+networks&doi=10.1088%2F1742-5468%2F2008%2F10%2Fp10008)
- Casado-Díaz, José Manuel, Lucas Martínez-Bernabéu, and Francisco Rowe. 2017. ["An evolutionary approach to the delimitation of labour market areas: an empirical application for Chile"](https://doi.org/10.1080/17421772.2017.1273541). *Spatial Economic Analysis* 12 (4): 379–403. [Scholar](https://scholar.google.com/scholar_lookup?title=An+evolutionary+approach+to+the+delimitation+of+labour+market+areas%3A+an+empirical+application+for+Chile&doi=10.1080%2F17421772.2017.1273541)
- Centers for Disease Control and Prevention (CDC) and Agency for Toxic Substances and Disease Registry (ATSDR). 2024. [*CDC/ATSDR Social Vulnerability Index (SVI)*](https://www.atsdr.cdc.gov/place-health/php/svi). Atlanta: U.S. Department of Health and Human Services.
- Duque, Juan C., Luc Anselin, and Sergio J. Rey. 2012. ["The Max-p-Regions Problem"](https://doi.org/10.1111/j.1467-9787.2011.00743.x). *Journal of Regional Science* 52 (3): 397–419. [Scholar](https://scholar.google.com/scholar_lookup?title=The+Max-p-Regions+Problem&doi=10.1111%2Fj.1467-9787.2011.00743.x)
- Flanagan, Barry E., Edward W. Gregory, Elaine J. Hallisey, Janet L. Heitgerd, and Brian Lewis. 2011. ["A Social Vulnerability Index for Disaster Management"](https://doi.org/10.2202/1547-7355.1792). *Journal of Homeland Security and Emergency Management* 8 (1): article 3. [Scholar](https://scholar.google.com/scholar_lookup?title=A+Social+Vulnerability+Index+for+Disaster+Management&doi=10.2202%2F1547-7355.1792)
- Fotheringham, A. Stewart, and David W. S. Wong. 1991. ["The Modifiable Areal Unit Problem in Multivariate Statistical Analysis"](https://doi.org/10.1068/a231025). *Environment and Planning A* 23 (7): 1025–1044. [Scholar](https://scholar.google.com/scholar_lookup?title=The+Modifiable+Areal+Unit+Problem+in+Multivariate+Statistical+Analysis&doi=10.1068%2Fa231025)
- Horner, Mark W., and Alan T. Murray. 2002. ["Excess Commuting and the Modifiable Areal Unit Problem"](https://doi.org/10.1080/00420980220099113). *Urban Studies* 39 (1): 131–139. [Scholar](https://scholar.google.com/scholar_lookup?title=Excess+Commuting+and+the+Modifiable+Areal+Unit+Problem&doi=10.1080%2F00420980220099113)
- Keele, Luke J., and Rocío Titiunik. 2015. ["Geographic Boundaries as Regression Discontinuities"](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2A59F3077F49AD2B908B531F6E458430/S1047198700011645a.pdf/div-class-title-geographic-boundaries-as-regression-discontinuities-div.pdf). *Political Analysis* 23 (1): 127–155. [DOI](https://doi.org/10.1093/pan/mpu014) · [Scholar](https://scholar.google.com/scholar_lookup?title=Geographic+Boundaries+as+Regression+Discontinuities&doi=10.1093%2Fpan%2Fmpu014)
- Kind, Amy J. H., and William R. Buckingham. 2018. ["Making Neighborhood-Disadvantage Metrics Accessible — The Neighborhood Atlas"](https://doi.org/10.1056/NEJMp1802313). *New England Journal of Medicine* 378 (26): 2456–2458. [Scholar](https://scholar.google.com/scholar_lookup?title=Making+Neighborhood-Disadvantage+Metrics+Accessible+%E2%80%94+The+Neighborhood+Atlas&doi=10.1056%2FNEJMp1802313)
- Ministry of Housing, Communities and Local Government (MHCLG). 2025. [*English Indices of Deprivation 2025*](https://www.gov.uk/government/statistics/english-indices-of-deprivation-2025). London: GOV.UK.
- Noble, Michael, Gemma Wright, George Smith, and Chris Dibben. 2006. ["Measuring Multiple Deprivation at the Small-Area Level"](https://doi.org/10.1068/a37168). *Environment and Planning A: Economy and Space* 38 (1): 169–185. [Scholar](https://scholar.google.com/scholar_lookup?title=Measuring+Multiple+Deprivation+at+the+Small-Area+Level&doi=10.1068%2Fa37168)
- Oates, Wallace E. 1999. ["An Essay on Fiscal Federalism"](https://doi.org/10.1257/jel.37.3.1120). *Journal of Economic Literature* 37 (3): 1120–1149. [Scholar](https://scholar.google.com/scholar_lookup?title=An+Essay+on+Fiscal+Federalism&doi=10.1257%2Fjel.37.3.1120)
- Okabe, Atsuyuki, Toshiaki Satoh, Takehiro Furuta, Atsuo Suzuki, and K. Okano. 2008. ["Generalized network Voronoi diagrams: Concepts, computational methods, and applications"](https://doi.org/10.1080/13658810701587891). *International Journal of Geographical Information Science* 22 (9): 965–994. [Scholar](https://scholar.google.com/scholar_lookup?title=Generalized+network+Voronoi+diagrams%3A+Concepts%2C+computational+methods%2C+and+applications&doi=10.1080%2F13658810701587891)
- Romano, Simone, Nguyen Xuan Vinh, James Bailey, and Karin Verspoor. 2016. ["Adjusting for Chance Clustering Comparison Measures"](https://www.jmlr.org/papers/v17/15-627.html). *Journal of Machine Learning Research* 17 (134): 1–32.
- Sabatini, Francisco, Gonzalo Cáceres, and Jorge Cerda. 2001. ["Segregación residencial en las principales ciudades chilenas: Tendencias de las tres últimas décadas y posibles cursos de acción"](https://doi.org/10.4067/S0250-71612001008200002). *EURE* 27 (82): 21–42. [Scholar](https://scholar.google.com/scholar_lookup?title=Segregaci%C3%B3n+residencial+en+las+principales+ciudades+chilenas%3A+Tendencias+de+las+tres+%C3%BAltimas+d%C3%A9cadas+y+posibles+cursos+de+acci%C3%B3n&doi=10.4067%2FS0250-71612001008200002)
- Shorrocks, Anthony F. 1982. ["Inequality Decomposition by Factor Components"](https://doi.org/10.2307/1912537). *Econometrica* 50 (1): 193–211. [Scholar](https://scholar.google.com/scholar_lookup?title=Inequality+Decomposition+by+Factor+Components&doi=10.2307%2F1912537)
- Subsecretaría de Evaluación Social, Ministry of Social Development and Family (Chile). 2026. [*SIVUST Official Datasets: November 2026 (and methodological documentation available via BIDAT)*](https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/bases-de-datos-noviembre-2026). Santiago: Government of Chile.
- Womble, William H. 1951. ["Differential Systematics"](https://doi.org/10.1126/science.114.2961.315). *Science* 114 (2961): 315–322. [Scholar](https://scholar.google.com/scholar_lookup?title=Differential+Systematics&doi=10.1126%2Fscience.114.2961.315)
- Wong, David W. S. 2009. ["The Modifiable Areal Unit Problem (MAUP)"](https://doi.org/10.4135/9780857020130.n7). In *The SAGE Handbook of Spatial Analysis*, edited by A. Stewart Fotheringham and Peter A. Rogerson, 105–123. London: SAGE. [Scholar](https://scholar.google.com/scholar_lookup?title=The+Modifiable+Areal+Unit+Problem+%28MAUP%29&doi=10.4135%2F9780857020130.n7)
- Xin, Shi-Qing, Bruno Lévy, Zhonggui Chen, Lei Chu, Yaohui Yu, Changhe Tu, and Wenping Wang. 2016. ["Centroidal Power Diagrams, Lloyd's Algorithm, and Applications to Optimal Location Problems"](https://arxiv.org/pdf/1409.2786). *SIAM Journal on Scientific Computing* 38 (2): A837–A864. [DOI](https://doi.org/10.1137/141000993) · [Scholar](https://scholar.google.com/scholar_lookup?title=Centroidal+Power+Diagrams%2C+Lloyd%27s+Algorithm%2C+and+Applications+to+Optimal+Location+Problems&doi=10.1137%2F141000993)

<script>
(function () {
  if (window.__fcGlossInit) return;
  window.__fcGlossInit = true;
  function closeAll(except) {
    document.querySelectorAll('.fc-gloss.is-open').forEach(function (el) {
      if (el !== except) {
        el.classList.remove('is-open');
        var btn = el.querySelector('.fc-term');
        if (btn) btn.setAttribute('aria-expanded', 'false');
      }
    });
  }
  document.addEventListener('click', function (ev) {
    var btn = ev.target.closest('.fc-term');
    if (btn) {
      var wrap = btn.closest('.fc-gloss');
      var willOpen = !wrap.classList.contains('is-open');
      closeAll(willOpen ? wrap : null);
      wrap.classList.toggle('is-open', willOpen);
      btn.setAttribute('aria-expanded', willOpen ? 'true' : 'false');
      return;
    }
    if (!ev.target.closest('.fc-bubble')) {
      closeAll(null);
    }
  });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape') closeAll(null);
  });
})();
</script>
<script defer src="{{ '/assets/js/fronteras-charts-loader.js' | relative_url }}?v={{ site.time | date: '%s' }}"></script>
