# Hacker News — envío normal opcional (NO Show HN; política publicacion-externa)
# Estado: propuesta local opcional (destinos_excluidos_por_autor incluye show_hn).

TITULO PROPUESTO (envío normal, neutro):
Screening declining public schools against daytime care gaps in Chile (2015–2026)

URL:
https://3cucharadas.cl/en/datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/?utm_source=hackernews&utm_medium=community&utm_campaign=tesis_post5

COMENTARIO DE CONTEXTO DEL AUTOR (si decide enviarlo):
I built a descriptive screening workflow combining 12 years of Chilean Ministry of Education enrollment records (2015–2026), Valhalla road-network routing over OpenStreetMap, 2024 Census age ratios, and Chile's official Care Map across 3,342 eligible public schools.

Two methodological details proved decisive:
1. Raw student-teacher ratios penalize schools that expanded special-education inclusion teams (PIE/SEP). Adding a simple guard (AFP-01: teacher signal only scores if enrollment fell >= 15% without staffing growth) turned off the alert in 839 public schools.
2. Switching from straight-line distance to real road routing (median circuity 1.39x, p90 1.87x) reclassified 22 of 154 shortlisted schools (14.3%), especially isolated rural schools.

The main substantive takeaway is that ground-floor shared use without closing (67 of 154 schools) is more frequent than relocation or repurposing, and 72 sites (46.8%) lack nearby daytime senior care coverage. All CSVs and a zero-CDN MapLibre viewer are open on the site. Strictly descriptive screening — not causal inference and never a closure rule.

NOTAS PRIVADAS — RESPUESTAS A 3 OBJECIONES TÉCNICAS PROBABLES (NO PUBLICAR TAL CUAL):
1. "Proxy slots are not empty classrooms or floor area." -> Agreed and stated up front: MINEDUC publishes enrollment and courses, not floor plans or square meters. Proxy slots only flag where on-site architectural audits should start.
2. "Why not convert closed schools straight into 24/7 nursing homes (ELEAM)?" -> Multi-story school retrofits face strict elevator, fire evacuation, and accessibility rules under Ministry of Health Decree 20/2021 (in force since October 2025, repealing Decree 14/2010), OGUC Decree 50, and Law 20,422. Auditing the 92 recent 2025–2026 exits and prioritizing ground-floor daytime/shared uses (CCCP, CEDIAM, JUNJI, 4 to 7) is far less disruptive.
3. "What about private vs public ELEAMs and straight-line care distances?" -> Declared in limits: the 2023–2024 Care Map mixes private and public ELEAMs (making "municipality without ELEAM" a conservative lower bound), omits the 2025 expansion of PRLAC to 215 municipalities, and care distances are straight-line rather than road-routed.
