# Reddit · r/dataisbeautiful (`[OC]`)

> **BLOQUEO OBLIGATORIO ANTES DE ABRIR EL FORMULARIO (`publicacion-externa`):**
> No se han leído aún las reglas vigentes de `https://old.reddit.com/r/dataisbeautiful/about/rules` desde el navegador del autor. Antes de ejecutar `python3 scripts/reddit_prefill_urls.py fronteras-chile --open`, abrir esa URL, revisar las reglas vigentes (autopromoción, enlaces a blog propio, días permitidos para política/datos sociales, formato `[OC]`, requisitos de fuente y herramientas) y pegarlas en `QA.md`.

## Título propuesto
`[OC] Crossing one municipal border in Chile jumps 5,481 national vulnerability ranks: two street-level neighborhood cliffs across 6,862 official small areas (SIVUST 2026)`

## Imagen a adjuntar
`media/fig5-quiebres-uv-en.png` (versión EN clara en alta resolución de la Figura 5: La Florida vs. La Pintana y La Serena vs. Coquimbo).

## Primer comentario obligatorio (fuente, herramientas y límites)
**Data source:** Official November 2026 release of Chile's Socioterritorial Vulnerability Indicator System (SIVUST, published December 10, 2026 by the Ministry of Social Development and Family via BIDAT: https://bid-ckan.ministeriodesarrollosocial.gob.cl/dataset/bases-de-datos-noviembre-2026). Covers 6,862 valid Neighborhood Units (16,126,873 residents enrolled in the Social Registry of Households, RSH, roughly 87% of the 2024 Census).

**Selection rule (non-cherry-picked):** Across all 18,717 contiguous Neighborhood Unit pairs nationwide, I filtered urban cross-commune pairs with at least 1,500 RSH residents per side and centroids within 3.5 km, and selected the largest IGVUST-18 jump inside Greater Santiago (La Florida UV 131105551 vs. La Pintana UV 131125582, 0.85 km apart, +13.6 pts IGVUST-18 / +10.8 pts UV-16) and the largest outside the Metropolitan Region (La Serena UV 4101535 vs. Coquimbo UV 4102449, 2.36 km apart, +10.2 pts IGVUST-18 / +9.3 pts UV-16).

**Tools:** Python (`geopandas`, `shapely`, `scipy`, `matplotlib`), QGIS 4.4, and independent R replication (`sf`, `arrow`).

**Important caveat:** Strictly descriptive analysis (not causal). While municipal borders concentrate extreme breaks above their 20.0% base rate (2.62x in 18D, 1.86x in UV-16), 62.7% of top sub-municipal breaks nationwide actually occur *inside* the same municipality.

Full interactive charts, QGIS comparisons, and open CSVs: https://3cucharadas.cl/en/fronteras-chile/?utm_source=reddit&utm_medium=community&utm_campaign=fronteras-chile
