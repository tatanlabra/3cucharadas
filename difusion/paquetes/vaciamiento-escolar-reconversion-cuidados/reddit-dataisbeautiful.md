# Reddit · r/dataisbeautiful (`[OC]`) y r/publicpolicy

> **BLOQUEO OBLIGATORIO ANTES DE ABRIR EL FORMULARIO (`publicacion-externa`):**
> No se han leído todavía las reglas vigentes de `https://old.reddit.com/r/dataisbeautiful/about/rules` ni de `https://old.reddit.com/r/publicpolicy/about/rules` en el navegador del autor. Antes de abrir cualquier formulario prellenado (`python3 scripts/reddit_prefill_urls.py vaciamiento-escolar-reconversion-cuidados --open`), abrir la URL de reglas del subreddit elegido, copiar las reglas vigentes en `QA.md` y contrastar autopromoción, días permitidos para temas sociales/políticos, formato `[OC]`, enlaces a blog propio y requisitos de fuentes/herramientas. **Sin reglas leídas no se abre el formulario, y nunca publicar en dos subreddits el mismo día.**

## Título propuesto (`r/dataisbeautiful`)
`[OC] Chile lost 74,816 school students in 2026: north-south regional gradient of critical public school decline (0% in Tarapacá vs. 19.4% in Biobío) and daytime care gaps across 154 road-routed schools`

## Imagen sugerida a adjuntar
- Opción A (gradiente regional claro EN): `media/fig1-regional-hollowing-en-light-desktop.png`
- Opción B (cruce con Mapa de Cuidados EN): `media/fig4-care-supply-gap-en-light-desktop.png`

## Primer comentario obligatorio (fuentes, herramientas y límites)
**Data sources:**
- Ministry of Education of Chile (MINEDUC) administrative enrollment and teacher staffing records, 2015–2026, plus 2025 School Admission System (SAE) and 2025 Early Childhood records (3,342 eligible regular public schools and 2,917 voucher-subsidized private schools).
- National Statistics Institute (INE) 2024 Census age breakdowns (295 municipalities with published age tables; 99.2% of population; 51 small municipalities under confidentiality) and CASEN 2024 dependency rates (17.4% regional median among ages 65+).
- Official Care Map (*Mapa de Cuidados*, IDE Chile / Ministry of National Assets, 2023–2024 snapshot: 729 ELEAM long-term homes, 127 CEDIAM daytime senior centers, 34 CCCP community care centers in the pipeline).
- Road-network distances computed with Valhalla over OpenStreetMap (median road circuity 1.39x; 22 of 154 schools reclassified relative to straight-line buffers).

**Tools:** Python (`pandas`, `numpy`, `matplotlib`) for screening, sensitivity checks (Jaccard 0.701–0.741), and static SVG/PNG charts; Valhalla/OpenStreetMap for road routing; TypeScript + MapLibre GL JS (zero-CDN local bundle) for the standalone interactive explorer.

**Important caveats:** Strictly descriptive screening to prioritize on-site technical inspections — it does not estimate causal effects and never recommends closing a school. "Proxy slots" count missing students relative to historical Top-3 peaks rather than physical classrooms or square meters. The 2023–2024 Care Map mixes private and public ELEAMs and predates the 2025 expansion of PRLAC to 215 municipalities; care distances are straight-line.

Full English article, open CSVs, and interactive map explorer:
https://3cucharadas.cl/en/datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/?utm_source=reddit&utm_medium=community&utm_campaign=tesis_post5
