import * as maplibregl from "maplibre-gl";
import "maplibre-gl/dist/maplibre-gl.css";
import maplibreWorkerUrl from "maplibre-gl/dist/maplibre-gl-worker.mjs?worker&url";
import { PMTiles, Protocol } from "pmtiles";
import { resolveAssetTemplate, resolveOrdinaryAsset } from "../thesis_post2_map/url_helpers";
import {
  CARE_GAP_TIERS,
  buildCarePointsGeoJSON,
  buildReceiverArcsGeoJSON,
  buildSchoolsGeoJSON,
  buildSelectedReceiverGeoJSON,
  filterSchools,
  isDayCareDesert,
  isPublicReceiver,
  isS5NoSafeguard,
  isTransferRoute,
  routeCode,
  schoolsToCsv,
  sortSchools,
  sumProxySeatsRounded,
  translateCccpStatus,
  translateDepe,
  translateGapTier,
  translateRegion,
  type FilterState,
  type PresetKey,
  type SchoolRow,
  type SortDir,
  type SortKey,
  type ViewerData
} from "./filter";
import "./styles.scss";

maplibregl.setWorkerUrl(maplibreWorkerUrl);

type Manifest = {
  tiles_base: string;
  basemap: { available: boolean; url: string; style_url: string; attribution: string };
};

type SelectorFeature = {
  code: string;
  comuna: string;
  region: string;
  d: string;
};

type SelectorPayload = {
  viewBox: string;
  source: string;
  features: SelectorFeature[];
};

const protocol = new Protocol();
maplibregl.addProtocol("pmtiles", protocol.tile);

const CHILE_CONTINENTAL_BOUNDS: [[number, number], [number, number]] = [
  [-75.6, -55.8],
  [-66.4, -17.5]
];

const TARAPACA_BOUNDS: [[number, number], [number, number]] = [
  [-70.35, -21.65],
  [-68.4, -18.95]
];

const REGIONAL_CAPITALS: Array<{ name: string; lon: number; lat: number; reg: number; minZoom: number }> = [
  { name: "Arica", lon: -70.312, lat: -18.478, reg: 15, minZoom: 0 },
  { name: "Iquique", lon: -70.143, lat: -20.231, reg: 1, minZoom: 5.5 },
  { name: "Antofagasta", lon: -70.398, lat: -23.651, reg: 2, minZoom: 0 },
  { name: "Copiapó", lon: -70.332, lat: -27.367, reg: 3, minZoom: 5.5 },
  { name: "La Serena", lon: -71.252, lat: -29.903, reg: 4, minZoom: 0 },
  { name: "Valparaíso", lon: -71.613, lat: -33.047, reg: 5, minZoom: 5.5 },
  { name: "Santiago", lon: -70.669, lat: -33.449, reg: 13, minZoom: 0 },
  { name: "Rancagua", lon: -70.744, lat: -34.17, reg: 6, minZoom: 6.2 },
  { name: "Talca", lon: -71.655, lat: -35.426, reg: 7, minZoom: 5.8 },
  { name: "Chillán", lon: -72.103, lat: -36.607, reg: 16, minZoom: 6.2 },
  { name: "Concepción", lon: -73.044, lat: -36.827, reg: 8, minZoom: 0 },
  { name: "Temuco", lon: -72.59, lat: -38.736, reg: 9, minZoom: 5.5 },
  { name: "Valdivia", lon: -73.246, lat: -39.814, reg: 14, minZoom: 5.8 },
  { name: "Puerto Montt", lon: -72.942, lat: -41.469, reg: 10, minZoom: 0 },
  { name: "Coyhaique", lon: -72.066, lat: -45.571, reg: 11, minZoom: 5.0 },
  { name: "Punta Arenas", lon: -70.917, lat: -53.164, reg: 12, minZoom: 0 }
];

const REGIONS_ORDER: Array<[number, string, string]> = [
  [15, "Arica y Parinacota", "Arica & Parinacota"],
  [1, "Tarapacá", "Tarapacá"],
  [2, "Antofagasta", "Antofagasta"],
  [3, "Atacama", "Atacama"],
  [4, "Coquimbo", "Coquimbo"],
  [5, "Valparaíso", "Valparaíso"],
  [13, "Metropolitana", "Metropolitan"],
  [6, "O'Higgins", "O'Higgins"],
  [7, "Maule", "Maule"],
  [16, "Ñuble", "Ñuble"],
  [8, "Biobío", "Biobío"],
  [9, "La Araucanía", "La Araucanía"],
  [14, "Los Ríos", "Los Ríos"],
  [10, "Los Lagos", "Los Lagos"],
  [11, "Aysén", "Aysén"],
  [12, "Magallanes", "Magallanes"]
];

const ROUTE_COLORS_LIGHT: Record<string, string> = {
  r2: "#15803d",
  r3: "#dc2626",
  r1: "#1d4ed8",
  rural: "#b45309",
  eval: "#475569"
};

const ROUTE_COLORS_DARK: Record<string, string> = {
  r2: "#9ece6a",
  r3: "#ff6b8b",
  r1: "#6ea8fe",
  rural: "#f2b84b",
  eval: "#94a3b8"
};

const MAPLIBRE_LOCALE_ES: Record<string, string> = {
  "NavigationControl.ZoomIn": "Acercar",
  "NavigationControl.ZoomOut": "Alejar",
  "NavigationControl.ResetBearing": "Restablecer norte",
  "FullscreenControl.Enter": "Pantalla completa",
  "FullscreenControl.Exit": "Salir de pantalla completa"
};

