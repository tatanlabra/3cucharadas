export type BipTopItem = {
  cat: string;
  code: string;
  nom: string;
  ejec: boolean;
  new_cap: boolean;
};

export type BipSchoolSummary = {
  eleam: number;
  cediam: number;
  cvt: number;
  cam: number;
  jar: number;
  jar_new: number;
  total: number;
  care_am: number;
  top: BipTopItem[];
};

export type SchoolRow = {
  rbd: number;
  nom: string;
  reg_id: number;
  reg: string;
  com: string;
  cut_com: number;
  depe: string;
  rural: number;
  lat: number;
  lon: number;
  tier_h: string;
  peak_mat: number;
  mat_26: number;
  d_mat_pct: number;
  seats: number;
  ivco: number;
  ruta: string;
  rec_rbd: number | null;
  rec_nom: string;
  rec_depe: string;
  rec_lat: number | null;
  rec_lon: number | null;
  near_thresh?: boolean;
  km_val: number | null;
  min_auto: number | null;
  min_walk: number | null;
  ratio_65: number | null;
  censo_sup?: boolean;
  zl_ratio_60?: number | null;
  parv_cov: number | null;
  d_eleam: number;
  n_eleam: string;
  d_cediam: number;
  n_cediam: string;
  d_cccp: number;
  com_eleam: number;
  com_cediam: number;
  com_cccp: number;
  cc140: boolean;
  p4a7: boolean;
  pie_pct?: number;
  resguardo?: boolean;
  gap_tier: string;
  bip?: BipSchoolSummary;
};

export type CarePoint = {
  lat: number;
  lon: number;
  n: string;
  c: string;
  st?: string;
};

export type ViewerData = {
  schema_version: string;
  basemap_manifest: string;
  care_supply_cutoff: string;
  bip_metadata?: {
    source: string;
    cutoff: string;
    rows_scanned: number;
    in80_total_idis: number;
    in80_communes_any: number;
    schools_in_commune_with_bip_any: number;
    schools_in_commune_with_bip_care_am: number;
    schools_in_commune_with_bip_jar: number;
    schools_in_commune_with_bip_jar_new: number;
  };
  caveats: { es: string; en: string };
  schools: SchoolRow[];
  eleam: CarePoint[];
  cediam: CarePoint[];
  cccp: CarePoint[];
};

export type PresetKey = "all" | "desert" | "s5" | "p4a7" | "rural" | "noced" | "bip";

export type FilterState = {
  regId: string;
  comunaCut?: string;
  rutaKey: string;
  gapTier: string;
  query: string;
  onlyChileCuida: boolean;
  onlyNoCediam: boolean;
  preset?: PresetKey;
};

export type SortKey = "default" | "nom" | "com" | "ivco" | "seats" | "mat_26" | "d_cediam" | "d_eleam";
export type SortDir = "asc" | "desc";

export const PUBLIC_DEPE_SET = new Set(["SLEP", "Municipal DAEM", "Corp. Municipal"]);

export const REGION_EN_BY_ID: Record<number, string> = {
  15: "Arica & Parinacota",
  1: "Tarapacá",
  2: "Antofagasta",
  3: "Atacama",
  4: "Coquimbo",
  5: "Valparaíso",
  13: "Metropolitan",
  6: "O'Higgins",
  7: "Maule",
  16: "Ñuble",
  8: "Biobío",
  9: "La Araucanía",
  14: "Los Ríos",
  10: "Los Lagos",
  11: "Aysén",
  12: "Magallanes"
};

export const CARE_GAP_TIERS = [
  "Sin cobertura diurna cercana en Chile Cuida 140",
  "Sin cobertura diurna cercana fuera de Chile Cuida 140",
  "Oferta operativa parcial o distante",
  "Oferta operativa cercana (≤ 2 km)"
] as const;

const GAP_TIER_EN: Record<string, string> = {
  "Sin cobertura diurna cercana en Chile Cuida 140": "No nearby day-care coverage inside Chile Cuida 140",
  "Sin cobertura diurna cercana fuera de Chile Cuida 140": "No nearby day-care coverage outside Chile Cuida 140",
  "Oferta operativa parcial o distante": "Partial or distant operating supply",
  "Oferta operativa cercana (≤ 2 km)": "Nearby operating supply (≤ 2 km)"
};

const DEPE_EN: Record<string, string> = {
  SLEP: "SLEP (Local Public Service)",
  "Municipal DAEM": "Municipal (DAEM)",
  "Corp. Municipal": "Municipal Corporation",
  "Particular Subvencionado": "Private-Subsidized (tuition-free)",
  "Admin. Delegada": "Delegated Administration"
};

