# Borrador outreach — `data-science-weekly-fronteras-chile`

- **ID:** `20261214-3cucharadas-data-science-weekly`
- **Estado:** `sent`
- **De:** `Cristian Labra <tatanlabra@gmail.com>`
- **Para:** `team@datascienceweekly.org`
- **Asunto:** Article suggestion: Borders, MAUP and Shorrocks variance on Chile's 6,862 Neighborhood Units
- **Adjuntos:** (ninguno)
- **Actualizado:** `2026-12-15T02:13:48Z`

---

Hello Hannah and Sebastian,

I would like to suggest a data-science article for an upcoming issue of Data Science Weekly:

"Borders in 3 Spoonfuls: What Does Chile Look Like Without Communes and Regions?"
https://3cucharadas.cl/en/fronteras-chile/

Why it may interest Data Science Weekly readers:
On December 10, 2026, Chile's Ministry of Social Development and Family released a rich open small-area dataset (SIVUST, November 2026 release) on its official public data portal BIDAT:
https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/bases-de-datos-noviembre-2026

It covers 19 official vulnerability series across 6,862 Neighborhood Units (~16.1M registered residents). Using those primary files, the article tests how closely Chile's municipal and regional boundaries actually align with underlying socioeconomic clusters:

- Exact Shorrocks variance decomposition shows that two indicators measured at the commune level account for 28.7% of total composite index variance — more than double their nominal weight — injecting artificial jumps along municipal borders.
- Removing those commune-level components and stratifying by population size reveals how within-municipality heterogeneity compares against cross-border jumps.
- Comparing current administrative borders (DPA) against population-weighted Voronoi lenses and spatial regionalization benchmarks (SKATER, Ward, Louvain) highlights concrete MAUP scale and zoning effects.

The post is an independent, non-commercial technical piece (no product pitch) with documented methods, custom maps, and downloadable figure data. It is part of an ongoing open-data series from Chile at https://3cucharadas.cl/en/ (Python feed: https://3cucharadas.cl/feed-python.xml) — including an open interactive map comparing Chile's 2024 Census housing stock against gaps in the SII fiscal property cadastre (https://3cucharadas.cl/catastro_sii_brecha/, Spanish UI).

Thanks for curating Data Science Weekly every week.

Best regards,
Cristián Labra
https://3cucharadas.cl/