const I18N: Record<"es" | "en", Record<string, string>> = {
  es: {
    skip: "Saltar al visor",
    brand: "3 Cucharadas · Explorador territorial",
    back_article: "← Leer Parte V",
    cutoff_chip: "MINEDUC 2026 · Mapa de Cuidados 2023–2024 · BIP nov. 2026 · Ley SNAC 21.805",
    hero_kicker: "Serie Cierres Escolares · Parte V · Infraestructura pública y cuidados (SNAC)",
    hero_title: 'Escuelas públicas y<br><span class="accent-word">cuidados en Chile.</span>',
    hero_sub:
      "De <strong>3.342 escuelas públicas elegibles</strong>, 331 presentan caída crítica de matrícula y <strong>154 conforman la cartera priorizada</strong> en las 16 regiones (34.138 cupos proxy). Este visor cruza cada establecimiento con <strong>ruteo vial real Valhalla</strong>, resguardos comunitarios y la oferta operativa del <strong>Mapa de Cuidados (corte 2023–2024)</strong>.",
    hero_disclaimer:
      "<strong>Tamizaje administrativo descriptivo de 3 Cucharadas.</strong> No constituye una orden de cierre ni mide efectos causales; ordena prioridades para evaluación en terreno, diálogo comunitario y verificación normativa (Ley SNAC 21.805 y Ley SLEP 21.040) antes de cualquier intervención.",
    cta_map: 'Explorar mapa territorial <span aria-hidden="true">↓</span>',
    cta_table: "Tabla de 154 escuelas",
    cta_annex: "Anexo metodológico V",
    hero_hint:
      "El recorrido va de lo nacional a cada establecimiento: revisa el contrato de lectura, pulsa cualquier icono ⓘ para ver definiciones y ejemplos, filtra por región, comuna, ruta Valhalla o brecha de cuidados y abre la ficha detallada.",
    contract_eyebrow: "Contrato de lectura y marco SNAC",
    contract_title: 'Qué mide y qué <span class="lead-accent">no mide</span> este visor',
    contract_lead:
      'Cada escuela pública priorizada se evalúa según su <strong>Índice de Vaciamiento y Capacidad Ociosa (IVCO)</strong> <button type="button" class="vc-gloss-btn" data-vc-gloss="ivco" aria-controls="vc-gloss-popover" aria-label="Definición de IVCO" aria-expanded="false">ⓘ</button> con guarda anti-falsos positivos <code>AFP-01</code> (relación estudiantes por docente), asignación secuencial de vacantes por camino real (<strong>Valhalla</strong>, circuidad mediana 1,39×) y distancia en línea recta a <strong>127 CEDIAM</strong>, <strong>729 ELEAM</strong> y <strong>34 CCCP en cartera</strong>, en el marco de la <strong>Ley SNAC N.º 21.805</strong> y la <strong>Ley SLEP N.º 21.040</strong> <button type="button" class="vc-gloss-btn" data-vc-gloss="snac-slep" aria-controls="vc-gloss-popover" aria-label="Definición de Ley SNAC 21.805 y traba SLEP" aria-expanded="false">ⓘ</button>.',
    gloss_summary: "Glosario rápido de conceptos, siglas y normativa (15 términos)",
    does_title: "Lo que mide",
    does_1: "Caída sostenida de matrícula frente al promedio Top-3 histórico, cupos proxy y guarda docente AFP-01.",
    does_2:
      "Rutas indicativas Valhalla (uso compartido, evaluar reconversión, traslado cercano o protección rural) y resguardo comunitario (Programa 4 a 7, PIE ≥ 40 % y planta fija).",
    does_3:
      "Brechas operativas de cuidados del WFS 2023–2024 (sin cobertura diurna cercana, Chile Cuida 140, CEDIAM, ELEAM y CCCP) más la cartera comunal BIP 2024–2027 (corte 30-11-2026).",
    doesnt_title: "Lo que no mide",
    doesnt_1:
      "Efectos causales de cerrar escuelas ni recomendaciones automáticas de clausura; tampoco reemplaza auditar primero los 92 registros de salida recientes (2025–2026) en titularidad y ocupación.",
    doesnt_2:
      "Estado estructural, norma de evacuación, ascensores o costos de obra mayor (DS N.º 20/2021 MINSAL vigente desde oct. 2025, OGUC y Ley 20.422), ni distinción entre plazas públicas y privadas dentro de los ELEAM.",
    doesnt_3:
      "Pertinencia territorial, transporte escolar efectivo, convenios DEP–SLEP–MDSF ni procesos de consulta comunitaria o indígena (Convenio 169).",
    step1_t: "Filtra el territorio",
    step1_p: "Elige región, comuna, ruta Valhalla o brecha operativa; todos los indicadores se recalculan en vivo.",
    step2_t: "Inspecciona el mapa",
    step2_p: "Enciende CEDIAM, ELEAM, CCCP y arcos a escuelas receptoras (≤ 5 km) sobre las comunas de Chile.",
    step3_t: "Verifica cada ficha",
    step3_p: "Revisa matrícula, receptor público o subvencionado, resguardos comunitarios y exporta tu selección en CSV.",
    kpi_eyebrow: "Resumen dinámico de la selección",
    kpi_title: "Indicadores de matrícula escolar y cuidados",
    kpi_hint:
      "Cada tarjeta se recalcula automáticamente al cambiar región, comuna, ruta Valhalla, brecha operativa o filtro rápido.",
    kpi_schools: "Escuelas públicas en selección",
    kpi_seats: "Cupos proxy (alumnos ausentes)",
    kpi_seats_sub: "frente a media Top-3 histórica",
    kpi_r2: "Ruta 2 · Uso compartido",
    kpi_transfer: "Rutas 1 y 3 · Evaluar traslado",
    kpi_rural: "Protección rural",
    kpi_desert: "Sin cobertura diurna cercana",
    kpi_s5: "Receptora pública sin resguardo (S5)",
    finder_eyebrow: "Baja a tu territorio",
    finder_title: 'Filtra por <span class="lead-accent">región, comuna</span> o ruta',
    finder_desc:
      "Usa la franja de comunas de Chile o los selectores para enfocar el mapa, las métricas y la tabla sobre un territorio o un escenario operativo específico.",
    strip_label: "Selector gráfico de comunas (norte → sur)",
    strip_loading: "Cargando silueta comunal de Chile…",
    f_reg: "01 · Región",
    f_com: "02 · Comuna",
    f_ruta: "03 · Ruta Valhalla",
    f_gap: "04 · Brecha de cuidados",
    f_search: "05 · Escuela, RBD o comuna",
    pre_all: "Todas (154)",
    pre_desert: "Sin cobertura diurna (72)",
    pre_s5: "Receptora pública sin resguardo · S5 (17)",
    pre_p4a7: "Con Programa 4 a 7 (16)",
    pre_rural: "Protección rural (25)",
    pre_noced: "Sin CEDIAM comunal (52)",
    pre_bip: "Con cartera BIP 2024–2027 (121)",
    reset_btn: "Restablecer filtros",
    tab_contract: "01 · Contrato y reglas",
    tab_map: "02 · Mapa territorial y ficha",
    tab_table: "03 · Tabla completa (154)",
    tab_data: "04 · Datos abiertos y anexo",
    map_eyebrow: "Cartografía interactiva · DPA 2023 + MapLibre",
    map_title: 'Escuelas priorizadas y <span class="lead-accent">red de cuidados</span>',
    map_hint:
      "Haz clic en cualquier círculo escolar para centrar el mapa y ver su ficha completa, su escuela receptora Valhalla y los centros de cuidados cercanos.",
    ly_arcs: "Arcos a receptora (≤ 5 km)",
    ly_cccp: "CCCP cartera (34)",
    ly_cc140: "Comunas Chile Cuida 140",
    btn_fit: "Ajustar a selección",
    btn_national: "Vista nacional",
    leg_r2: "Ruta 2 · Uso compartido (67)",
    leg_r3: "Ruta 3 · Evaluar reconversión (29)",
    leg_r1: "Ruta 1 · Traslado cercano (26)",
    leg_rural: "Protección rural (25)",
    leg_eval: "Evaluación técnica (7)",
    leg_rec: "Receptora seleccionada",
    leg_radius: "Radio del círculo = cupos proxy",
    tbl_eyebrow: "Listado auditable de prioridades",
    tbl_title: 'Las 154 escuelas <span class="lead-accent">ordenadas</span>',
    btn_export: "Exportar selección (CSV)",
    th_school: "Escuela (RBD)",
    th_com: "Comuna / Región",
    th_seats: "Cupos",
    th_mat: "Mat. 2026",
    th_ruta: "Ruta Valhalla",
    th_cediam: "CEDIAM (km)",
    th_eleam: "ELEAM (km)",
    th_cc140: "Chile Cuida",
    src_eyebrow: "Datos abiertos y trazabilidad",
    src_title: 'Descargas y <span class="lead-accent">documentación</span>',
    src_desc: "Todos los registros públicos del visor están disponibles sin agregaciones privadas ni datos personales de estudiantes.",
    lc_csv_t: "Listado priorizado de 154 escuelas",
    lc_csv_s: "IVCO, rutas Valhalla, resguardos comunitarios y distancias a oferta de cuidados",
    lc_bip_t: "Cartera BIP 2024–2027 (158 IDIs)",
    lc_bip_s: "Cruce BIDAT al 30-11-2026 por comuna: ELEAM, CEDIAM, CVT y jardines RS/financiados",
    lc_json_t: "Base completa de datos del visor (JSON)",
    lc_json_s: "154 escuelas + 127 CEDIAM + 729 ELEAM + 34 CCCP + cartera BIP nov. 2026",
    lc_post_t: "Leer artículo completo · Parte V",
    lc_post_s: "Relato principal, las 4 figuras y anclaje en la Ley SNAC (21.805) y SLEP",
    lc_annex_t: "Anexo metodológico V",
    lc_annex_s: "Fórmula IVCO, guarda AFP-01, sensibilidades S1–S5 y cruce BIP 2024–2027",
    foot_title: "3 Cucharadas · Explorador territorial de matrícula escolar y cuidados",
    foot_sources:
      "Fuentes: Matrícula y Directorio Oficial MINEDUC (2015–2026), Mapa de Cuidados (IDE Chile / Ministerio de Bienes Nacionales, corte WFS 2023–2024), Banco Integrado de Proyectos BIP 2024–2027 (BIDAT/MDSF, corte 30-11-2026), Censo 2024 (INE), CASEN 2024 (MDSF), Ley N.º 21.805 (SNAC), Res. N.º 2/2026 (PRLAC), Ley N.º 21.040 (SLEP), DS N.º 20/2021 (MINSAL), División Político Administrativa DPA 2023 (INE/IDE Chile) y ruteo vial Valhalla sobre OpenStreetMap."
  },
  en: {
    skip: "Skip to explorer",
    brand: "3 Cucharadas · Territorial explorer",
    back_article: "← Read Part V",
    cutoff_chip: "MINEDUC 2026 · Care Map 2023–2024 · BIP Nov. 2026 · SNAC Law 21,805",
    hero_kicker: "School Closures Series · Part V · Public infrastructure & care (SNAC)",
    hero_title: 'Public schools and<br><span class="accent-word">care supply in Chile.</span>',
    hero_sub:
      "Out of <strong>3,342 eligible public schools</strong>, 331 exhibit critical enrollment decline and <strong>154 form the prioritized shortlist</strong> across all 16 regions (34,138 proxy seats). This explorer pairs every campus with <strong>Valhalla road routing</strong>, community safeguards, and the <strong>Care Map (2023–2024 cutoff)</strong>.",
    hero_disclaimer:
      "<strong>Descriptive administrative screening by 3 Cucharadas.</strong> It is neither a closure mandate nor a causal impact estimate; it orders priorities for field review, community dialogue, and legal/building-code verification (SNAC Law 21,805 & SLEP Law 21,040) before any intervention.",
    cta_map: 'Explore territorial map <span aria-hidden="true">↓</span>',
    cta_table: "154-school table",
    cta_annex: "Methodological annex V",
    hero_hint:
      "Move from national scope down to each campus: inspect the reading contract, click any ⓘ icon for definitions and examples, filter by region, municipality, Valhalla pathway, or care gap, and open any school profile.",
    contract_eyebrow: "Reading contract & SNAC framework",
    contract_title: 'What this explorer <span class="lead-accent">measures and does not</span>',
    contract_lead:
      'Each prioritized public school is scored using the <strong>Idle Capacity and Enrollment Contraction Index (IVCO)</strong> <button type="button" class="vc-gloss-btn" data-vc-gloss="ivco" aria-controls="vc-gloss-popover" aria-label="IVCO definition" aria-expanded="false">ⓘ</button> with the <code>AFP-01</code> (student-teacher ratio) guard, sequential seat allocation over real roads (<strong>Valhalla</strong>, median circuity 1.39×), and straight-line distance to <strong>127 CEDIAM</strong>, <strong>729 ELEAM</strong>, and <strong>34 pipeline CCCP</strong> facilities under <strong>SNAC Law 21,805</strong> and <strong>SLEP Law 21,040</strong> <button type="button" class="vc-gloss-btn" data-vc-gloss="snac-slep" aria-controls="vc-gloss-popover" aria-label="SNAC Law 21,805 and SLEP asset lock definition" aria-expanded="false">ⓘ</button>.',
    gloss_summary: "Quick glossary of concepts, acronyms, and statutory rules (15 terms)",
    does_title: "What it measures",
    does_1: "Sustained enrollment decline vs. historical Top-3 mean, proxy seats, and AFP-01 staffing guard.",
    does_2:
      "Valhalla indicative pathways (shared co-use, reuse assessment, nearby transfer, or rural protection) and community safeguards (4-to-7 Program, PIE ≥ 40%, fixed staff).",
    does_3:
      "Operating care-supply gaps from the 2023–2024 WFS (no nearby day-care coverage, Chile Cuida 140, CEDIAM, ELEAM, and CCCP) plus the 2024–2027 municipal BIP pipeline (cutoff Nov. 30, 2026).",
    doesnt_title: "What it does not measure",
    doesnt_1:
      "Causal effects of closing schools or automated closure recommendations; nor does it replace auditing the 92 recent exit records (2025–2026) for title and actual occupancy first.",
    doesnt_2:
      "Structural condition, evacuation codes, elevators, or retrofit costs (MINSAL Decree 20/2021 in force since Oct. 2025, OGUC, Law 20,422), or public vs. private bed shares inside ELEAM residences.",
    doesnt_3:
      "Local transit schedules, territorial attachment, DEP–SLEP–MDSF agreements, or community and indigenous consultation (ILO Convention 169).",
    step1_t: "Filter territory",
    step1_p: "Select a region, municipality, Valhalla pathway, or care gap; all KPIs recompute live.",
    step2_t: "Inspect the map",
    step2_p: "Toggle CEDIAM, ELEAM, CCCP, and schematic receiver links (≤ 5 km) over Chilean municipalities.",
    step3_t: "Audit each profile",
    step3_p: "Check enrollment, public vs. private-subsidized receivers, safeguards, and export your filtered CSV.",
    kpi_eyebrow: "Dynamic selection summary",
    kpi_title: "Enrollment and care-supply indicators",
    kpi_hint:
      "Every card updates automatically whenever you change region, municipality, Valhalla route, care gap, or quick preset.",
    kpi_schools: "Public schools in selection",
    kpi_seats: "Proxy seats (missing students)",
    kpi_seats_sub: "vs. historical Top-3 mean",
    kpi_r2: "Route 2 · Shared use",
    kpi_transfer: "Routes 1 & 3 · Transfer review",
    kpi_rural: "Rural protection",
    kpi_desert: "No nearby day-care",
    kpi_s5: "S5 public receiver, no safeguard",
    finder_eyebrow: "Zoom into your territory",
    finder_title: 'Filter by <span class="lead-accent">region, municipality</span>, or route',
    finder_desc:
      "Use the interactive Chilean municipality strip or the selectors below to focus the map, metrics, and table on a territory or operational scenario.",
    strip_label: "Graphic municipality selector (north → south)",
    strip_loading: "Loading Chilean municipality silhouette…",
    f_reg: "01 · Region",
    f_com: "02 · Municipality",
    f_ruta: "03 · Valhalla pathway",
    f_gap: "04 · Operating care gap",
    f_search: "05 · School, RBD, or municipality",
    pre_all: "All (154)",
    pre_desert: "No nearby day-care (72)",
    pre_s5: "S5 public, no safeguard (17)",
    pre_p4a7: "4-to-7 Program hosted (16)",
    pre_rural: "Rural protection (25)",
    pre_noced: "No-CEDIAM communes (52)",
    pre_bip: "With 2024–2027 BIP pipeline (121)",
    reset_btn: "Reset filters",
    tab_contract: "01 · Reading contract",
    tab_map: "02 · Territorial map & profile",
    tab_table: "03 · Full table (154)",
    tab_data: "04 · Open data & annex",
    map_eyebrow: "Interactive cartography · DPA 2023 + MapLibre",
    map_title: 'Prioritized schools and <span class="lead-accent">care network</span>',
    map_hint:
      "Click any school circle to center the map and inspect its full profile, verified Valhalla receiver, and nearest care facilities.",
    ly_arcs: "Receiver links (≤ 5 km)",
    ly_cccp: "Pipeline CCCPs (34)",
    ly_cc140: "Chile Cuida 140 communes",
    btn_fit: "Fit to selection",
    btn_national: "National view",
    leg_r2: "Route 2 · Shared co-use (67)",
    leg_r3: "Route 3 · Assess reuse (29)",
    leg_r1: "Route 1 · Nearby transfer (26)",
    leg_rural: "Rural protection (25)",
    leg_eval: "On-site assessment (7)",
    leg_rec: "Selected receiver",
    leg_radius: "Circle radius = proxy seats",
    tbl_eyebrow: "Auditable priority list",
    tbl_title: 'All 154 schools <span class="lead-accent">ranked</span>',
    btn_export: "Export selection (CSV)",
    th_school: "School (RBD)",
    th_com: "Municipality / Region",
    th_seats: "Seats",
    th_mat: "2026 enr.",
    th_ruta: "Valhalla pathway",
    th_cediam: "CEDIAM (km)",
    th_eleam: "ELEAM (km)",
    th_cc140: "Chile Cuida",
    src_eyebrow: "Open data & traceability",
    src_title: 'Downloads and <span class="lead-accent">documentation</span>',
    src_desc: "All public datasets behind this explorer are openly downloadable without private aggregates or personal student data.",
    lc_csv_t: "Prioritized 154-school shortlist",
    lc_csv_s: "IVCO, Valhalla routes, community safeguards, and care-supply distances",
    lc_bip_t: "2024–2027 BIP investment pipeline (158 IDIs)",
    lc_bip_s: "BIDAT municipal overlay (cutoff Nov. 30, 2026): ELEAM, CEDIAM, CVT & RS/funded nurseries",
    lc_json_t: "Full territorial explorer payload",
    lc_json_s: "154 schools + 127 CEDIAM + 729 ELEAM + 34 CCCPs + Nov. 2026 BIP pipeline",
    lc_post_t: "Read full article · Part V",
    lc_post_s: "Main narrative, all 4 figures, and SNAC Law 21,805 / SLEP governance",
    lc_annex_t: "Methodological annex V",
    lc_annex_s: "IVCO formula, AFP-01 guard, S1–S5 sensitivities, and 2024–2027 BIP overlay",
    foot_title: "3 Cucharadas · Territorial explorer of school enrollment and care supply",
    foot_sources:
      "Sources: MINEDUC Official Enrollment & Directory (2015–2026), Care Map (IDE Chile / Ministry of National Assets, 2023–2024 WFS cutoff), Integrated Project Bank BIP 2024–2027 (BIDAT/MDSF, cutoff Nov. 30, 2026), 2024 Census (INE), CASEN 2024 (MDSF), Law 21,805 (SNAC), Res. 2/2026 (PRLAC), Law 21,040 (SLEP), Supreme Decree 20/2021 (MINSAL), Official Administrative Boundaries DPA 2023 (INE/IDE Chile), and Valhalla road routing over OpenStreetMap."
  }
};

type GlossEntry = {
  title: { es: string; en: string };
  def: { es: string; en: string };
  ex: { es: string; en: string };
};

