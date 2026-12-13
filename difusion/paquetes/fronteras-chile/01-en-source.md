# Erasing Municipal and Regional Borders in Chile: What 19 Monthly Small-Area Vulnerability Indicators Reveal

*English source transcreation for international readers. Canonical English post: `https://3cucharadas.cl/en/fronteras-chile/`.*

Every territorial policy map relies on an invisible assumption: that administrative boundaries—municipalities, counties, regions—group similar neighborhoods together. Spatial scientists have long warned about the Modifiable Areal Unit Problem (MAUP), where averages, rankings, and correlations shift simply by redrawing borders or changing spatial scale.

On December 10, 2026, Chile's Ministry of Social Development and Family (MDSF) created a rare empirical laboratory to test that assumption. Through the open government portal BIDAT, it released all 19 official series of the Socioterritorial Vulnerability Indicator System (SIVUST, November 2026 cut): 18 indicators across 7 dimensions plus the composite Global Index of Socioterritorial Vulnerability (IGVUST, scaled 0 to 100) and 57 quintile columns across 6,862 Neighborhood Units (UVs, Chile's official sub-municipal subdivisions) covering 16,126,873 residents enrolled in the Social Registry of Households (RSH, a self-enrolled administrative registry covering roughly 87% of the 2024 Census in UVs).

Unlike flagship small-area indices such as England's Indices of Deprivation (updated every 4 to 6 years), US ADI/SVI (5-year rolling ACS estimates), or Australia's SEIFA (every 5 years with the census), Chile's SIVUST delivers monthly open releases in CSV and Excel.

## 1. Two Commune-Level Variables Drive 28.7% of Headline Variance

By documented design, two of the 18 indicators are measured at the commune (municipality) level and assigned identically to every neighborhood inside each commune: dependence on the Municipal Common Fund (FCM, 9.0% nominal weight) and Years of Potential Life Lost (YPLL, 4.6% nominal weight). Because they never vary inside a municipality, 100% of their variation occurs at municipal borders.

Using exact Shorrocks variance decomposition across all 6,862 valid UVs, FCM and YPLL account for 20.3% of the mean score and 28.7% of total IGVUST variance—more than twice their 13.6% nominal weight. Modeling absolute score contrasts across all 18,717 contiguous UV pairs nationwide (controlling for centroid distance, urbanicity gap, log RSH population, and macrozone):

- Crossing a communal border adds 0.74 points (95% CI [0.50, 0.97]) on the full 18-indicator score (IGVUST-18).
- Isolating the 16 UV-native indicators (IGVUST-UV16) cuts that scalar border jump by 82.7% to 0.13 points (95% CI [-0.07, 0.32], p = 0.195).
- Yet the multivariate jump across those same 16 indicators remains real at +0.64 points (95% CI [0.37, 0.92], p < 0.0001), with 12 of 16 UV-native indicators significant after Benjamini-Hochberg adjustment (q < 0.05).

Under multivariate Wombling (top 10% steepest neighbor breaks), municipal borders concentrate extreme cliffs well above their 20.0% base rate (2.62x expected in 18D and 1.86x in UV-16). At the same time, 47.5% of 18D breaks and 62.7% of UV-16 breaks occur inside the same commune—gaps invisible to municipal averages.

## 2. Benchmarking Borders Against Blind Geometry, Random Maps, and Spatial Clustering

Comparing Chile's 345 active communes and 16 regions against five blind Voronoi partitions, 100 size-matched random contiguous maps, and in-sample spatial regionalization benchmarks (SKATER, spatial Ward, Louvain) highlights three patterns:

1. **Communes beat chance, but lose their margin without FCM and YPLL:** municipal variance explained drops 26.0 points from 67.8% (IGVUST-18) to 41.8% (UV-16), still beating all 100 size-matched random maps (95th-percentile null 32.3%). Blind population-balanced Laguerre-Voronoi reaches 46.2% (population CV 0.25) at the cost of disconnecting 36.7% of its zones (63.3% connected vs. 95.4% for communes).
2. **Chile's 16 regions perform no better than random blocks on the scalar score:** official regions sit at the 55th percentile in UV-16 (50th in IGVUST-18) against 100 size-matched random contiguous blocks. On 16D cohesion (20.5%) they beat size-matched nulls, yet unconstrained nulls again place them below the 95th percentile (83rd in 16D, 59th in 18D).
3. **Scale shifts factor weights:** re-estimating SIVUST's 1-factor EFA on communal averages shifts weights by 27.0 cumulative points, and by 35.0 points on 140 50-kilometer hexagons.

## 3. Street-Level Cliffs: Two Objective Cross-Commune Examples

Applying a single national rule across all urban cross-commune UV pairs (at least 1,500 RSH residents per side, centroids within 3.5 km) extracts the sharpest IGVUST-18 breaks inside Greater Santiago and outside the Metropolitan Region:

- **La Florida vs. La Pintana (Greater Santiago, 0.85 km apart):** crossing the municipal border raises IGVUST-18 by +13.6 points (24.9 to 38.5; jumping 5,481 national spots from Q5 to Q1) and UV-16 by +10.8 points (23.4 to 34.2), led by Safety (+76.6), Income (+21.4, with +38.8 in FCM and +6.5 in RSH socioeconomic rating), Work (+8.9), Health (+7.0), and overcrowding (+13.7).
- **La Serena vs. Coquimbo (outside RM, 2.36 km apart):** IGVUST-18 jumps +10.2 points (24.8 to 34.9; 4,680 spots) and UV-16 jumps +9.3 points (24.5 to 33.8)—over 90% persists without FCM or YPLL.

In both cases, SKATER-18D, SKATER-UV16, and Laguerre-Voronoi draw a boundary along the exact same municipal line.

## 4. Descriptive Limits and Practical Payoff

All findings are strictly descriptive: they do not estimate causal effects of municipal boundaries and do not propose statutory redistricting (which fiscal-federalism theory warns could worsen fiscal disparities without equalizing transfers). Moreover, SIVUST relies on the self-enrolled RSH rather than a universal census, and 975,844 RSH residents lack UV assignment.

The practical payoff lies in putting all 7 dimensions per Neighborhood Unit to work across quasi-experimental policy evaluation, spatial accessibility analysis, inter-municipal governance along functional corridors, and locally targeted public and private investment.

Full interactive charts, QGIS maps, and downloadable CSVs are published on 3 Cucharadas:
https://3cucharadas.cl/en/fronteras-chile/
