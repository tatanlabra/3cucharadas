# Chile Lost 74,816 School Students in a Single Year. Why Sharing Ground-Floor Space Beats Closing Schools.

> **Medium import note:** Set canonical URL to `https://3cucharadas.cl/en/datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/` in Medium Advanced Settings (or import from that URL). Publish in English only.

Every aging society eventually confronts the same quiet architectural paradox: neighborhood schools lose pupils decade after decade while families struggle to find daytime care for older parents and toddlers on the very same block.

In Japan, where the Ministry of Education (MEXT) counted 8,850 public school closures between fiscal years 2004 and 2023, 7,612 buildings remain standing. Even with a national reuse portal (*Minna no Haikō*), **1,503 buildings (19.7%) still sit with no defined use**, while 5,661 (74.4%) found educational, community, social, or private uses. South Korea, facing more than 4,000 closures, responded by embedding community and care facilities *inside active schools* before enrollment collapses — the **School Complex Facilities** model.

In Chile, that demographic squeeze is no longer a distant forecast. Between 2025 and 2026, national enrollment fell from 3,541,840 to 3,467,024 — **74,816 fewer students in twelve months**. Across the 295 municipalities with published age tables in the 2024 Census (99.2% of the country), there are already **88 people aged 65 or older for every 100 children and teenagers aged 6 to 17**.

Over the past year I analyzed twelve years of Ministry of Education records (2015–2026), real road networks, and Chile's official Care Map to answer a practical question: *before any poorly planned school closure happens, which public schools are losing scale persistently, and where does shared community use make more sense than relocation?*

## First trap: punishing schools that hired better support teams

If you only look at falling student-teacher ratios, you will flag the wrong schools. A drop from 22 to 15 students per teacher can mean an emptying building — or it can mean a principal hired special-education specialists through Chile's School Integration Program (PIE) and equity subsidies (SEP).

To avoid mistaking educational investment for decline, I built a composite screening index (IVCO) across 3,342 eligible regular public schools and added a strict anti-false-positive rule (**AFP-01**): a lower student-teacher ratio only counts toward contraction if the school lost at least 15% of its students *and* did not expand teaching hours. That single guard turned off the teacher-ratio alert in **839 public schools** — clearing 768 completely, keeping 60 in early watch, and leaving only 11 critical on other hard signals.

Once staffing reinforcement is filtered out, **331 public schools (9.9% of eligible sites, representing 62,789 historical "proxy slots")** show severe, sustained contraction. Yet that national share masks a stark geographic split: **Tarapacá in the Far North has 0% critical public schools**, whereas **Biobío reaches 19.4%** and **Los Lagos 15.8%**. Together, Metropolitan, Biobío, Los Lagos, and Valparaíso concentrate **73% of all public proxy slots**.

## Second trap: straight-line maps hide rural isolation

Drawing circles on a map makes school consolidation look deceptively easy. When I routed 154 regionally balanced priority schools across real streets and highways using Valhalla and OpenStreetMap (median road circuity **1.39×**, 90th percentile **1.87×**), **22 schools (14.3%) changed classification** — including rural schools whose actual drive to a neighbor jumped from under 5 km straight-line to over 6 km by road.

With real road distances and free-seat capacity constraints in place, **shared use without closing is the most frequent pathway (67 of 154 schools, 22,523 proxy slots)**. Another 25 are rural-protected schools with no free alternative within 5 km by road or located on islands. Even among the 55 schools that do have a nearby receiving school (26 relocation candidates and 29 repurposing candidates), requiring a strictly *public* receiver (rather than a free private voucher school) and excluding sites with after-school child care, high PIE shares (≥ 40%), or fixed staffing narrows the list to **17 schools** — only **5** in the repurposing group.

## Where care gaps actually sit — and why Chile's new 2026 Care Law matters

Matching the 154 schools against Chile's official Care Map (729 long-term residential homes or ELEAM, 127 daytime senior centers or CEDIAM, and 34 community care centers or CCCP in the pipeline) reveals a striking overlap: **72 schools (46.8%) lack nearby daytime care coverage** (43 inside Chile Cuida's 140 priority municipalities and 29 outside). Among the 25 rural-protected schools, **all 25 sit more than 5 km from a daytime senior center** and **21 (84.0%) are in municipalities with no residential care home at all**. At the same time, **16 of the 154 schools already host the 4 to 7 after-school care program** — proving that moving students carelessly could disrupt existing family support.

In February 2026, Chile enacted **Law 21,805**, creating the National Care System (**SNAC**) with an Interministerial Committee where the Ministry of Education holds a formal seat. Putting that institutional bridge to work does not mean turning two-story schools into 24/7 nursing homes overnight — a costly move constrained by Chile's **Ministry of Health Decree 20/2021** (in force since October 2025, replacing Decree 14/2010), strict elevator and evacuation rules, and accessibility Law 20,422.

Instead, the data points to a three-step sequence:

1. **Audit the 92 already-exited schools first** (63 provisional exits in 2026 and 29 closures in 2025) to verify ownership and actual vacancy without moving a single active student.
2. **Favor ground-floor shared use with separated entrances** (community care centers, daytime senior clubs, early-childhood nurseries, or after-school programs) inside active buildings, borrowing South Korea's preventative logic.
3. **Clarify public-asset rules before construction**, because 47.9% of Chile's active public schools already sit under regional Local Public Education Services (**SLEP**, Law 21,040), alongside child-safeguarding standards and ILO Convention 169 indigenous consultation duties.

## What administrative data cannot decide — and whether 2024–2027 investment already closed the gap

This analysis is strictly descriptive: it does not estimate causal effects and never recommends closing a school. Historical "proxy slots" measure missing enrollment relative to a school's peak, not physical square meters or seismic readiness. Because Chile's official Care Map WFS remains frozen at 2023–2024, I crossed all 80 municipalities against the Ministry of Social Development's Integrated Project Bank (BIP, 59,216 rows for 2024–2027 as of Nov. 30, 2026; 158 approved or funded initiatives in 54 municipalities). For older adults, BIP does not close the gap: 0 new ELEAM builds appear in the 36 no-ELEAM municipalities (only 2 replacements) and just 1 funded CEDIAM in the 37 no-CEDIAM municipalities. For early childhood, however, BIP includes 131 nursery and kindergarten projects across 46 municipalities (52 new-capacity builds across 33), making pipeline verification essential before proposing school-based nurseries. Outside BIP, home-based PRLAC expanded from 215 continuing municipalities (2025) to 309 projected in 2026 (Resolution 2/2026) and community care centers (CCCP) exceeded 76 inaugurated sites toward 100, though still without an open 2026 georeferenced dataset. Open data can tell public agencies where to send engineers and community facilitators first; the decision itself still belongs on the ground.

*Adapted from [Part V of my empirical series on school closures and territorial planning in Chile](https://3cucharadas.cl/en/datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/?utm_source=medium&utm_medium=syndication&utm_campaign=tesis_post5) at 3 Cucharadas (a blog structured in three progressive "spoonfuls" of evidence). Explore all 154 schools, care layers, and open CSVs in the [interactive territorial viewer](https://3cucharadas.cl/vaciamiento_escolar_cuidados/?lang=en).*