const CCCP_STATUS_EN: Record<string, string> = {
  "Inicio de Obras": "Under construction",
  Calificado: "Qualified (pipeline)",
  "En evaluación": "Under evaluation"
};

export function translateGapTier(tier: string, lang: "es" | "en"): string {
  return lang === "en" ? GAP_TIER_EN[tier] || tier : tier;
}

export function translateDepe(depe: string, lang: "es" | "en"): string {
  if (!depe) return "—";
  return lang === "en" ? DEPE_EN[depe] || depe : depe;
}

export function translateRegion(regId: number, regEs: string, lang: "es" | "en"): string {
  return lang === "en" ? REGION_EN_BY_ID[regId] || regEs : regEs;
}

export function translateCccpStatus(status: string, lang: "es" | "en"): string {
  if (!status) return lang === "en" ? "Pipeline (status unreported)" : "Cartera (sin estado)";
  return lang === "en" ? CCCP_STATUS_EN[status] || status : status;
}

export function routeCode(ruta: string): "r2" | "r3" | "r1" | "rural" | "eval" {
  if (ruta.startsWith("Ruta 2")) return "r2";
  if (ruta.startsWith("Ruta 3")) return "r3";
  if (ruta.startsWith("Ruta 1")) return "r1";
  if (ruta.startsWith("Protección")) return "rural";
  if (ruta.startsWith("Evaluación")) return "eval";
  throw new Error(`Unknown indicative pathway: ${ruta}`);
}

export function isTransferRoute(ruta: string): boolean {
  const rc = routeCode(ruta);
  return rc === "r1" || rc === "r3";
}

export function isPublicReceiver(school: SchoolRow): boolean {
  return PUBLIC_DEPE_SET.has(school.rec_depe);
}

export function isS5NoSafeguard(school: SchoolRow): boolean {
  return isTransferRoute(school.ruta) && isPublicReceiver(school) && !school.resguardo;
}

export function isDayCareDesert(school: SchoolRow): boolean {
  return school.gap_tier.startsWith("Sin cobertura diurna cercana");
}

export function normalizeQuery(s: string): string {
  return s
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .trim();
}

export function sumProxySeatsRounded(schools: SchoolRow[]): number {
  return Math.round(schools.reduce((acc, s) => acc + Number(s.seats || 0), 0));
}

export function filterSchools(schools: SchoolRow[], state: FilterState): SchoolRow[] {
  const q = normalizeQuery(state.query);
  const preset = state.preset || "all";
  return schools.filter((s) => {
    if (state.regId && state.regId !== "all" && String(s.reg_id) !== state.regId) return false;
    if (state.comunaCut && state.comunaCut !== "all" && String(s.cut_com) !== state.comunaCut) return false;
    if (state.rutaKey && state.rutaKey !== "all" && routeCode(s.ruta) !== state.rutaKey) return false;
    if (state.gapTier && state.gapTier !== "all") {
      if (state.gapTier === "__desert__") {
        if (!isDayCareDesert(s)) return false;
      } else if (s.gap_tier !== state.gapTier) {
        return false;
      }
    }
    if (state.onlyChileCuida && !s.cc140) return false;
    if (state.onlyNoCediam && s.com_cediam > 0) return false;
    if (preset === "desert" && !isDayCareDesert(s)) return false;
    if (preset === "s5" && !isS5NoSafeguard(s)) return false;
    if (preset === "p4a7" && !s.p4a7) return false;
    if (preset === "rural" && routeCode(s.ruta) !== "rural") return false;
    if (preset === "noced" && s.com_cediam > 0) return false;
    if (preset === "bip" && (!s.bip || s.bip.total <= 0)) return false;
    if (q) {
      const regEn = REGION_EN_BY_ID[s.reg_id] || "";
      const hay = normalizeQuery(`${s.nom} ${s.com} ${s.reg} ${regEn} ${s.rbd}`);
      if (!hay.includes(q)) return false;
    }
    return true;
  });
}

export function sortSchools(schools: SchoolRow[], key: SortKey, dir: SortDir): SchoolRow[] {
  if (key === "default") return schools;
  const mul = dir === "asc" ? 1 : -1;
  return [...schools].sort((a, b) => {
    if (key === "nom" || key === "com") {
      return a[key].localeCompare(b[key], "es-CL") * mul;
    }
    const av = Number(a[key] ?? 0);
    const bv = Number(b[key] ?? 0);
    if (av !== bv) return (av - bv) * mul;
    return a.rbd - b.rbd;
  });
}