const GLOSSARY: Record<string, GlossEntry> = {
  ivco: {
    title: {
      es: "IVCO · Índice de Vaciamiento y Capacidad Ociosa",
      en: "IVCO · Idle Capacity & Enrollment Contraction Index"
    },
    def: {
      es: "Índice de 0 a 100 (su sigla técnica conserva «Vaciamiento» por el protocolo del estudio) que pondera caída de matrícula (35 %), cursos (25 %), horas de aula y relación estudiantes por docente con guarda AFP-01 (25 %), y tendencia reciente + demanda SAE (15 %).",
      en: "0–100 composite score (Spanish acronym retained for protocol traceability) weighting enrollment loss (35%), classes (25%), teaching hours and AFP-01 student-teacher ratio (25%), plus recent slope and SAE demand (15%)."
    },
    ex: {
      es: "Ejemplo: un IVCO ≥ 30 sitúa a la escuela en el 13 % más contraído de la red pública (p95 = 39,7).",
      en: "Example: IVCO ≥ 30 places a school in the most contracted 13% of Chile's public network (p95 = 39.7)."
    }
  },
  "cupos-proxy": {
    title: {
      es: "Cupos proxy (estudiantes ausentes)",
      en: "Proxy seats (missing students)"
    },
    def: {
      es: "Diferencia entre el promedio de los tres años con más matrícula (2015–2025) y la matrícula de 2026. Mide alumnos que ya no están en el establecimiento, NO salas vacías ni metros cuadrados disponibles.",
      en: "Gap between the mean of the three highest enrollment years (2015–2025) and 2026 enrollment. Counts missing students, NOT physical classrooms or floor area."
    },
    ex: {
      es: "Ejemplo: una media histórica de 600 y 200 estudiantes en 2026 equivalen a 400 cupos proxy.",
      en: "Example: a 600 historical baseline and 200 students in 2026 equal 400 proxy seats."
    }
  },
  "ruta-valhalla": {
    title: {
      es: "Ruta indicativa Valhalla (red vial real)",
      en: "Valhalla indicative pathway (real road network)"
    },
    def: {
      es: "Clasificación descriptiva basada en distancias reales por camino (motor Valhalla sobre OpenStreetMap) hasta 8 escuelas receptoras gratuitas del mismo nivel y sin sobredemanda SAE, descontando holgura en orden de IVCO. No es una orden de cierre.",
      en: "Descriptive classification using real road distances (Valhalla over OpenStreetMap) to up to 8 level-matched, non-oversubscribed tuition-free receivers with sequential slack deduction. Never a closure mandate."
    },
    ex: {
      es: "Ejemplo: el radio operativo es 2,5 km urbano y 5,0 km rural; la mediana de circuidad vial es 1,39×.",
      en: "Example: operational cutoffs are 2.5 km urban and 5.0 km rural; median road circuity is 1.39×."
    }
  },
  "cobertura-diurna": {
    title: {
      es: "Sin cobertura diurna cercana (indicador espacial)",
      en: "No nearby day-care coverage (spatial indicator)"
    },
    def: {
      es: "Marca escuelas a más de 5 km en línea recta de un centro diurno (CEDIAM), o en una comuna sin ninguno ni centro vecino a ≤ 2 km (resguardo anti-MAUP). Adapta la literatura de care/education deserts, pero mide distancia física al recinto y no cupos por persona dependiente.",
      en: "Flags schools over 5 km straight-line from a CEDIAM day center, or in a municipality with none and no neighbor within 2 km (anti-MAUP guard). Adapts care/education deserts as physical proximity, not beds per dependent resident."
    },
    ex: {
      es: "Ejemplo: 72 de las 154 escuelas (46,8 %) caen aquí: 43 en Chile Cuida 140 y 29 fuera (incluidas las 25 rurales protegidas).",
      en: "Example: 72 of 154 schools (46.8%) fall here: 43 inside Chile Cuida 140 and 29 outside (including all 25 rural protected)."
    }
  },
  "s5-resguardo": {
    title: {
      es: "Sensibilidad S5 y resguardo comunitario",
      en: "S5 sensitivity & community safeguard"
    },
    def: {
      es: "S5 restringe las rutas con traslado (Rutas 1 y 3) solo a receptoras estrictamente públicas: Servicios Locales de Educación Pública (SLEP), Departamentos de Administración de Educación Municipal (DAEM) o Corporaciones Municipales. La bandera de resguardo se activa si la escuela aloja el Programa 4 a 7 (cuidado vespertino de SERNAMEG), registra Programa de Integración Escolar (PIE) ≥ 40 % o mantiene planta fija (caída ≥ 40 % sin reducción de cursos ni horas docentes).",
      en: "S5 restricts transfer routes (Routes 1 & 3) to strictly public receivers: Local Public Education Services (SLEP), Municipal Education Departments (DAEM), or Municipal Corporations. The safeguard flag triggers for the 4-to-7 after-school care program (SERNAMEG), School Integration Program (PIE) ≥ 40%, or fixed staff (≥ 40% enrollment loss without cutting classes or teaching hours)."
    },
    ex: {
      es: "Ejemplo: al combinar ambas reglas quedan 17 de 55 escuelas (12 Ruta 1 y 5 Ruta 3) con receptora pública y cero resguardos.",
      en: "Example: combining both rules leaves 17 of 55 schools (12 Route 1 and 5 Route 3) with a public receiver and zero safeguards."
    }
  },
  cediam: {
    title: {
      es: "CEDIAM · Centro Diurno del Adulto Mayor",
      en: "CEDIAM · Senior Day-Care Center (SENAMA)"
    },
    def: {
      es: "Dispositivo ambulatorio del Servicio Nacional del Adulto Mayor (SENAMA) para personas mayores con dependencia leve o moderada que regresan a su hogar al final del día. Al operar en jornada diurna y en primer piso, exige menos obra mayor que una residencia 24/7.",
      en: "National Senior Service (SENAMA) daytime outpatient center for older adults with mild or moderate dependency who return home daily. Operating daytime on a ground floor generally involves lighter retrofits than a 24/7 residence."
    },
    ex: {
      es: "Ejemplo: el visor incluye 127 CEDIAM con coordenadas validadas espacialmente (corte 2023–2024).",
      en: "Example: the explorer maps 127 spatially validated CEDIAM centers (2023–2024 cutoff)."
    }
  },
  eleam: {
    title: {
      es: "ELEAM · Establecimiento de Larga Estadía",
      en: "ELEAM · Long-Term Care Residence"
    },
    def: {
      es: "Residencia 24/7 para personas mayores regulada por el Decreto Supremo (DS) N.º 20/2021 del Ministerio de Salud (MINSAL, vigente desde oct. 2025 tras derogar el DS 14/2010), la Ordenanza General de Urbanismo y Construcciones (OGUC, DS N.º 50) y la Ley N.º 20.422 de accesibilidad universal. La capa oficial del Mapa de Cuidados (729 puntos) mezcla recintos privados pagados y públicos sin distinguir aranceles ni camas libres.",
      en: "24/7 senior residence regulated by Ministry of Health (MINSAL) Decree 20/2021 (in force since Oct. 2025, replacing Decree 14/2010), the General Building Ordinance (OGUC, Decree 50), and Universal Accessibility Law 20,422. The official Care Map layer (729 points) mixes private fee-charging and public homes without reporting fees or open beds."
    },
    ex: {
      es: "Ejemplo: reconvertir una escuela de 2+ pisos en ELEAM enfrenta altos costos de ascensores, evacuación y accesibilidad.",
      en: "Example: converting a 2+ story school into an ELEAM triggers steep elevator, evacuation, and accessibility retrofits."
    }
  },
  cccp: {
    title: {
      es: "CCCP · Centro Comunitario de Cuidados y Protección",
      en: "CCCP · Community Care & Protection Center"
    },
    def: {
      es: "Dispositivo territorial del Sistema Nacional de Apoyos y Cuidados (SNAC) y Chile Cuida orientado a personas cuidadoras y personas que requieren apoyos. El WFS oficial del Mapa de Cuidados sigue congelado en el corte 2023–2024 (34 validados), mientras reportes oficiales MINVU/MDSF superan 76 centros inaugurados en 2026 rumbo a la meta de 100 (sin padrón georreferenciado abierto aún).",
      en: "Territorial hub under Chile's National System of Supports and Care (SNAC) and Chile Cuida supporting caregivers and care recipients. The official Care Map WFS remains frozen at its 2023–2024 cutoff (34 validated sites), while official MINVU/MDSF reports exceed 76 inaugurated centers in 2026 toward a 100-center target (no open georeferenced 2026 registry yet)."
    },
    ex: {
      es: "Ejemplo: en el mapa se muestran los 34 CCCP validados del WFS 2023–2024 (26 en inicio de obras, 7 calificados, 1 en evaluación; mediana a 26,9 km).",
      en: "Example: the map plots the 34 spatially validated 2023–2024 WFS CCCPs (26 under construction, 7 qualified, 1 evaluation; median 26.9 km away)."
    }
  },
  "bip-2026": {
    title: {
      es: "BIP · Banco Integrado de Proyectos (corte 30-11-2026)",
      en: "BIP · Integrated Project Bank (cutoff Nov. 30, 2026)"
    },
    def: {
      es: "Registro oficial de inversión pública del MDSF (BIDAT). El cruce 2024–2027 sobre las 80 comunas suma 158 iniciativas con recomendación RS o presupuesto vigente: 131 de jardines infantiles/salas cuna (52 de nueva capacidad en 33 comunas), 16 Condominios de Viviendas Tuteladas, 3 Centros AM, 5 CEDIAM y 3 ELEAM (0 nuevos en las 36 comunas sin ELEAM; 0 CCCP, pues estos se financian vía MINVU).",
      en: "Official MDSF public investment registry (BIDAT). The 2024–2027 overlay across the 80 municipalities identifies 158 RS-approved or funded initiatives: 131 nurseries/kindergartens (52 new capacity across 33 municipalities), 16 Tutored Housing Condominiums, 3 senior centers, 5 CEDIAMs, and 3 ELEAMs (0 new builds in the 36 no-ELEAM communes; 0 CCCPs, which run via MINVU)."
    },
    ex: {
      es: "Ejemplo: el BIP no cierra la brecha de ELEAM ni CEDIAM, pero obliga a verificar obras nuevas JUNJI/Integra antes de proyectar salas cuna en escuelas subutilizadas.",
      en: "Example: BIP does not close the ELEAM or CEDIAM gap, yet planners must check new JUNJI/Integra works before proposing nurseries in underused schools."
    }
  },
  "snac-slep": {
    title: {
      es: "Ley SNAC (21.805) y régimen patrimonial SLEP (21.040)",
      en: "SNAC Law (21,805) & SLEP Asset Regime (21,040)"
    },
    def: {
      es: "La Ley 21.805 (feb. 2026) crea el Sistema Nacional de Apoyos y Cuidados (SNAC) y un Comité Interministerial donde el Ministerio de Educación (MINEDUC) tiene asiento formal junto al Ministerio de Desarrollo Social y Familia (MDSF). El 47,9 % de las escuelas públicas regulares activas (2.159 de 4.512) depende de un Servicio Local de Educación Pública (SLEP); la Ley 21.040 prohíbe cambiar destino hasta el traspaso y sujeta luego esos bienes al patrimonio y fines públicos del SLEP bajo Contraloría.",
      en: "Law 21,805 (Feb. 2026) creates the National System of Supports and Care (SNAC) and an Interministerial Committee where MINEDUC sits alongside the Ministry of Social Development and Family (MDSF). 47.9% of active regular public schools (2,159 of 4,512) belong to Local Public Education Services (SLEP); Law 21,040 bars destination changes until transfer and governs post-transfer public-purpose assets under Comptroller oversight."
    },
    ex: {
      es: "Ejemplo: la secuencia prudente audita primero los 92 registros de salida (2025–2026), prioriza primer piso compartido y exige verificar la habilitación jurídica DEP–SLEP–MDSF–Municipio.",
      en: "Example: the prudent sequence audits the 92 recent exit records first (2025–2026), prioritizes ground-floor shared use, and verifies the DEP–SLEP–MDSF–Municipality legal enabling mechanism."
    }
  },
  "chile-cuida-140": {
    title: {
      es: "Comunas Chile Cuida 140 y Red Local (PRLAC 2025–2026)",
      en: "Chile Cuida 140 & Local Care Network (PRLAC 2025–2026)"
    },
    def: {
      es: "Las 140 comunas priorizadas en el corte WFS 2023–2024 del Mapa de Cuidados. La Resolución N.º 2 de enero de 2026 del MDSF amplió PRLAC desde 215 comunas de continuidad (2025) a 309 proyectadas en 2026, aún sin capa WFS abierta. Como PRLAC es atención domiciliaria, amplía la gobernanza municipal para co-uso pero no reemplaza recintos físicos CEDIAM ni ELEAM.",
      en: "The 140 municipalities prioritized in the 2023–2024 Care Map WFS cutoff. MDSF Resolution 2 (Jan. 2026) expanded PRLAC from 215 continuing municipalities (2025) to 309 projected in 2026 (no open WFS layer yet). Because PRLAC provides home-based care, it widens municipal counterparts for co-use without replacing physical CEDIAM or ELEAM centers."
    },
    ex: {
      es: "Ejemplo: 116 de las 154 escuelas (75,3 %) están en Chile Cuida 140 (corte 2023–2024); 43 de ellas carecen de cobertura diurna cercana.",
      en: "Example: 116 of 154 schools (75.3%) sit inside Chile Cuida 140 (2023–2024 cutoff); 43 of them lack nearby day-care coverage."
    }
  },
  rbd: {
    title: {
      es: "RBD · Rol Base de Datos y Sistema de Admisión (SAE)",
      en: "RBD · Official School Code & School Admission System (SAE)"
    },
    def: {
      es: "El RBD es el identificador único oficial de cada establecimiento en los directorios públicos de MINEDUC. El SAE es el sistema centralizado de postulación a escuelas públicas y particulares subvencionadas; aquí se usa para excluir escuelas receptoras con sobredemanda.",
      en: "RBD is the unique official identifier of every school in Chile's MINEDUC directory. SAE is the centralized admission system for public and private-subsidized schools, used here to exclude oversubscribed receiving schools."
    },
    ex: {
      es: "Ejemplo: RBD 8488 corresponde al Liceo N.º 4 Isaura Dinator de Santiago; cada ficha permite auditarlo directamente en el CSV abierto.",
      en: "Example: RBD 8488 identifies Liceo N.º 4 Isaura Dinator in Santiago; every row is directly auditable in the open CSV."
    }
  },
  "relacion-docente": {
    title: {
      es: "Relación estudiantes por docente (y guarda AFP-01)",
      en: "Student-teacher ratio (& AFP-01 guard)"
    },
    def: {
      es: "Promedio de estudiantes por profesor del establecimiento (student-teacher ratio OCDE). No equivale al tamaño de curso (class size), porque incluye equipos de apoyo PIE/SEP. La guarda AFP-01 anula esta señal si no hubo caída ≥ 15 % de matrícula o si la planta creció.",
      en: "Average students per teacher across the school (OECD student-teacher ratio), distinct from class size because it includes PIE/SEP support specialists. Guard AFP-01 switches this signal off if enrollment dropped < 15% or staffing grew."
    },
    ex: {
      es: "Ejemplo: AFP-01 desactivó la señal en 839 escuelas públicas que reforzaron su equipo docente.",
      en: "Example: AFP-01 switched off the signal in 839 public schools that expanded teaching staff."
    }
  },
  maup: {
    title: {
      es: "Efecto borde (MAUP)",
      en: "Border effect (MAUP)"
    },
    def: {
      es: "Sesgo de unidad espacial modificable que aparece al evaluar cobertura solo dentro del límite comunal cuando existe un centro diurno cruzando la frontera en la comuna vecina.",
      en: "Modifiable areal unit bias arising when coverage is checked strictly inside municipal borders even though a facility sits just across the boundary."
    },
    ex: {
      es: "Ejemplo: una escuela en comuna sin CEDIAM pero con un CEDIAM vecino a ≤ 2 km no se marca sin cobertura cercana.",
      en: "Example: a school in a commune with no CEDIAM but with a neighbor within 2 km is not flagged as lacking nearby coverage."
    }
  },
  circuidad: {
    title: {
      es: "Circuidad vial",
      en: "Road circuity"
    },
    def: {
      es: "Razón entre la distancia real recorrida por camino (Valhalla/OSM) y la distancia en línea recta entre dos establecimientos. Captura ríos, cerros, carreteras y desvíos urbanos.",
      en: "Ratio of actual road-network distance (Valhalla/OSM) to straight-line distance between two schools, capturing rivers, terrain, highways, and urban detours."
    },
    ex: {
      es: "Ejemplo: mediana de 1,39× (p90 = 1,87×); reclasificó 22 de 154 escuelas frente a la línea recta.",
      en: "Example: 1.39× median (p90 = 1.87×), reclassifying 22 of 154 schools compared with straight-line checks."
    }
  }
};

