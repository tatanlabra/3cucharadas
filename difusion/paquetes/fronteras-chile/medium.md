---
canonical_url: https://3cucharadas.cl/en/fronteras-chile/?utm_source=medium&utm_medium=syndication&utm_campaign=fronteras-chile
publication_target: Towards Data Science / Urban Data & Policy (import with canonical URL set)
status: propuesta_local
---

# Crossing One Street Jumps 5,481 Ranks: What Happens When You Erase Chile's Administrative Map

*Originally published on [3 Cucharadas](https://3cucharadas.cl/en/fronteras-chile/?utm_source=medium&utm_medium=syndication&utm_campaign=fronteras-chile), where each technical investigation is served in three short empirical chapters.*

Walk 0.85 kilometers across a single municipal line in southern Santiago—from Neighborhood Unit 131105551 in La Florida to Neighborhood Unit 131125582 in La Pintana—and Chile's official social vulnerability score leaps by 13.6 points on a 0–100 scale. That short walk moves you 5,481 places in the national ranking, from the least vulnerable fifth of the country straight into the most vulnerable fifth.

Further north, crossing 2.36 kilometers between La Serena and Coquimbo triggers a 10.2-point jump (4,680 ranking spots).

It is tempting to look at maps like those and conclude that municipal boundaries cleanly sort rich and poor territories. When Chile's Ministry of Social Development and Family published all 19 monthly series of its Socioterritorial Vulnerability Indicator System (SIVUST, November 2026 cut) across 6,862 Neighborhood Units via BIDAT on December 10, 2026, I tested whether that intuition holds nationwide.

The short answer is more subtle—and far more useful for policy teams—than either "borders are everything" or "borders are arbitrary."

## The Hidden Mechanics Inside Composite Vulnerability Indices

Most countries release small-area deprivation indices only every four to six years (England's Indices of Deprivation, Australia's SEIFA, or five-year rolling US ADI/SVI estimates). Chile's SIVUST is unusual because it publishes 18 open indicators across 7 dimensions every month, built on the Social Registry of Households (RSH, a self-enrolled administrative registry covering 16,126,873 residents in Neighborhood Units, roughly 87% of the 2024 Census).

Opening all 18 ingredients immediately reveals a structural quirk documented in the official methodology: two indicators—municipal reliance on Chile's fiscal equalization fund (FCM, 9.0% nominal weight) and premature mortality (YPLL, 4.6% nominal weight)—are measured only at the municipal level and copied identically onto every neighborhood inside each commune.

When you decompose index variance using Shorrocks' exact method across all 6,862 neighborhoods, those two municipal-level inputs carry 13.6% of nominal weight yet drive 28.7% of total index variance.

What happens across all 18,717 pairs of contiguous neighborhoods nationwide once we control for distance, urbanicity, log RSH population, and macrozone?

- On the full 18-indicator score (IGVUST-18), crossing a municipal border adds 0.74 points (95% CI [0.50, 0.97]).
- Remove FCM and YPLL to isolate the 16 truly sub-municipal indicators (UV-16), and that scalar border jump collapses by 82.7% to 0.13 points (95% CI [-0.07, 0.32], p = 0.195).
- Look across all 16 indicators simultaneously without letting opposite signs cancel out, however, and crossing a municipal border still adds a statistically robust +0.64 points (p < 0.0001).

In other words, municipal averages neither fabricate borders from thin air nor capture the whole map. Using multivariate Wombling to flag the steepest 10% of neighbor-to-neighbor cliffs nationwide, municipal borders concentrate sharp breaks well above their 20.0% share of all contiguous edges (2.62x expected in 18D; 1.86x in UV-16). Yet in raw counts, 62.7% of the steepest sub-municipal breaks happen *inside* the same commune.

## What Survives When You Erase Communes and Regions

To measure how well Chile's 345 active communes and 16 regions organize territorial vulnerability, I put them head-to-head against blind geometric Voronoi partitions, 100 size-matched random contiguous maps, and in-sample spatial clustering benchmarks (SKATER, spatial Ward, and Louvain).

Three findings stand out:

1. **Municipalities beat chance, but most sub-municipal inequality lives inside them.** Removing FCM and YPLL drops municipal variance explained from 67.8% to 41.8%. That still outperforms all 100 size-matched random maps (95th-percentile null: 32.3%). A blind population-balanced Laguerre-Voronoi map beats communes on variance explained (46.2%, population CV 0.25), but pays a heavy operational price: 36.7% of its cells break into disconnected fragments (compared with 95.4% connected communes).
2. **Regions barely outperform random contiguous cuts on the composite index.** Across Chile's 16 regions, scalar variance explained lands at the 55th percentile in UV-16 (50th in IGVUST-18) against 100 size-matched random blocks. Even on 16-dimension multivariate cohesion (20.5%), removing the size constraint drops regions back below the 95th percentile (83rd in 16D, 59th in 18D).
3. **The magnifying glass alters the index itself.** Re-estimating SIVUST's 1-factor model on municipal averages shifts factor weights by 27.0 cumulative points—and by 35.0 points on 140 50-kilometer hexagons. Clustering by all 18 indicators (SKATER-18D) rather than the single composite score reassigns 48.3% of residents to different zones.

Returning to La Florida–La Pintana and La Serena–Coquimbo shows why nuance matters: in both places, over 80% to 90% of the jump survives after stripping out FCM and YPLL (+10.8 and +9.3 points in UV-16), and every alternative algorithm (SKATER-18D, SKATER-UV16, and Laguerre-Voronoi) places a cut right on the statutory border. Those cliffs are real urban fractures—just not the only cliffs on the map.

## Why Redrawing Borders Is the Wrong Takeaway

Everything here is strictly descriptive: it neither estimates causal effects of municipal boundaries nor argues for statutory redistricting. Fiscal-federalism research warns that sorting homogeneous neighborhoods into separate municipalities can deepen fiscal gaps unless intergovernmental transfers change alongside them.

And because SIVUST rests on a self-enrolled administrative registry (with 975,844 RSH residents unassigned to a Neighborhood Unit and upper-income households underrepresented relative to universal censuses), it complements rather than replaces census benchmarks.

The real opportunity is much faster than changing borders by law: using all 7 dimensions at the Neighborhood Unit level every month to evaluate social programs, design inter-municipal corridors, and site clinics, care centers, preschools, and local investments where specific deprivations actually cluster.

*Interactive permeability charts, QGIS multi-lens maps, and all downloadable CSV tables are available in the canonical post on [3 Cucharadas](https://3cucharadas.cl/en/fronteras-chile/?utm_source=medium&utm_medium=syndication&utm_campaign=fronteras-chile).*