export function buildSchoolsGeoJSON(schools: SchoolRow[]): GeoJSON.FeatureCollection {
  return {
    type: "FeatureCollection",
    features: schools.map((s) => ({
      type: "Feature",
      properties: {
        rbd: s.rbd,
        nom: s.nom,
        com: s.com,
        cut_com: s.cut_com,
        reg_id: s.reg_id,
        ivco: s.ivco,
        seats: s.seats,
        rutaCode: routeCode(s.ruta),
        gapTier: s.gap_tier
      },
      geometry: { type: "Point", coordinates: [s.lon, s.lat] }
    }))
  };
}

/** Schematic straight-line connectors strictly for transfer-based pathways (Routes 1 & 3, road distance <= 5 km). */
export function buildReceiverArcsGeoJSON(schools: SchoolRow[]): GeoJSON.FeatureCollection {
  return {
    type: "FeatureCollection",
    features: schools
      .filter((s) => {
        return (
          isTransferRoute(s.ruta) &&
          s.rec_lat !== null &&
          s.rec_lon !== null &&
          s.km_val !== null &&
          s.km_val <= 5.0
        );
      })
      .map((s) => ({
        type: "Feature",
        properties: { rbd: s.rbd, rutaCode: routeCode(s.ruta), km_val: s.km_val },
        geometry: {
          type: "LineString",
          coordinates: [
            [s.lon, s.lat],
            [s.rec_lon as number, s.rec_lat as number]
          ]
        }
      }))
  };
}

/** Destination point for the currently selected school's verified receiver (Routes 1 & 3 only). */
export function buildSelectedReceiverGeoJSON(school: SchoolRow | undefined): GeoJSON.FeatureCollection {
  if (
    !school ||
    !isTransferRoute(school.ruta) ||
    school.rec_lat === null ||
    school.rec_lon === null ||
    school.km_val === null ||
    school.km_val > 5.0
  ) {
    return { type: "FeatureCollection", features: [] };
  }
  return {
    type: "FeatureCollection",
    features: [
      {
        type: "Feature",
        properties: {
          rbd: school.rec_rbd,
          name: school.rec_nom,
          depe: school.rec_depe,
          origin_rbd: school.rbd,
          km_val: school.km_val
        },
        geometry: { type: "Point", coordinates: [school.rec_lon, school.rec_lat] }
      }
    ]
  };
}

export function buildCarePointsGeoJSON(points: CarePoint[], kind: string): GeoJSON.FeatureCollection {
  return {
    type: "FeatureCollection",
    features: points.map((p) => ({
      type: "Feature",
      properties: { name: p.n, comuna: p.c, kind, st: p.st || "" },
      geometry: { type: "Point", coordinates: [p.lon, p.lat] }
    }))
  };
}

export function schoolsToCsv(schools: SchoolRow[]): string {
  const header = [
    "rbd",
    "nombre",
    "region",
    "comuna",
    "cut_com",
    "dependencia",
    "rural",
    "ivco",
    "matricula_2026",
    "cupos_proxy",
    "ruta_indicativa",
    "receptor_rbd",
    "receptor_dependencia",
    "km_valhalla",
    "brecha_cuidados",
    "d_cediam_km",
    "d_eleam_km",
    "d_cccp_km",
    "chile_cuida_140",
    "programa_4a7",
    "resguardo_comunitario",
    "bip_2024_2027_total",
    "bip_eleam",
    "bip_cediam",
    "bip_cvt_cam",
    "bip_jardin",
    "bip_jardin_nueva_cap"
  ];
  const escCsv = (v: unknown) => {
    const s = String(v ?? "");
    return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
  };
  const rows = schools.map((s) =>
    [
      s.rbd,
      s.nom,
      s.reg,
      s.com,
      s.cut_com,
      s.depe,
      s.rural,
      s.ivco,
      s.mat_26,
      Math.round(s.seats),
      s.ruta,
      s.rec_rbd ?? "",
      s.rec_depe,
      s.km_val ?? "",
      s.gap_tier,
      s.d_cediam,
      s.d_eleam,
      s.d_cccp,
      s.cc140,
      s.p4a7,
      Boolean(s.resguardo),
      s.bip?.total ?? 0,
      s.bip?.eleam ?? 0,
      s.bip?.cediam ?? 0,
      (s.bip?.cvt ?? 0) + (s.bip?.cam ?? 0),
      s.bip?.jar ?? 0,
      s.bip?.jar_new ?? 0
    ]
      .map(escCsv)
      .join(",")
  );
  return [header.join(","), ...rows].join("\n");
}