function esc(v: unknown): string {
  return String(v ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function fmtNum(v: number | null | undefined, lang: "es" | "en", dec = 1): string {
  if (v === null || v === undefined || !Number.isFinite(Number(v))) return "—";
  return Number(v).toLocaleString(lang === "es" ? "es-CL" : "en-US", {
    minimumFractionDigits: dec,
    maximumFractionDigits: dec
  });
}

function fmtInt(v: number, lang: "es" | "en"): string {
  return Math.round(v).toLocaleString(lang === "es" ? "es-CL" : "en-US");
}

function fmtPct(v: number | null | undefined, lang: "es" | "en", dec = 1): string {
  const num = fmtNum(v, lang, dec);
  if (num === "—") return "—";
  return lang === "es" ? `${num} %` : `${num}%`;
}

function isDarkTheme(): boolean {
  const theme = document.documentElement.getAttribute("data-theme");
  return theme !== "light";
}

function prefersReducedMotion(): boolean {
  return Boolean(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
}

function routePalette(): Record<string, string> {
  return isDarkTheme() ? ROUTE_COLORS_DARK : ROUTE_COLORS_LIGHT;
}

function shortRouteLabel(code: string, lang: "es" | "en"): string {
  const mapEs: Record<string, string> = {
    r2: "Ruta 2 · Uso compartido",
    r3: "Ruta 3 · Evaluar reconversión",
    r1: "Ruta 1 · Traslado cercano",
    rural: "Protección rural",
    eval: "Evaluación técnica"
  };
  const mapEn: Record<string, string> = {
    r2: "Route 2 · Shared use",
    r3: "Route 3 · Assess reuse",
    r1: "Route 1 · Nearby transfer",
    rural: "Rural protection",
    eval: "On-site assessment"
  };
  return (lang === "es" ? mapEs : mapEn)[code] || code;
}

function buildGraticuleGeoJSON(): GeoJSON.FeatureCollection {
  const features: GeoJSON.Feature[] = [];
  for (let lat = -55; lat <= -15; lat += 5) {
    features.push({
      type: "Feature",
      properties: { kind: "lat", val: lat },
      geometry: {
        type: "LineString",
        coordinates: [
          [-78, lat],
          [-64, lat]
        ]
      }
    });
  }
  for (let lon = -76; lon <= -66; lon += 2) {
    features.push({
      type: "Feature",
      properties: { kind: "lon", val: lon },
      geometry: {
        type: "LineString",
        coordinates: [
          [lon, -57],
          [lon, -16]
        ]
      }
    });
  }
  return { type: "FeatureCollection", features };
}

function makeChileVectorStyle(dark: boolean): maplibregl.StyleSpecification {
  return {
    version: 8,
    sources: {},
    layers: [
      {
        id: "background",
        type: "background",
        paint: {
          "background-color": dark ? "#09111f" : "#d8e6f3"
        }
      }
    ]
  };
}

function rewriteStyle(style: maplibregl.StyleSpecification, manifest: Manifest): maplibregl.StyleSpecification {
  const copy = structuredClone(style);
  for (const source of Object.values(copy.sources || {})) {
    if (source.type !== "vector" || !("url" in source) || typeof source.url !== "string") continue;
    const url = resolveOrdinaryAsset(manifest.tiles_base, source.url, window.location.origin);
    source.url = `pmtiles://${url}`;
    protocol.add(new PMTiles(url));
  }
  if (typeof copy.glyphs === "string" && !/^https?:\/\//.test(copy.glyphs)) {
    copy.glyphs = resolveAssetTemplate(manifest.tiles_base, copy.glyphs);
  }
  if (typeof copy.sprite === "string" && !/^https?:\/\//.test(copy.sprite)) {
    copy.sprite = resolveOrdinaryAsset(manifest.tiles_base, copy.sprite, window.location.origin);
  }
  return copy;
}

function shouldTryRemoteProtomaps(): boolean {
  const params = new URLSearchParams(window.location.search);
  if (params.get("pmtiles") === "remote") return true;
  if (params.get("pmtiles") === "off") return false;
  const host = window.location.hostname;
  return host !== "127.0.0.1" && host !== "localhost" && host !== "::1";
}

async function resolveBasemapStyle(manifestUrl: string): Promise<{ style: maplibregl.StyleSpecification; hasRemoteStreet: boolean }> {
  const vectorFallback = makeChileVectorStyle(isDarkTheme());
  if (!shouldTryRemoteProtomaps()) {
    return { style: vectorFallback, hasRemoteStreet: false };
  }
  try {
    const controller = new AbortController();
    const timer = window.setTimeout(() => controller.abort(), 3200);
    const mResp = await fetch(manifestUrl, { signal: controller.signal });
    window.clearTimeout(timer);
    if (!mResp.ok) return { style: vectorFallback, hasRemoteStreet: false };
    const manifest = (await mResp.json()) as Manifest;
    if (!manifest.basemap?.available) return { style: vectorFallback, hasRemoteStreet: false };
    const styleUrl = resolveOrdinaryAsset(manifest.tiles_base, manifest.basemap.style_url, window.location.origin);
    const c2 = new AbortController();
    const t2 = window.setTimeout(() => c2.abort(), 3200);
    const sResp = await fetch(styleUrl, { signal: c2.signal });
    window.clearTimeout(t2);
    if (!sResp.ok) return { style: vectorFallback, hasRemoteStreet: false };
    const styleJson = (await sResp.json()) as maplibregl.StyleSpecification;
    return { style: rewriteStyle(styleJson, manifest), hasRemoteStreet: true };
  } catch {
    return { style: vectorFallback, hasRemoteStreet: false };
  }
}

function applyVectorBasemapTheme(map: maplibregl.Map, dark: boolean, hasRemoteStreet: boolean, showCc140: boolean): void {
  const setPaint = (layerId: string, prop: string, val: unknown) => {
    if (map.getLayer(layerId)) {
      map.setPaintProperty(layerId, prop, val);
    }
  };
  if (hasRemoteStreet) {
    setPaint("background", "background-color", dark ? "#0c1424" : "#dde7ef");
    setPaint("earth", "fill-color", dark ? "#141d30" : "#eef2f3");
    setPaint("landcover", "fill-color", dark ? "#1b263d" : "#d8e5d7");
    setPaint("landuse", "fill-color", dark ? "#212c45" : "#e2e9df");
    setPaint("water", "fill-color", dark ? "#09111f" : "#b8d9e7");
    setPaint("roads-glow", "line-color", dark ? "#2a3652" : "#aebfc7");
    setPaint("roads-neon-core", "line-color", dark ? "#3f4e73" : "#ffffff");
    setPaint("places-cities", "text-color", dark ? "#d8e4ff" : "#2a4352");
    setPaint("places-cities", "text-halo-color", dark ? "#0c1424" : "#ffffff");
  } else {
    setPaint("background", "background-color", dark ? "#09111f" : "#d6e5f3");
  }

  setPaint("chile-graticule-line", "line-color", dark ? "rgba(122, 215, 240, 0.11)" : "rgba(15, 42, 68, 0.08)");
  setPaint(
    "chile-comunas-fill",
    "fill-color",
    showCc140
      ? [
          "case",
          [">", ["get", "s"], 0],
          dark ? "#1d3557" : "#cde1ee",
          ["==", ["get", "cc"], 1],
          dark ? "#172a44" : "#e2eef2",
          dark ? "#121d31" : "#f4efe6"
        ]
      : [
          "case",
          [">", ["get", "s"], 0],
          dark ? "#1d3557" : "#cde1ee",
          dark ? "#121d31" : "#f4efe6"
        ]
  );
  setPaint("chile-comunas-fill", "fill-opacity", hasRemoteStreet ? 0.34 : 0.96);
  setPaint("chile-comunas-line", "line-color", dark ? "rgba(148, 163, 184, 0.25)" : "rgba(51, 65, 85, 0.22)");
  setPaint("chile-regiones-line", "line-color", dark ? "rgba(55, 231, 255, 0.48)" : "rgba(5, 103, 124, 0.48)");
  setPaint("chile-comunas-highlight-line", "line-color", dark ? "#b8ff3c" : "#05677c");
  setPaint("chile-regiones-highlight-line", "line-color", dark ? "#37e7ff" : "#05677c");
}

function getInitialLang(): "es" | "en" {
  const params = new URLSearchParams(window.location.search);
  const q = params.get("lang");
  if (q === "en" || q === "es") return q;
  return document.documentElement.lang === "en" ? "en" : "es";
}

async function initStandalone(root: HTMLElement): Promise<void> {
  const dataUrl = root.dataset.dataUrl || "../assets/data/tesis-post5/viewer_data.json";
  const comunasUrl = root.dataset.comunasUrl || "../assets/data/tesis-post5/chile_comunas_basemap.geojson";
  const regionesUrl = root.dataset.regionesUrl || "../assets/data/tesis-post5/chile_regiones_basemap.geojson";
  const selectorUrl = root.dataset.selectorUrl || "../catastro_sii_brecha/data/chile-selector.json";

  const [dataResp, comResp, regResp] = await Promise.all([fetch(dataUrl), fetch(comunasUrl), fetch(regionesUrl)]);
  if (!dataResp.ok) throw new Error(`viewer_data HTTP ${dataResp.status}`);
  const data = (await dataResp.json()) as ViewerData;
  const comunasGeo = comResp.ok ? ((await comResp.json()) as GeoJSON.FeatureCollection) : null;
  const regionesGeo = regResp.ok ? ((await regResp.json()) as GeoJSON.FeatureCollection) : null;

  let lang: "es" | "en" = getInitialLang();
  const t = (es: string, en: string) => (lang === "es" ? es : en);
  const totalSchools = data.schools.length;

  // Build region bounds lookup from DPA regiones GeoJSON
  const regionBoundsMap = new Map<number, [[number, number], [number, number]]>();
  if (regionesGeo) {
    for (const f of regionesGeo.features) {
      const r = Number(f.properties?.r);
      const bb = f.properties?.bb as number[] | undefined;
      if (r && Array.isArray(bb) && bb.length === 4) {
        regionBoundsMap.set(r, [
          [bb[0], bb[1]],
          [bb[2], bb[3]]
        ]);
      }
    }
  }
  regionBoundsMap.set(1, TARAPACA_BOUNDS);

  // DOM bindings
  const langToggleBtn = document.getElementById("lang-toggle") as HTMLButtonElement | null;
  const themeToggleBtn = document.getElementById("theme-toggle") as HTMLButtonElement | null;
  const backArticleLink = document.getElementById("back-article-link") as HTMLAnchorElement | null;
  const heroAnnexLink = document.getElementById("hero-annex-link") as HTMLAnchorElement | null;
  const footerArticleLink = document.getElementById("footer-article-link") as HTMLAnchorElement | null;
  const footerAnnexLink = document.getElementById("footer-annex-link") as HTMLAnchorElement | null;

  const scopeBadgeEl = root.querySelector<HTMLElement>("[data-p5-scope-badge]")!;
  const countEl = root.querySelector<HTMLElement>("[data-p5-count]")!;
  const stripHost = root.querySelector<HTMLElement>("[data-p5-chile-strip]")!;
  const stripStatusEl = root.querySelector<HTMLElement>("[data-p5-strip-status]")!;
  const regSel = root.querySelector<HTMLSelectElement>("[data-p5-reg]")!;
  const comSel = root.querySelector<HTMLSelectElement>("[data-p5-com]")!;
  const rutaSel = root.querySelector<HTMLSelectElement>("[data-p5-ruta]")!;
  const gapSel = root.querySelector<HTMLSelectElement>("[data-p5-gap]")!;
  const searchIn = root.querySelector<HTMLInputElement>("[data-p5-search]")!;
  const resetBtn = root.querySelector<HTMLButtonElement>("[data-p5-reset]")!;
  const presetBtns = Array.from(root.querySelectorAll<HTMLButtonElement>("button[data-p5-preset]"));
  const layerChecks = Array.from(root.querySelectorAll<HTMLInputElement>("input[data-p5-layer]"));
  const fitSelBtn = root.querySelector<HTMLButtonElement>("[data-p5-fit-selection]")!;
  const fitChileBtn = root.querySelector<HTMLButtonElement>("[data-p5-fit-chile]")!;
  const hudEl = root.querySelector<HTMLElement>("[data-p5-hud]")!;
  const mapContainer = root.querySelector<HTMLElement>("[data-p5-map]")!;
  const detailEl = root.querySelector<HTMLElement>("[data-p5-detail]")!;
  const tableCountEl = root.querySelector<HTMLElement>("[data-p5-table-count]")!;
  const exportCsvBtn = root.querySelector<HTMLButtonElement>("[data-p5-export-csv]")!;
  const tbodyEl = root.querySelector<HTMLElement>("[data-p5-tbody]")!;
  const caveatEl = root.querySelector<HTMLElement>("[data-p5-caveat]")!;
  const sortBtns = Array.from(root.querySelectorAll<HTMLButtonElement>("button[data-p5-sort]"));

  const kpiVal = (k: string) => root.querySelector<HTMLElement>(`[data-p5-kpi="${k}"]`);
  const kpiSub = (k: string) => root.querySelector<HTMLElement>(`[data-p5-kpi-sub="${k}"]`);

  // Aggregated counts for selectors
  const regCounts = new Map<number, number>();
  const rutaCounts: Record<string, number> = { r2: 0, r3: 0, r1: 0, rural: 0, eval: 0 };
  const gapCounts = new Map<string, number>();
  const comStats = new Map<number, { cut: number; name: string; regId: number; count: number; desert: number }>();

  for (const s of data.schools) {
    regCounts.set(s.reg_id, (regCounts.get(s.reg_id) || 0) + 1);
    const rc = routeCode(s.ruta);
    rutaCounts[rc] = (rutaCounts[rc] || 0) + 1;
    gapCounts.set(s.gap_tier, (gapCounts.get(s.gap_tier) || 0) + 1);
    const cur = comStats.get(s.cut_com) || { cut: s.cut_com, name: s.com, regId: s.reg_id, count: 0, desert: 0 };
    cur.count += 1;
    if (isDayCareDesert(s)) cur.desert += 1;
    comStats.set(s.cut_com, cur);
  }

  // State
  let activePreset: PresetKey = "all";
  let selectedRbd: number | null = data.schools[0]?.rbd ?? null;
  let currentFiltered: SchoolRow[] = data.schools;
  let sortKey: SortKey = "ivco";
  let sortDir: SortDir = "desc";
  let map: maplibregl.Map | null = null;
  let mapReady = false;
  let hasRemoteStreet = false;
  let activePopup: maplibregl.Popup | null = null;
  let hoveredComunaCut: number | null = null;
  const cityLabelEls: HTMLElement[] = [];

  function populateSelectOptions(preserve = true): void {
    const prevReg = preserve ? regSel.value || "all" : "all";
    const prevCom = preserve ? comSel.value || "all" : "all";
    const prevRuta = preserve ? rutaSel.value || "all" : "all";
    const prevGap = preserve ? gapSel.value || "all" : "all";

    regSel.innerHTML = [
      `<option value="all">${esc(t("Todas las regiones (16)", "All regions (16)"))}</option>`,
      ...REGIONS_ORDER.map(
        ([id, esName, enName]) =>
          `<option value="${id}">${esc(lang === "es" ? esName : enName)} (${regCounts.get(id) || 0})</option>`
      )
    ].join("");
    regSel.value = prevReg;

    populateCommuneSelect(prevCom);

    rutaSel.innerHTML = [
      `<option value="all">${esc(t(`Todas las rutas (${totalSchools})`, `All pathways (${totalSchools})`))}</option>`,
      `<option value="r2">${esc(shortRouteLabel("r2", lang))} (${rutaCounts.r2})</option>`,
      `<option value="r3">${esc(shortRouteLabel("r3", lang))} (${rutaCounts.r3})</option>`,
      `<option value="r1">${esc(shortRouteLabel("r1", lang))} (${rutaCounts.r1})</option>`,
      `<option value="rural">${esc(shortRouteLabel("rural", lang))} (${rutaCounts.rural})</option>`,
      `<option value="eval">${esc(shortRouteLabel("eval", lang))} (${rutaCounts.eval})</option>`
    ].join("");
    rutaSel.value = prevRuta;

    const desertTotal =
      (gapCounts.get("Sin cobertura diurna cercana en Chile Cuida 140") || 0) +
      (gapCounts.get("Sin cobertura diurna cercana fuera de Chile Cuida 140") || 0);
    gapSel.innerHTML = [
      `<option value="all">${esc(t("Todas las brechas", "All care gaps"))}</option>`,
      `<option value="__desert__">${esc(t(`Sin cobertura diurna cercana (${desertTotal})`, `All without nearby day-care (${desertTotal})`))}</option>`,
      ...CARE_GAP_TIERS.map(
        (tier) => `<option value="${esc(tier)}">${esc(translateGapTier(tier, lang))} (${gapCounts.get(tier) || 0})</option>`
      )
    ].join("");
    gapSel.value = prevGap;
  }

  function populateCommuneSelect(preferred = "all"): void {
    const regFilter = regSel.value;
    const list = Array.from(comStats.values())
      .filter((c) => regFilter === "all" || String(c.regId) === regFilter)
      .sort((a, b) => a.name.localeCompare(b.name, "es-CL"));

    comSel.innerHTML = [
      `<option value="all">${esc(
        list.length > 0
          ? t(`Todas las comunas (${list.length})`, `All municipalities (${list.length})`)
          : t("Sin comunas priorizadas", "No shortlisted municipalities")
      )}</option>`,
      ...list.map((c) => `<option value="${c.cut}">${esc(c.name)} (${c.count})</option>`)
    ].join("");

    if (preferred !== "all" && list.some((c) => String(c.cut) === preferred)) {
      comSel.value = preferred;
    } else {
      comSel.value = "all";
    }
  }

  function renderGlossaryAccordion(): void {
    const host = root.querySelector<HTMLElement>("[data-vc-glossary-list]");
    if (!host) return;
    host.innerHTML = Object.values(GLOSSARY)
      .map(
        (entry) => `<dl class="vc-glossary-item">
          <dt>${esc(entry.title[lang])}</dt>
          <dd>${esc(entry.def[lang])}<span class="vc-glossary-ex">${esc(entry.ex[lang])}</span></dd>
        </dl>`
      )
      .join("");
  }

  // Global accessible ⓘ popover (never clipped by overflow containers, bottom sheet on mobile)
  const glossPopover = document.getElementById("vc-gloss-popover");
  const glossBackdrop = document.getElementById("vc-gloss-backdrop");
  const glossTitleEl = document.getElementById("vc-gloss-title");
  const glossDefEl = document.getElementById("vc-gloss-def");
  const glossExEl = document.getElementById("vc-gloss-ex");
  const glossCloseBtn = document.getElementById("vc-gloss-close") as HTMLButtonElement | null;
  let activeGlossBtn: HTMLButtonElement | null = null;
  let activeGlossKey: string | null = null;

  const bgLandmarks = Array.from(document.querySelectorAll<HTMLElement>("body > header, body > main, body > footer"));
  const setBackgroundInert = (on: boolean) => {
    for (const el of bgLandmarks) {
      if ("inert" in el) (el as HTMLElement & { inert: boolean }).inert = on;
    }
  };

  function positionGlossPopover(trigger: HTMLElement): void {
    if (!glossPopover || glossPopover.hidden) return;
    if (window.innerWidth <= 720) {
      glossPopover.style.top = "";
      glossPopover.style.left = "";
      glossPopover.setAttribute("aria-modal", "true");
      setBackgroundInert(true);
      return;
    }
    glossPopover.setAttribute("aria-modal", "false");
    setBackgroundInert(false);
    const r = trigger.getBoundingClientRect();
    if (r.bottom < 0 || r.top > window.innerHeight) {
      closeGloss(false);
      return;
    }
    const popRect = glossPopover.getBoundingClientRect();
    const pw = popRect.width || 350;
    const ph = Math.min(popRect.height || 170, window.innerHeight - 24);
    const pad = 12;
    let left = r.left + r.width / 2 - pw / 2;
    left = Math.max(pad, Math.min(window.innerWidth - pw - pad, left));
    let top = r.bottom + 8;
    if (top + ph > window.innerHeight - pad) {
      top = r.top - ph - 8;
    }
    top = Math.max(pad, Math.min(window.innerHeight - ph - pad, top));
    glossPopover.style.left = `${Math.round(left)}px`;
    glossPopover.style.top = `${Math.round(top)}px`;
  }

  function closeGloss(restoreFocus = false): void {
    if (!glossPopover) return;
    const prev = activeGlossBtn;
    glossPopover.hidden = true;
    glossPopover.setAttribute("aria-modal", "false");
    setBackgroundInert(false);
    if (glossBackdrop) glossBackdrop.hidden = true;
    if (prev) prev.setAttribute("aria-expanded", "false");
    activeGlossBtn = null;
    activeGlossKey = null;
    if (restoreFocus && prev && document.contains(prev)) prev.focus();
  }

  function openGloss(key: string, trigger: HTMLButtonElement): void {
    if (!glossPopover || !glossTitleEl || !glossDefEl || !glossExEl) return;
    const entry = GLOSSARY[key];
    if (!entry) return;
    if (activeGlossBtn === trigger && !glossPopover.hidden) {
      closeGloss(true);
      return;
    }
    if (activeGlossBtn) activeGlossBtn.setAttribute("aria-expanded", "false");
    activeGlossBtn = trigger;
    activeGlossKey = key;
    trigger.setAttribute("aria-expanded", "true");
    glossTitleEl.textContent = entry.title[lang];
    glossDefEl.textContent = entry.def[lang];
    glossExEl.textContent = entry.ex[lang];
    if (glossCloseBtn) {
      glossCloseBtn.setAttribute("aria-label", t("Cerrar definición", "Close definition"));
    }
    glossPopover.hidden = false;
    if (glossBackdrop) glossBackdrop.hidden = window.innerWidth > 720;
    positionGlossPopover(trigger);
    glossPopover.focus({ preventScroll: true });
  }

  document.addEventListener("click", (ev) => {
    const target = ev.target as HTMLElement | null;
    const btn = target?.closest<HTMLButtonElement>(".vc-gloss-btn[data-vc-gloss]");
    if (btn) {
      ev.preventDefault();
      ev.stopPropagation();
      openGloss(btn.dataset.vcGloss || "", btn);
      return;
    }
    if (glossPopover && !glossPopover.hidden && target && !glossPopover.contains(target)) {
      closeGloss(false);
    }
  });
  glossCloseBtn?.addEventListener("click", () => closeGloss(true));
  glossBackdrop?.addEventListener("click", () => closeGloss(true));
  document.addEventListener("keydown", (ev) => {
    if (!glossPopover || glossPopover.hidden) return;
    if (ev.key === "Escape") {
      ev.preventDefault();
      closeGloss(true);
      return;
    }
    if (ev.key === "Tab" && window.innerWidth <= 720 && glossCloseBtn) {
      ev.preventDefault();
      glossCloseBtn.focus();
    }
  });
  window.addEventListener("resize", () => {
    if (activeGlossBtn && glossPopover && !glossPopover.hidden) {
      if (glossBackdrop) glossBackdrop.hidden = window.innerWidth > 720;
      positionGlossPopover(activeGlossBtn);
    }
  });
  window.addEventListener(
    "scroll",
    () => {
      if (activeGlossBtn && glossPopover && !glossPopover.hidden && window.innerWidth > 720) {
        positionGlossPopover(activeGlossBtn);
      }
    },
    { passive: true }
  );

  // Unified single-source active-section highlight for sticky .story-tabs (01..04)
  function initStoryTabs(): void {
    const tabLinks = Array.from(root.querySelectorAll<HTMLAnchorElement>("[data-p5-story-tabs] a[data-tab-target]"));
    if (tabLinks.length === 0) return;
    const sections = tabLinks
      .map((a) => ({ link: a, id: a.dataset.tabTarget || "", el: document.getElementById(a.dataset.tabTarget || "") }))
      .filter((x): x is { link: HTMLAnchorElement; id: string; el: HTMLElement } => x.el !== null);

    const setActiveTab = (activeId: string) => {
      for (const item of sections) {
        const on = item.id === activeId;
        item.link.classList.toggle("is-active", on);
        if (on) item.link.setAttribute("aria-current", "location");
        else item.link.removeAttribute("aria-current");
      }
    };

    for (const item of sections) {
      item.link.addEventListener("click", () => setActiveTab(item.id));
    }

    let rafId = 0;
    const updateByScroll = () => {
      rafId = 0;
      const marker = window.scrollY + 140;
      const ordered = [...sections].sort((a, b) => a.el.offsetTop - b.el.offsetTop);
      let current = ordered[0].id;
      for (const item of ordered) {
        if (item.el.offsetTop <= marker) current = item.id;
      }
      setActiveTab(current);
    };
    const scheduleUpdate = () => {
      if (!rafId) rafId = window.requestAnimationFrame(updateByScroll);
    };

    window.addEventListener("scroll", scheduleUpdate, { passive: true });
    window.addEventListener("resize", scheduleUpdate, { passive: true });
    updateByScroll();
  }

  function applyStaticI18n(): void {
    const dict = I18N[lang];
    document.documentElement.lang = lang;
    document.title =
      lang === "es"
        ? "Escuelas públicas con baja de matrícula y cuidados en Chile · 3 Cucharadas"
        : "Public school enrollment decline and care supply in Chile · 3 Cucharadas";
    document.querySelectorAll<HTMLElement>("[data-i18n]").forEach((el) => {
      const k = el.dataset.i18n;
      if (k && dict[k]) el.textContent = dict[k];
    });
    document.querySelectorAll<HTMLElement>("[data-i18n-html]").forEach((el) => {
      const k = el.dataset.i18nHtml;
      if (k && dict[k]) el.innerHTML = dict[k];
    });
    searchIn.placeholder =
      lang === "es" ? "Ej. Cañete, 8488, Valdivia…" : "e.g. Cañete, 8488, Metropolitan…";
    if (langToggleBtn) {
      langToggleBtn.textContent = lang === "es" ? "EN" : "ES";
      langToggleBtn.setAttribute(
        "aria-label",
        lang === "es" ? "Switch language to English" : "Cambiar idioma a español"
      );
    }
    const postPath =
      lang === "es"
        ? "../datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/"
        : "../en/datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/";
    const annexPath =
      lang === "es"
        ? "../datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/anexo-metodologico/"
        : "../en/datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/anexo-metodologico/";
    if (backArticleLink) backArticleLink.href = postPath;
    if (footerArticleLink) footerArticleLink.href = postPath;
    if (heroAnnexLink) heroAnnexLink.href = annexPath;
    if (footerAnnexLink) footerAnnexLink.href = annexPath;
    caveatEl.textContent = data.caveats[lang];
    renderGlossaryAccordion();
    document.querySelectorAll<HTMLButtonElement>(".vc-gloss-btn[data-vc-gloss]").forEach((btn) => {
      const entry = GLOSSARY[btn.dataset.vcGloss || ""];
      if (entry) {
        btn.setAttribute("aria-label", lang === "es" ? `Definición de ${entry.title.es}` : `Definition of ${entry.title.en}`);
      }
    });
    const storyNav = root.querySelector<HTMLElement>("[data-p5-story-tabs]");
    if (storyNav) storyNav.setAttribute("aria-label", t("Secciones del visor", "Explorer sections"));
    if (activeGlossKey && activeGlossBtn && glossPopover && !glossPopover.hidden) {
      const entry = GLOSSARY[activeGlossKey];
      if (entry && glossTitleEl && glossDefEl && glossExEl) {
        glossTitleEl.textContent = entry.title[lang];
        glossDefEl.textContent = entry.def[lang];
        glossExEl.textContent = entry.ex[lang];
      }
    }
  }

  function state(): FilterState {
    return {
      regId: regSel.value || "all",
      comunaCut: comSel.value || "all",
      rutaKey: rutaSel.value || "all",
      gapTier: gapSel.value || "all",
      query: searchIn.value,
      onlyChileCuida: false,
      onlyNoCediam: false,
      preset: activePreset
    };
  }

  function hasActiveFilter(st: FilterState): boolean {
    return (
      st.regId !== "all" ||
      (st.comunaCut !== undefined && st.comunaCut !== "all") ||
      st.rutaKey !== "all" ||
      st.gapTier !== "all" ||
      st.query.trim() !== "" ||
      (st.preset !== undefined && st.preset !== "all")
    );
  }

  function syncUrlParams(): void {
    try {
      const url = new URL(window.location.href);
      const st = state();
      const setOrDel = (k: string, val: string, def = "all") => {
        if (val && val !== def) url.searchParams.set(k, val);
        else url.searchParams.delete(k);
      };
      setOrDel("lang", lang, "es");
      setOrDel("region", st.regId, "all");
      setOrDel("comuna", st.comunaCut || "all", "all");
      setOrDel("ruta", st.rutaKey, "all");
      setOrDel("gap", st.gapTier === "__desert__" ? "desert" : st.gapTier, "all");
      setOrDel("preset", st.preset || "all", "all");
      window.history.replaceState({}, "", url.toString());
    } catch {
      // Ignore history restrictions
    }
  }

  function applyQueryParamsOnBoot(): number | null {
    const params = new URLSearchParams(window.location.search);
    const reg = params.get("region");
    if (reg && Array.from(regSel.options).some((o) => o.value === reg)) {
      regSel.value = reg;
      populateCommuneSelect("all");
    }
    const com = params.get("comuna");
    if (com && Array.from(comSel.options).some((o) => o.value === com)) {
      comSel.value = com;
    }
    const ruta = params.get("ruta");
    if (ruta && ["r1", "r2", "r3", "rural", "eval"].includes(ruta)) {
      rutaSel.value = ruta;
    }
    const gap = params.get("gap");
    if (gap === "desert") {
      gapSel.value = "__desert__";
    } else if (gap && CARE_GAP_TIERS.includes(gap as (typeof CARE_GAP_TIERS)[number])) {
      gapSel.value = gap;
    }
    const preset = params.get("preset") as PresetKey | null;
    if (preset && ["all", "desert", "s5", "p4a7", "rural", "noced"].includes(preset)) {
      activePreset = preset;
    }
    const rbdParam = params.get("rbd");
    return rbdParam && /^\d+$/.test(rbdParam) ? Number(rbdParam) : null;
  }

  function closeActivePopup(): void {
    if (activePopup) {
      activePopup.remove();
      activePopup = null;
    }
  }

  function updatePresetButtons(): void {
    for (const btn of presetBtns) {
      const p = (btn.dataset.p5Preset || "all") as PresetKey;
      btn.setAttribute("aria-pressed", p === activePreset ? "true" : "false");
    }
  }

  function updateKpis(rows: SchoolRow[]): void {
    const n = rows.length;
    const seats = sumProxySeatsRounded(rows);
    const r2 = rows.filter((s) => routeCode(s.ruta) === "r2").length;
    const r1 = rows.filter((s) => routeCode(s.ruta) === "r1").length;
    const r3 = rows.filter((s) => routeCode(s.ruta) === "r3").length;
    const transfer = r1 + r3;
    const rural = rows.filter((s) => routeCode(s.ruta) === "rural").length;
    const desertCc = rows.filter((s) => s.gap_tier === "Sin cobertura diurna cercana en Chile Cuida 140").length;
    const desertOut = rows.filter((s) => s.gap_tier === "Sin cobertura diurna cercana fuera de Chile Cuida 140").length;
    const desert = desertCc + desertOut;
    const s5Rows = rows.filter((s) => isS5NoSafeguard(s));
    const s5R1 = s5Rows.filter((s) => routeCode(s.ruta) === "r1").length;
    const s5R3 = s5Rows.filter((s) => routeCode(s.ruta) === "r3").length;
    const activeRegs = new Set(rows.map((s) => s.reg_id)).size;

    const pct = (part: number, denom: number) => (denom > 0 ? fmtPct((100 * part) / denom, lang, 1) : "0 %");

    const setEl = (el: HTMLElement | null, val: string) => {
      if (el) el.textContent = val;
    };

    setEl(kpiVal("schools"), fmtInt(n, lang));
    setEl(
      kpiSub("schools"),
      lang === "es"
        ? `de ${totalSchools} priorizadas · ${activeRegs} ${activeRegs === 1 ? "región" : "regiones"} con casos`
        : `of ${totalSchools} shortlisted · ${activeRegs} ${activeRegs === 1 ? "region" : "regions"} with cases`
    );
    setEl(kpiVal("seats"), fmtInt(seats, lang));
    setEl(kpiVal("r2"), fmtInt(r2, lang));
    setEl(kpiSub("r2"), `${pct(r2, n)} · ${t("escuela-complejo", "school-complex")}`);
    setEl(kpiVal("transfer"), fmtInt(transfer, lang));
    setEl(kpiSub("transfer"), `${r1} ${t("Ruta 1", "Route 1")} · ${r3} ${t("Ruta 3", "Route 3")}`);
    setEl(kpiVal("rural"), fmtInt(rural, lang));
    setEl(kpiSub("rural"), `${pct(rural, n)} · ${t("co-uso comunitario", "community co-use")}`);
    setEl(kpiVal("desert"), fmtInt(desert, lang));
    setEl(
      kpiSub("desert"),
      lang === "es" ? `${desertCc} en Chile Cuida 140 · ${desertOut} fuera` : `${desertCc} in Chile Cuida 140 · ${desertOut} outside`
    );
    setEl(kpiVal("s5"), fmtInt(s5Rows.length, lang));
    setEl(
      kpiSub("s5"),
      lang === "es"
        ? `de ${transfer} en Rutas 1 y 3 (${s5R1} R1 · ${s5R3} R3)`
        : `of ${transfer} in Routes 1 & 3 (${s5R1} R1 · ${s5R3} R3)`
    );

    const st = state();
    if (st.comunaCut && st.comunaCut !== "all") {
      const c = comStats.get(Number(st.comunaCut));
      scopeBadgeEl.textContent = c
        ? `${t("Comuna", "Municipality")}: ${c.name} · ${translateRegion(c.regId, "", lang)}`
        : t("Selección filtrada", "Filtered selection");
    } else if (st.regId !== "all") {
      const regEntry = REGIONS_ORDER.find(([id]) => String(id) === st.regId);
      scopeBadgeEl.textContent = regEntry
        ? `${t("Región", "Region")}: ${lang === "es" ? regEntry[1] : regEntry[2]}`
        : t("Selección filtrada", "Filtered selection");
    } else if (hasActiveFilter(st)) {
      scopeBadgeEl.textContent = t("Selección filtrada · escala nacional", "Filtered selection · national scope");
    } else {
      scopeBadgeEl.textContent = t("Nivel nacional · 16 regiones (15 con casos)", "National scope · 16 regions (15 with cases)");
    }
  }

  // Build interactive Chile SVG strip
  function syncChileStripHighlight(): void {
    const st = state();
    const activeReg = st.regId !== "all" ? Number(st.regId) : null;
    const activeCom = st.comunaCut && st.comunaCut !== "all" ? Number(st.comunaCut) : null;
    stripHost.querySelectorAll<SVGPathElement>("path.chile-feature").forEach((pathEl) => {
      const cut = Number(pathEl.dataset.cut);
      const reg = Number(pathEl.dataset.reg);
      const isSelectedCom = activeCom !== null && cut === activeCom;
      const isSelectedReg = activeReg !== null && reg === activeReg;
      const isDimmed = (activeReg !== null && !isSelectedReg) || (activeCom !== null && !isSelectedCom);
      pathEl.classList.toggle("selected-commune", isSelectedCom);
      pathEl.classList.toggle("selected-region", isSelectedReg && !isSelectedCom);
      pathEl.classList.toggle("dimmed", isDimmed);
    });
  }

  async function initChileStrip(): Promise<void> {
    try {
      const resp = await fetch(selectorUrl);
      if (!resp.ok) return;
      const payload = (await resp.json()) as SelectorPayload;
      const regByCut = new Map<number, number>();
      if (comunasGeo) {
        for (const f of comunasGeo.features) {
          regByCut.set(Number(f.properties?.c), Number(f.properties?.r));
        }
      }
      const svgNS = "http://www.w3.org/2000/svg";
      const svg = document.createElementNS(svgNS, "svg");
      svg.setAttribute("viewBox", payload.viewBox);
      svg.setAttribute("class", "chile-selector-map");
      svg.setAttribute("role", "img");
      svg.setAttribute("aria-label", t("Mapa horizontal de comunas de Chile", "Horizontal map of Chilean municipalities"));

      for (const feat of payload.features) {
        const cut = Number(feat.code);
        const info = comStats.get(cut);
        const reg = info?.regId || regByCut.get(cut) || 0;
        const p = document.createElementNS(svgNS, "path");
        p.setAttribute("d", feat.d);
        p.dataset.cut = String(cut);
        p.dataset.reg = String(reg);
        p.dataset.name = feat.comuna;
        const cls = ["chile-feature"];
        if (info && info.desert > 0) cls.push("has-desert");
        else if (info && info.count > 0) cls.push("has-schools");
        p.setAttribute("class", cls.join(" "));

        const titleEl = document.createElementNS(svgNS, "title");
        titleEl.textContent = info
          ? `${feat.comuna} (${feat.region}): ${info.count} ${t("escuelas priorizadas", "shortlisted schools")}`
          : `${feat.comuna} (${feat.region}): 0`;
        p.appendChild(titleEl);

        p.addEventListener("mouseenter", () => {
          stripStatusEl.textContent = info
            ? `${feat.comuna} · ${info.count} ${t("escuelas", "schools")}${info.desert > 0 ? ` · ${info.desert} ${t("sin cob. diurna", "no day-care")}` : ""}`
            : `${feat.comuna} · 0 ${t("priorizadas", "shortlisted")}`;
        });

        if (info && info.count > 0) {
          p.setAttribute("tabindex", "0");
          const activate = () => {
            regSel.value = String(info.regId);
            populateCommuneSelect(String(cut));
            comSel.value = String(cut);
            applyFilters(true);
          };
          p.addEventListener("click", activate);
          p.addEventListener("keydown", (ev) => {
            if (ev.key === "Enter" || ev.key === " ") {
              ev.preventDefault();
              activate();
            }
          });
        }
        svg.appendChild(p);
      }

      stripHost.innerHTML = "";
      stripHost.appendChild(svg);
      stripStatusEl.textContent = t("Cian/ámbar = comunas con escuelas · clic para filtrar", "Cyan/amber = shortlisted communes · click to filter");
      syncChileStripHighlight();
    } catch {
      stripHost.innerHTML = `<p class="hint" style="margin:0;">${esc(t("Selector gráfico no disponible; usa los filtros de abajo.", "Graphic strip unavailable; use selectors below."))}</p>`;
    }
  }

  function renderDetail(s: SchoolRow | undefined): void {
    if (!s) {
      const st = state();
      const isTarapaca = st.regId === "1";
      const emptyMsg = isTarapaca
        ? t(
            "Tarapacá registra 0 escuelas públicas críticas ni casos borde (verificado sobre 42 elegibles; 3 críticas particulares subvencionadas en agregado).",
            "Tarapacá records 0 critical or edge-case public schools (verified across 42 eligible schools; 3 critical private-subsidized schools in aggregate)."
          )
        : t("Sin establecimientos que cumplan todos los filtros activos.", "No schools match all active filters.");
      detailEl.innerHTML = `
        <span class="detail-kicker">${esc(t("Sin coincidencias", "No matches"))}</span>
        <h3 class="detail-title">${esc(isTarapaca ? "Tarapacá (0)" : t("Selección vacía", "Empty selection"))}</h3>
        <p class="detail-meta">${esc(emptyMsg)}</p>
        <button type="button" class="map-btn" data-p5-inline-reset>${esc(t("Restablecer filtros", "Reset filters"))}</button>
      `;
      detailEl.querySelector<HTMLButtonElement>("[data-p5-inline-reset]")?.addEventListener("click", resetAllFilters);
      return;
    }

    const rc = routeCode(s.ruta);
    const transfer = isTransferRoute(s.ruta);
    const pubRec = isPublicReceiver(s);
    const s5Flag = isS5NoSafeguard(s);
    const walkPart = s.min_walk !== null ? ` · ${fmtNum(s.min_walk, lang, 0)} min ${t("a pie", "walk")}` : "";
    const valDist =
      s.km_val !== null
        ? `${fmtNum(s.km_val, lang, 2)} km (${fmtNum(s.min_auto, lang, 0)} min ${t("auto", "drive")}${walkPart})`
        : s.rural === 1
          ? t("Sin enlace vial terrestre (aislada / isla)", "No land road link (isolated / island)")
          : t("Referencia fuera de radio operativo (> 60 km)", "Reference outside operational radius (> 60 km)");

    const badges: Array<{ text: string; cls: string }> = [
      { text: shortRouteLabel(rc, lang), cls: `badge--${rc}` }
    ];
    if (s5Flag) {
      badges.push({ text: t("S5 · Receptora pública sin resguardo", "S5 · Public receiver, no safeguard"), cls: "badge--safe" });
    }
    if (s.tier_h.toLowerCase().includes("borde")) {
      badges.push({ text: t("Caso borde", "Edge case"), cls: "badge--warn" });
    } else if (s.tier_h.toLowerCase().includes("planta fija")) {
      badges.push({ text: t("Resguardo: planta fija", "Safeguard: fixed staff"), cls: "badge--warn" });
    }
    if (s.p4a7) badges.push({ text: t("Resguardo: Programa 4 a 7", "Safeguard: 4-to-7 Program"), cls: "badge--warn" });
    if (s.pie_pct !== undefined && s.pie_pct >= 40) {
      badges.push({
        text: `${t("Resguardo PIE", "Safeguard: PIE")} ${fmtPct(s.pie_pct, lang, 1)}`,
        cls: "badge--warn"
      });
    }
    if (s.near_thresh) badges.push({ text: t("Banda ±10 % umbral 5 km", "±10% 5 km cutoff band"), cls: "badge--muted" });
    if (s.cc140) badges.push({ text: "Chile Cuida 140", cls: "badge--safe" });
    if (s.rural === 1) badges.push({ text: "Rural", cls: "badge--muted" });

    const regLabel = translateRegion(s.reg_id, s.reg, lang);
    const depeLabel = translateDepe(s.depe, lang);
    const recDepeLabel = s.rec_depe ? translateDepe(s.rec_depe, lang) : "—";
    const gapLabel = translateGapTier(s.gap_tier, lang);
    const ivcoPct = Math.max(4, Math.min(100, Number(s.ivco || 0)));

    const recHeading = transfer
      ? t("Receptora verificada (Valhalla)", "Verified receiver (Valhalla)")
      : t("Referencia más cercana (sin traslado)", "Nearest reference (no transfer)");

    const censoHtml =
      s.censo_sup || s.ratio_65 === null
        ? `${esc(t("N/D (secreto INE)", "N/A (INE secrecy)"))}${
            s.zl_ratio_60 !== null && s.zl_ratio_60 !== undefined
              ? `<span class="detail-sub">${esc(`Zona/loc. 60+ / 6–17: ${fmtNum(s.zl_ratio_60, lang, 2)}`)}</span>`
              : ""
          }`
        : `${fmtNum(s.ratio_65, lang, 2)} · ${fmtPct(s.parv_cov, lang, 1)}`;

    detailEl.innerHTML = `
      <div>
        <span class="detail-kicker">${esc(t("Ficha territorial", "Campus profile"))} · RBD ${esc(s.rbd)}</span>
        <h3 class="detail-title">${esc(s.nom)}</h3>
        <div class="detail-meta">${esc(s.com)}, ${esc(regLabel)} · ${esc(depeLabel)}</div>
      </div>
      <div class="badge-row">
        ${badges.map((b) => `<span class="badge ${b.cls}">${esc(b.text)}</span>`).join("")}
      </div>
      <div class="ivco-box">
        <div class="ivco-head">
          <span class="metric-label-row" style="width:auto;gap:6px;"><span>${esc(t("Índice IVCO", "IVCO score"))}</span><button type="button" class="vc-gloss-btn" data-vc-gloss="ivco" aria-controls="vc-gloss-popover" aria-label="${esc(t("Definición de IVCO", "IVCO definition"))}" aria-expanded="false">ⓘ</button></span>
          <strong>${fmtNum(s.ivco, lang, 1)} / 100</strong>
        </div>
        <div class="ivco-track" aria-hidden="true"><div class="ivco-fill" style="width:${ivcoPct}%"></div></div>
        <div class="ivco-scale">
          <span>p50: ${fmtNum(12.8, lang, 1)}</span>
          <span>p75: ${fmtNum(22.3, lang, 1)}</span>
          <span>p95: ${fmtNum(39.7, lang, 1)}</span>
        </div>
      </div>
      <dl class="detail-kv">
        <div class="detail-kv-row">
          <dt>${esc(t("Trayectoria Top-3 → 2026 · Cupos proxy", "Top-3 mean → 2026 · Proxy seats"))}</dt>
          <dd>${fmtNum(s.peak_mat, lang, 0)} → ${fmtInt(s.mat_26, lang)} (${fmtPct(s.d_mat_pct, lang, 1)}) · ${fmtInt(s.seats, lang)} ${esc(t("cupos", "seats"))}</dd>
        </div>
        <div class="detail-kv-row">
          <dt>${esc(recHeading)}</dt>
          <dd>${esc(s.rec_nom || "—")}${
            s.rec_rbd
              ? `<span class="detail-sub">RBD ${esc(s.rec_rbd)} · ${esc(recDepeLabel)}${
                  transfer ? ` · ${esc(pubRec ? t("Receptora pública", "Public receiver") : t("No pública (subv./deleg.)", "Non-public receiver"))}` : ""
                }</span>`
              : ""
          }</dd>
        </div>
        <div class="detail-kv-row">
          <dt>${esc(t("Distancia vial Valhalla", "Valhalla road distance"))}</dt>
          <dd>${esc(valDist)}</dd>
        </div>
        <div class="detail-kv-row">
          <dt>${esc(t("Brecha operativa de cuidados (2023–2024)", "Operating care gap (2023–2024)"))}</dt>
          <dd>${esc(gapLabel)}</dd>
        </div>
        <div class="detail-kv-row">
          <dt>${esc(t("CEDIAM cercano (línea recta)", "Nearest CEDIAM (straight-line)"))}</dt>
          <dd>${fmtNum(s.d_cediam, lang, 1)} km (${s.com_cediam} ${esc(t("en comuna", "in mun."))})<span class="detail-sub">${esc(s.n_cediam || "—")}</span></dd>
        </div>
        <div class="detail-kv-row">
          <dt>${esc(t("ELEAM cercano (línea recta)", "Nearest ELEAM (straight-line)"))}</dt>
          <dd>${fmtNum(s.d_eleam, lang, 1)} km (${s.com_eleam} ${esc(t("en comuna", "in mun."))})<span class="detail-sub">${esc(s.n_eleam || "—")}</span></dd>
        </div>
        <div class="detail-kv-row">
          <dt>${esc(t("CCCP en cartera · Demografía Censo 2024", "Pipeline CCCP · 2024 Census"))}</dt>
          <dd>${fmtNum(s.d_cccp, lang, 1)} km${s.com_cccp > 0 ? ` (${s.com_cccp} ${esc(t("en comuna", "in mun."))})` : ""}<span class="detail-sub">${esc(t("65+/6–17 · Cob. 0–3:", "65+/6–17 · 0–3 cov.:"))} ${censoHtml}</span></dd>
        </div>
      </dl>
      ${(() => {
        const b = s.bip;
        const head = `<div class="bip-box__head"><span>${esc(t("Cartera comunal BIP 2024–2027 (nov. 2026)", "Municipal BIP pipeline 2024–2027 (Nov. 2026)"))}</span><button type="button" class="vc-gloss-btn" data-vc-gloss="bip-2026" aria-controls="vc-gloss-popover" aria-label="${esc(t("Definición de cartera BIP 2024–2027", "Definition of 2024–2027 BIP pipeline"))}" aria-expanded="false">ⓘ</button></div>`;
        if (!b || b.total === 0) {
          return `<div class="bip-box">${head}<p class="bip-box__empty">${esc(t("Sin iniciativas BIP RS/financiadas de ELEAM, CEDIAM, CVT ni jardines infantiles en esta comuna (2024–2027).", "No RS/funded BIP initiatives for ELEAM, CEDIAM, CVT, or nurseries in this municipality (2024–2027)."))}</p></div>`;
        }
        const chips: string[] = [];
        if (b.eleam > 0) chips.push(`ELEAM: ${b.eleam}`);
        if (b.cediam > 0) chips.push(`CEDIAM: ${b.cediam}`);
        if (b.cvt + b.cam > 0) chips.push(`${t("CVT/Centro AM", "CVT/Senior hub")}: ${b.cvt + b.cam}`);
        if (b.jar > 0) {
          chips.push(
            lang === "es"
              ? `Jardines/Salas cuna: ${b.jar} (${b.jar_new} nueva cap.)`
              : `Nurseries: ${b.jar} (${b.jar_new} new cap.)`
          );
        }
        const itemsHtml = b.top
          .map((it) => {
            const st = it.ejec ? t("Ejecución", "Execution") : t("Diseño", "Design");
            return `<li><strong>BIP ${esc(it.code)}</strong> (${esc(st)}): ${esc(it.nom)}</li>`;
          })
          .join("");
        return `<div class="bip-box">${head}<div class="bip-box__counts">${chips.map((c) => `<span class="bip-chip">${esc(c)}</span>`).join("")}</div><ul class="bip-box__list">${itemsHtml}</ul></div>`;
      })()}
    `;
  }

  function updateSortHeaders(): void {
    for (const btn of sortBtns) {
      const k = btn.dataset.p5Sort as SortKey;
      const th = btn.closest("th");
      const ind = btn.querySelector<HTMLElement>(".sort-ind");
      if (k === sortKey) {
        if (th) th.setAttribute("aria-sort", sortDir === "asc" ? "ascending" : "descending");
        if (ind) ind.textContent = sortDir === "asc" ? "▲" : "▼";
      } else {
        if (th) th.setAttribute("aria-sort", "none");
        if (ind) ind.textContent = "";
      }
    }
  }

  function renderTable(rows: SchoolRow[]): void {
    tableCountEl.textContent =
      lang === "es"
        ? `${rows.length} ${rows.length === 1 ? "escuela" : "escuelas"}`
        : `${rows.length} ${rows.length === 1 ? "school" : "schools"}`;
    if (rows.length === 0) {
      tbodyEl.innerHTML = `<tr><td colspan="9" class="empty-cell">${esc(t("Sin establecimientos para el filtro actual.", "No schools match the current filter."))}</td></tr>`;
      return;
    }
    tbodyEl.innerHTML = rows
      .map((s) => {
        const rc = routeCode(s.ruta);
        const isSel = s.rbd === selectedRbd;
        const regLabel = translateRegion(s.reg_id, s.reg, lang);
        return `<tr data-rbd="${esc(s.rbd)}" class="${isSel ? "is-selected" : ""}">
          <td><button type="button" class="row-link-btn" data-rbd="${esc(s.rbd)}" aria-current="${isSel ? "true" : "false"}"><strong>${esc(s.nom)}</strong><small>RBD ${esc(s.rbd)} · ${esc(translateDepe(s.depe, lang))}</small></button></td>
          <td>${esc(s.com)}<span class="detail-sub">${esc(regLabel)}</span></td>
          <td class="is-num"><strong>${fmtNum(s.ivco, lang, 1)}</strong></td>
          <td class="is-num">${fmtInt(s.seats, lang)}</td>
          <td class="is-num">${fmtInt(s.mat_26, lang)}</td>
          <td><span class="swatch swatch--${rc}" style="margin-right:6px;vertical-align:-1px;"></span>${esc(shortRouteLabel(rc, lang))}</td>
          <td class="is-num">${fmtNum(s.d_cediam, lang, 1)}</td>
          <td class="is-num">${fmtNum(s.d_eleam, lang, 1)}</td>
          <td>${s.cc140 ? t("Sí", "Yes") : "No"}</td>
        </tr>`;
      })
      .join("");
  }

  function updateMapHighlights(): void {
    if (!map || !mapReady) return;
    const st = state();
    if (map.getLayer("p5-selected-layer")) {
      map.setFilter("p5-selected-layer", ["==", ["get", "rbd"], selectedRbd ?? -1]);
    }
    if (map.getLayer("p5-selected-arc-layer")) {
      map.setFilter("p5-selected-arc-layer", ["==", ["get", "rbd"], selectedRbd ?? -1]);
    }
    const selRow = currentFiltered.find((x) => x.rbd === selectedRbd);
    const recSrc = map.getSource("p5-selected-receiver") as maplibregl.GeoJSONSource | undefined;
    if (recSrc) recSrc.setData(buildSelectedReceiverGeoJSON(selRow));

    if (map.getLayer("chile-regiones-highlight-line")) {
      const activeReg = st.regId !== "all" ? Number(st.regId) : -1;
      map.setFilter("chile-regiones-highlight-line", ["==", ["get", "r"], activeReg]);
    }
    if (map.getLayer("chile-comunas-highlight-line")) {
      const targetCut =
        hoveredComunaCut ?? (st.comunaCut && st.comunaCut !== "all" ? Number(st.comunaCut) : selRow?.cut_com ?? -1);
      map.setFilter("chile-comunas-highlight-line", ["==", ["get", "c"], targetCut]);
    }
  }

  function applyThemeToMap(): void {
    if (!map || !mapReady) return;
    const dark = isDarkTheme();
    const pal = routePalette();
    const cc140Chk = layerChecks.find((c) => c.dataset.p5Layer === "cc140");
    applyVectorBasemapTheme(map, dark, hasRemoteStreet, cc140Chk ? cc140Chk.checked : true);

    if (map.getLayer("p5-schools-layer")) {
      map.setPaintProperty("p5-schools-layer", "circle-color", [
        "match",
        ["get", "rutaCode"],
        "r2", pal.r2,
        "r3", pal.r3,
        "r1", pal.r1,
        "rural", pal.rural,
        pal.eval
      ]);
      map.setPaintProperty("p5-schools-layer", "circle-stroke-color", dark ? "#09111f" : "#ffffff");
    }
    if (map.getLayer("p5-arcs-layer")) {
      map.setPaintProperty("p5-arcs-layer", "line-color", dark ? "#93c5fd" : "#334155");
    }
    if (map.getLayer("p5-selected-arc-layer")) {
      map.setPaintProperty("p5-selected-arc-layer", "line-color", dark ? "#37e7ff" : "#05677c");
    }
    if (map.getLayer("p5-selected-layer")) {
      map.setPaintProperty("p5-selected-layer", "circle-stroke-color", dark ? "#b8ff3c" : "#05677c");
    }
    if (map.getLayer("p5-selected-receiver-layer")) {
      map.setPaintProperty("p5-selected-receiver-layer", "circle-stroke-color", dark ? "#37e7ff" : "#05677c");
      map.setPaintProperty("p5-selected-receiver-layer", "circle-color", dark ? "#0b1322" : "#ffffff");
    }
  }

  function syncLayerVisibilities(): void {
    closeActivePopup();
    if (!map || !mapReady) return;
    for (const chk of layerChecks) {
      const key = chk.dataset.p5Layer;
      if (key === "cc140") {
        applyThemeToMap();
        continue;
      }
      const lid = `p5-${key}-layer`;
      const vis = chk.checked ? "visible" : "none";
      if (map.getLayer(lid)) {
        map.setLayoutProperty(lid, "visibility", vis);
      }
      if (key === "arcs") {
        if (map.getLayer("p5-selected-arc-layer")) map.setLayoutProperty("p5-selected-arc-layer", "visibility", vis);
        if (map.getLayer("p5-selected-receiver-layer")) map.setLayoutProperty("p5-selected-receiver-layer", "visibility", vis);
      }
    }
  }

  function fitToNational(): void {
    if (!map || !mapReady) return;
    map.fitBounds(CHILE_CONTINENTAL_BOUNDS, {
      padding: { top: 28, bottom: 28, left: 28, right: 28 },
      duration: prefersReducedMotion() ? 0 : 450
    });
  }

  function fitToCurrentSelection(): void {
    if (!map || !mapReady) return;
    const st = state();
    if (currentFiltered.length === 1) {
      const r = currentFiltered[0];
      map.flyTo({ center: [r.lon, r.lat], zoom: 11.2, duration: prefersReducedMotion() ? 0 : 450 });
      return;
    }
    if (currentFiltered.length > 1) {
      if (!hasActiveFilter(st)) {
        fitToNational();
        return;
      }
      const bounds = new maplibregl.LngLatBounds();
      for (const r of currentFiltered) bounds.extend([r.lon, r.lat]);
      map.fitBounds(bounds, { padding: 54, maxZoom: 11.5, duration: prefersReducedMotion() ? 0 : 450 });
      return;
    }
    if (st.regId !== "all") {
      const rb = regionBoundsMap.get(Number(st.regId));
      if (rb) {
        map.fitBounds(rb, { padding: 36, maxZoom: 8.5, duration: prefersReducedMotion() ? 0 : 450 });
      }
    }
  }

  function syncMapSources(rows: SchoolRow[], fit = false): void {
    if (!map || !mapReady) return;
    const sSrc = map.getSource("p5-schools") as maplibregl.GeoJSONSource | undefined;
    const aSrc = map.getSource("p5-arcs") as maplibregl.GeoJSONSource | undefined;
    if (sSrc) sSrc.setData(buildSchoolsGeoJSON(rows));
    if (aSrc) aSrc.setData(buildReceiverArcsGeoJSON(rows));
    updateMapHighlights();
    if (fit) fitToCurrentSelection();
  }

  function selectSchool(rbd: number, fly = false, scrollToMap = false): void {
    closeActivePopup();
    selectedRbd = rbd;
    const s = currentFiltered.find((x) => x.rbd === rbd) || data.schools.find((x) => x.rbd === rbd);
    renderDetail(s);
    tbodyEl.querySelectorAll<HTMLTableRowElement>("tr").forEach((tr) => {
      const match = tr.getAttribute("data-rbd") === String(rbd);
      tr.classList.toggle("is-selected", match);
      const btn = tr.querySelector<HTMLButtonElement>("button.row-link-btn");
      if (btn) btn.setAttribute("aria-current", match ? "true" : "false");
    });
    updateMapHighlights();
    if (fly && s && map && mapReady) {
      map.flyTo({
        center: [s.lon, s.lat],
        zoom: 11.2,
        duration: prefersReducedMotion() ? 0 : 480
      });
      if (scrollToMap) {
        document.getElementById("seccion-mapa")?.scrollIntoView({
          behavior: prefersReducedMotion() ? "auto" : "smooth",
          block: "start"
        });
      }
    }
  }

  function applyFilters(fit = false): void {
    closeActivePopup();
    const st = state();
    resetBtn.hidden = !hasActiveFilter(st);
    updatePresetButtons();
    const filtered = filterSchools(data.schools, st);
    currentFiltered = sortSchools(filtered, sortKey, sortDir);
    const seatsSum = sumProxySeatsRounded(currentFiltered);
    countEl.textContent =
      lang === "es"
        ? `${currentFiltered.length} de ${totalSchools} escuelas · ${fmtInt(seatsSum, "es")} cupos proxy`
        : `${currentFiltered.length} of ${totalSchools} schools · ${fmtInt(seatsSum, "en")} proxy seats`;
    hudEl.textContent =
      lang === "es"
        ? `Chile · 345 comunas · ${currentFiltered.length} escuelas visibles`
        : `Chile · 345 municipalities · ${currentFiltered.length} visible schools`;

    if (!currentFiltered.some((x) => x.rbd === selectedRbd)) {
      selectedRbd = currentFiltered[0]?.rbd ?? null;
    }
    updateKpis(currentFiltered);
    updateSortHeaders();
    renderTable(currentFiltered);
    renderDetail(currentFiltered.find((x) => x.rbd === selectedRbd));
    syncChileStripHighlight();
    syncMapSources(currentFiltered, fit);
    syncUrlParams();
  }

  function resetAllFilters(): void {
    regSel.value = "all";
    populateCommuneSelect("all");
    rutaSel.value = "all";
    gapSel.value = "all";
    searchIn.value = "";
    activePreset = "all";
    applyFilters(true);
  }

  function setLang(nextLang: "es" | "en"): void {
    lang = nextLang;
    applyStaticI18n();
    populateSelectOptions(true);
    applyFilters(false);
  }

  function setTheme(nextTheme: "dark" | "light"): void {
    document.documentElement.dataset.theme = nextTheme;
    try {
      localStorage.setItem("vaciamiento-cuidados-theme", nextTheme);
    } catch {
      // Ignore storage quota/privacy mode
    }
    if (themeToggleBtn) {
      themeToggleBtn.setAttribute("aria-pressed", nextTheme === "light" ? "true" : "false");
    }
    applyThemeToMap();
  }

  // Wire controls
  populateSelectOptions(false);
  applyStaticI18n();
  const initialRbd = applyQueryParamsOnBoot();
  if (initialRbd !== null && data.schools.some((s) => s.rbd === initialRbd)) {
    selectedRbd = initialRbd;
  }

  langToggleBtn?.addEventListener("click", () => setLang(lang === "es" ? "en" : "es"));
  themeToggleBtn?.addEventListener("click", () => setTheme(isDarkTheme() ? "light" : "dark"));

  regSel.addEventListener("change", () => {
    populateCommuneSelect("all");
    applyFilters(true);
  });
  comSel.addEventListener("change", () => applyFilters(true));
  rutaSel.addEventListener("change", () => applyFilters(true));
  gapSel.addEventListener("change", () => applyFilters(true));

  let searchTimer: number | null = null;
  searchIn.addEventListener("input", () => {
    if (searchTimer !== null) window.clearTimeout(searchTimer);
    searchTimer = window.setTimeout(() => applyFilters(true), 160);
  });

  for (const btn of presetBtns) {
    btn.addEventListener("click", () => {
      activePreset = (btn.dataset.p5Preset || "all") as PresetKey;
      applyFilters(true);
    });
  }
  resetBtn.addEventListener("click", resetAllFilters);

  for (const btn of sortBtns) {
    btn.addEventListener("click", () => {
      const k = btn.dataset.p5Sort as SortKey;
      if (sortKey === k) {
        sortDir = sortDir === "desc" ? "asc" : "desc";
      } else {
        sortKey = k;
        sortDir = k === "nom" || k === "com" || k === "d_cediam" || k === "d_eleam" ? "asc" : "desc";
      }
      applyFilters(false);
    });
  }

  for (const chk of layerChecks) {
    chk.addEventListener("change", () => syncLayerVisibilities());
  }

  fitSelBtn.addEventListener("click", () => fitToCurrentSelection());
  fitChileBtn.addEventListener("click", () => fitToNational());

  exportCsvBtn.addEventListener("click", () => {
    const csv = schoolsToCsv(currentFiltered);
    const blob = new Blob([csv], { type: "text/csv;charset=utf-8;" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `matricula_escolar_cuidados_seleccion_${currentFiltered.length}.csv`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    window.setTimeout(() => URL.revokeObjectURL(url), 1000);
  });

  tbodyEl.addEventListener("click", (ev) => {
    const target = ev.target as HTMLElement;
    const row = target.closest<HTMLElement>("[data-rbd]");
    if (!row) return;
    selectSchool(Number(row.getAttribute("data-rbd")), true, true);
  });

  // Render UI immediately before map finishes loading
  applyFilters(false);
  initStoryTabs();
  void initChileStrip();

  // Initialize MapLibre GL map
  const resolved = await resolveBasemapStyle(data.basemap_manifest);
  hasRemoteStreet = resolved.hasRemoteStreet;

  map = new maplibregl.Map({
    container: mapContainer,
    style: resolved.style,
    bounds: CHILE_CONTINENTAL_BOUNDS,
    fitBoundsOptions: { padding: 28 },
    minZoom: 2, // con 3.1, en un mapa de 390 px de alto Arica y Magallanes quedaban fuera
    maxZoom: 16.5,
    preserveDrawingBuffer: true,
    locale: lang === "es" ? MAPLIBRE_LOCALE_ES : undefined,
    attributionControl: { compact: true }
  });
  map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "top-right");
  map.addControl(new maplibregl.FullscreenControl(), "top-right");

  map.on("load", () => {
    mapReady = true;
    if (!map) return;
    const dark = isDarkTheme();
    const pal = routePalette();

    // 1. Graticule + DPA 2023 Chile vector basemap layers
    map.addSource("chile-graticule", { type: "geojson", data: buildGraticuleGeoJSON() });
    map.addLayer({
      id: "chile-graticule-line",
      type: "line",
      source: "chile-graticule",
      paint: {
        "line-color": dark ? "rgba(122, 215, 240, 0.11)" : "rgba(15, 42, 68, 0.08)",
        "line-width": 0.7,
        "line-dasharray": [3, 4]
      }
    });

    if (comunasGeo) {
      map.addSource("chile-comunas", { type: "geojson", data: comunasGeo });
      map.addLayer({
        id: "chile-comunas-fill",
        type: "fill",
        source: "chile-comunas",
        paint: {
          "fill-color": dark ? "#121d31" : "#f4efe6",
          "fill-opacity": hasRemoteStreet ? 0.34 : 0.96
        }
      });
      map.addLayer({
        id: "chile-comunas-line",
        type: "line",
        source: "chile-comunas",
        paint: {
          "line-color": dark ? "rgba(148, 163, 184, 0.25)" : "rgba(51, 65, 85, 0.22)",
          "line-width": ["interpolate", ["linear"], ["zoom"], 3.5, 0.4, 8, 0.9, 12, 1.4]
        }
      });
      map.addLayer({
        id: "chile-comunas-highlight-line",
        type: "line",
        source: "chile-comunas",
        filter: ["==", ["get", "c"], -1],
        paint: {
          "line-color": dark ? "#b8ff3c" : "#05677c",
          "line-width": 2.4
        }
      });
    }

    if (regionesGeo) {
      map.addSource("chile-regiones", { type: "geojson", data: regionesGeo });
      map.addLayer({
        id: "chile-regiones-line",
        type: "line",
        source: "chile-regiones",
        paint: {
          "line-color": dark ? "rgba(55, 231, 255, 0.48)" : "rgba(5, 103, 124, 0.48)",
          "line-width": ["interpolate", ["linear"], ["zoom"], 3.5, 1.1, 8, 1.9]
        }
      });
      map.addLayer({
        id: "chile-regiones-highlight-line",
        type: "line",
        source: "chile-regiones",
        filter: ["==", ["get", "r"], -1],
        paint: {
          "line-color": dark ? "#37e7ff" : "#05677c",
          "line-width": 2.8
        }
      });
    }

    // 2. Thematic layers: receiver arcs, care facilities, shortlisted public schools
    map.addSource("p5-arcs", { type: "geojson", data: buildReceiverArcsGeoJSON(currentFiltered) });
    map.addLayer({
      id: "p5-arcs-layer",
      type: "line",
      source: "p5-arcs",
      paint: {
        "line-color": dark ? "#93c5fd" : "#334155",
        "line-width": 1.6,
        "line-dasharray": [2, 2],
        "line-opacity": 0.72
      }
    });
    map.addLayer({
      id: "p5-selected-arc-layer",
      type: "line",
      source: "p5-arcs",
      filter: ["==", ["get", "rbd"], selectedRbd ?? -1],
      paint: {
        "line-color": dark ? "#37e7ff" : "#05677c",
        "line-width": 3.0,
        "line-opacity": 0.96
      }
    });

    map.addSource("p5-eleam", { type: "geojson", data: buildCarePointsGeoJSON(data.eleam, "ELEAM") });
    map.addLayer({
      id: "p5-eleam-layer",
      type: "circle",
      source: "p5-eleam",
      paint: {
        "circle-radius": ["interpolate", ["linear"], ["zoom"], 4, 2.8, 10, 5.2],
        "circle-color": "#c084fc",
        "circle-stroke-color": "#ffffff",
        "circle-stroke-width": 0.9,
        "circle-opacity": 0.82
      }
    });

    map.addSource("p5-cediam", { type: "geojson", data: buildCarePointsGeoJSON(data.cediam, "CEDIAM") });
    map.addLayer({
      id: "p5-cediam-layer",
      type: "circle",
      source: "p5-cediam",
      paint: {
        "circle-radius": ["interpolate", ["linear"], ["zoom"], 4, 3.2, 10, 5.6],
        "circle-color": "#2dd4bf",
        "circle-stroke-color": "#09111f",
        "circle-stroke-width": 1.0,
        "circle-opacity": 0.92
      }
    });

    map.addSource("p5-cccp", { type: "geojson", data: buildCarePointsGeoJSON(data.cccp, "CCCP") });
    map.addLayer({
      id: "p5-cccp-layer",
      type: "circle",
      source: "p5-cccp",
      paint: {
        "circle-radius": ["interpolate", ["linear"], ["zoom"], 4, 3.6, 10, 6.2],
        "circle-color": "#fb923c",
        "circle-stroke-color": "#09111f",
        "circle-stroke-width": 1.1,
        "circle-opacity": 0.94
      }
    });

    map.addSource("p5-selected-receiver", {
      type: "geojson",
      data: buildSelectedReceiverGeoJSON(currentFiltered.find((x) => x.rbd === selectedRbd))
    });
    map.addLayer({
      id: "p5-selected-receiver-layer",
      type: "circle",
      source: "p5-selected-receiver",
      paint: {
        "circle-radius": ["interpolate", ["linear"], ["zoom"], 4, 6.2, 10, 9.2],
        "circle-color": dark ? "#0b1322" : "#ffffff",
        "circle-stroke-color": dark ? "#37e7ff" : "#05677c",
        "circle-stroke-width": 3.0
      }
    });

    map.addSource("p5-schools", { type: "geojson", data: buildSchoolsGeoJSON(currentFiltered) });
    map.addLayer({
      id: "p5-schools-layer",
      type: "circle",
      source: "p5-schools",
      paint: {
        "circle-radius": [
          "interpolate",
          ["linear"],
          ["get", "seats"],
          10, 5.4,
          120, 7.6,
          400, 10.6,
          1200, 14.5
        ],
        "circle-color": [
          "match",
          ["get", "rutaCode"],
          "r2", pal.r2,
          "r3", pal.r3,
          "r1", pal.r1,
          "rural", pal.rural,
          pal.eval
        ],
        "circle-stroke-color": dark ? "#09111f" : "#ffffff",
        "circle-stroke-width": 1.6,
        "circle-opacity": 0.94
      }
    });
    map.addLayer({
      id: "p5-selected-layer",
      type: "circle",
      source: "p5-schools",
      filter: ["==", ["get", "rbd"], selectedRbd ?? -1],
      paint: {
        "circle-radius": 14.5,
        "circle-color": "transparent",
        "circle-stroke-color": dark ? "#b8ff3c" : "#05677c",
        "circle-stroke-width": 3.2
      }
    });

    // 3. Lightweight DOM markers for regional capitals (zoom-progressive, zero overlap at national zoom)
    if (!hasRemoteStreet) {
      const capEntries: Array<{ el: HTMLElement; minZoom: number }> = [];
      for (const cap of REGIONAL_CAPITALS) {
        const el = document.createElement("div");
        el.className = "vc-city-label";
        el.textContent = cap.name;
        new maplibregl.Marker({ element: el, anchor: "left", offset: [8, 0] })
          .setLngLat([cap.lon, cap.lat])
          .addTo(map);
        cityLabelEls.push(el);
        capEntries.push({ el, minZoom: cap.minZoom });
      }
      const updateCityLabels = () => {
        if (!map) return;
        const z = map.getZoom();
        for (const item of capEntries) {
          item.el.classList.toggle("is-hidden", z < item.minZoom || z >= 11.2);
        }
      };
      map.on("zoom", updateCityLabels);
      updateCityLabels();
    }

    // 4. Interactive hover HUD over communes
    if (comunasGeo) {
      map.on("mousemove", "chile-comunas-fill", (ev) => {
        const f = ev.features?.[0];
        if (!f) return;
        const cut = Number(f.properties?.c || 0);
        const name = String(f.properties?.n || "");
        const rn = String(f.properties?.rn || "");
        const sc = Number(f.properties?.s || 0);
        const cc = Number(f.properties?.cc || 0) === 1;
        hoveredComunaCut = cut;
        updateMapHighlights();
        hudEl.textContent = `${rn} · ${name} · ${sc} ${t("priorizadas", "shortlisted")}${cc ? " · Chile Cuida 140" : ""}`;
      });
      map.on("mouseleave", "chile-comunas-fill", () => {
        hoveredComunaCut = null;
        updateMapHighlights();
        hudEl.textContent =
          lang === "es"
            ? `Chile · 345 comunas · ${currentFiltered.length} escuelas visibles`
            : `Chile · 345 municipalities · ${currentFiltered.length} visible schools`;
      });
    }

    // 5. Popups and click selection on schools & care facilities
    const pointerLayers = ["p5-schools-layer", "p5-cediam-layer", "p5-eleam-layer", "p5-cccp-layer", "p5-selected-receiver-layer"];
    for (const lid of pointerLayers) {
      map.on("mouseenter", lid, () => {
        if (map) map.getCanvas().style.cursor = "pointer";
      });
      map.on("mouseleave", lid, () => {
        if (map) map.getCanvas().style.cursor = "";
      });
    }

    map.on("click", "p5-schools-layer", (ev) => {
      const f = ev.features?.[0];
      if (!f || !map) return;
      const rbd = Number(f.properties?.rbd);
      const s = data.schools.find((x) => x.rbd === rbd);
      if (!s) return;
      selectSchool(rbd, false, false);
      activePopup = new maplibregl.Popup({ offset: 12 })
        .setLngLat([s.lon, s.lat])
        .setHTML(
          `<div class="vc-popup-title">${esc(s.nom)}</div>
           <div class="vc-popup-line">RBD ${esc(s.rbd)} · ${esc(s.com)}</div>
           <div class="vc-popup-line">IVCO ${fmtNum(s.ivco, lang, 1)} · ${fmtInt(s.seats, lang)} ${esc(t("cupos proxy", "proxy seats"))}</div>
           <div class="vc-popup-tag">${esc(shortRouteLabel(routeCode(s.ruta), lang))}</div>`
        )
        .addTo(map);
    });

    const bindCarePopup = (layerId: string, label: string) => {
      map!.on("click", layerId, (ev) => {
        const f = ev.features?.[0];
        if (!f || !map) return;
        const coords = (f.geometry as GeoJSON.Point).coordinates as [number, number];
        const st = String(f.properties?.st || "");
        closeActivePopup();
        activePopup = new maplibregl.Popup({ offset: 10 })
          .setLngLat(coords)
          .setHTML(
            `<div class="vc-popup-title">${esc(label)} · ${esc(f.properties?.name || "")}</div>
             <div class="vc-popup-line">${esc(f.properties?.comuna || "")}</div>
             ${st ? `<div class="vc-popup-tag">${esc(translateCccpStatus(st, lang))}</div>` : ""}`
          )
          .addTo(map);
      });
    };
    bindCarePopup("p5-cediam-layer", "CEDIAM");
    bindCarePopup("p5-eleam-layer", "ELEAM");
    bindCarePopup("p5-cccp-layer", "CCCP");

    map.on("click", "p5-selected-receiver-layer", (ev) => {
      const f = ev.features?.[0];
      if (!f || !map) return;
      const coords = (f.geometry as GeoJSON.Point).coordinates as [number, number];
      closeActivePopup();
      activePopup = new maplibregl.Popup({ offset: 10 })
        .setLngLat(coords)
        .setHTML(
          `<div class="vc-popup-title">${esc(t("Receptora Valhalla", "Valhalla receiver"))}</div>
           <div class="vc-popup-line">${esc(f.properties?.name || "")} (RBD ${esc(f.properties?.rbd || "")})</div>
           <div class="vc-popup-line">${esc(translateDepe(String(f.properties?.depe || ""), lang))} · ${fmtNum(Number(f.properties?.km_val), lang, 2)} km</div>`
        )
        .addTo(map);
    });

    applyThemeToMap();
    syncLayerVisibilities();
    updateMapHighlights();
    if (hasActiveFilter(state()) || initialRbd !== null) {
      if (initialRbd !== null) selectSchool(initialRbd, true, false);
      else fitToCurrentSelection();
    }
  });

  // Expose controlled handle for Playwright UX/UI verification
  (window as unknown as Record<string, unknown>).__post5Explorer = {
    getMap: () => map,
    isMapReady: () => mapReady,
    getState: () => ({
      lang,
      theme: isDarkTheme() ? "dark" : "light",
      filteredCount: currentFiltered.length,
      selectedRbd,
      filters: state()
    }),
    setLang,
    setTheme,
    selectSchool,
    resetAllFilters
  };
}

const hostEl = document.querySelector<HTMLElement>("[data-thesis-post5-explorer]");
if (hostEl && hostEl.dataset.standalone === "true") {
  initStandalone(hostEl).catch((err) => {
    console.error("[post5-map] Init error:", err);
    hostEl.dispatchEvent(new CustomEvent("thesis-post5-map:fallback"));
  });
}
