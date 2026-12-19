import { describe, expect, it } from "vitest";
import fs from "node:fs";
import path from "node:path";
import {
  CARE_GAP_TIERS,
  buildCarePointsGeoJSON,
  buildReceiverArcsGeoJSON,
  buildSchoolsGeoJSON,
  buildSelectedReceiverGeoJSON,
  filterSchools,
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
  type ViewerData
} from "../../assets/src/thesis_post5_map/filter";

const dataPath = path.resolve(process.cwd(), "assets/data/tesis-post5/viewer_data.json");
const anchorsPath = path.resolve(process.cwd(), "assets/data/tesis-post5/post5_audit_anchors.json");
const data = JSON.parse(fs.readFileSync(dataPath, "utf-8")) as ViewerData;
const anchors = JSON.parse(fs.readFileSync(anchorsPath, "utf-8")) as {
  national: { shortlist_total: number; shortlist_proxy_seats: number };
  valhalla: { pathway_counts: Record<string, number> };
  community_safeguards: {
    shortlist_all_154: { any_safeguard_unique: number };
    transfer_routes_55: { any_safeguard_unique: number };
  };
  care_supply: {
    eleam_points: number;
    cediam_points: number;
    cccp_valid_points: number;
    no_cediam_comuna_n: number;
    median_cccp_km: number;
    care_gap_tier_counts: Record<string, number>;
  };
};

const SANITIZED_RUTA3 = "Ruta 3 · Evaluar reconversión (sujeta a receptora y consulta)";

describe("thesis_post5_map filter, sorting & GeoJSON builders", () => {
  it("matches canonical anchors for 154 schools, exact proxy seats sum, pathways, and spatially validated care layers", () => {
    expect(data.schools).toHaveLength(anchors.national.shortlist_total);
    expect(sumProxySeatsRounded(data.schools)).toBe(anchors.national.shortlist_proxy_seats);
    expect(data.care_supply_cutoff).toBe("2023-2024");
    expect(data.eleam).toHaveLength(anchors.care_supply.eleam_points);
    expect(data.cediam).toHaveLength(anchors.care_supply.cediam_points);
    expect(data.cccp).toHaveLength(anchors.care_supply.cccp_valid_points);

    const byRoute = data.schools.reduce<Record<string, number>>((acc, s) => {
      acc[s.ruta] = (acc[s.ruta] || 0) + 1;
      return acc;
    }, {});
    expect(byRoute).toEqual(anchors.valhalla.pathway_counts);
    expect(byRoute[SANITIZED_RUTA3]).toBe(29);
    expect(routeCode(SANITIZED_RUTA3)).toBe("r3");
    expect(anchors.care_supply.median_cccp_km).toBe(26.9);

    // Zero legacy overclaiming labels in viewer payload or anchors
    const rawViewer = fs.readFileSync(dataPath, "utf-8");
    const rawAnchors = fs.readFileSync(anchorsPath, "utf-8");
    expect(rawViewer).not.toMatch(/traslado garantizado|reconversi[oó]n integral/i);
    expect(rawAnchors).not.toMatch(/traslado garantizado|reconversi[oó]n integral/i);

    // Community/pedagogical safeguards parity
    expect(data.schools.filter((s) => s.resguardo).length).toBe(
      anchors.community_safeguards.shortlist_all_154.any_safeguard_unique
    );
    expect(data.schools.filter((s) => isTransferRoute(s.ruta) && s.resguardo).length).toBe(
      anchors.community_safeguards.transfer_routes_55.any_safeguard_unique
    );

    const byGap = data.schools.reduce<Record<string, number>>((acc, s) => {
      acc[s.gap_tier] = (acc[s.gap_tier] || 0) + 1;
      return acc;
    }, {});
    expect(byGap).toEqual(anchors.care_supply.care_gap_tier_counts);

    // Zero dead fields from YAGNI pruning
    expect("senadis" in data).toBe(false);
    expect("chile_cuida_140_cut_com" in data).toBe(false);
  });

  it("filters accurately by region (incl. Tarapacá=0), route, gap tier, booleans, diacritics/ñ, and English region names", () => {
    const tarapaca = filterSchools(data.schools, {
      regId: "1",
      rutaKey: "all",
      gapTier: "all",
      query: "",
      onlyChileCuida: false,
      onlyNoCediam: false
    });
    expect(tarapaca).toHaveLength(0);

    const biobioRural = filterSchools(data.schools, {
      regId: "8",
      rutaKey: "rural",
      gapTier: "all",
      query: "",
      onlyChileCuida: false,
      onlyNoCediam: false
    });
    expect(biobioRural.length).toBeGreaterThan(0);
    expect(biobioRural.every((s) => s.reg_id === 8 && routeCode(s.ruta) === "rural")).toBe(true);

    // Diacritics & ñ normalization ("canete" -> Cañete)
    const canete = filterSchools(data.schools, {
      regId: "all",
      rutaKey: "all",
      gapTier: "all",
      query: "canete",
      onlyChileCuida: false,
      onlyNoCediam: false
    });
    expect(canete.some((s) => s.rbd === 5145)).toBe(true);

    // English region search ("Metropolitan")
    const metro = filterSchools(data.schools, {
      regId: "all",
      rutaKey: "all",
      gapTier: "all",
      query: "Metropolitan",
      onlyChileCuida: false,
      onlyNoCediam: false
    });
    expect(metro).toHaveLength(33);

    const noCediam = filterSchools(data.schools, {
      regId: "all",
      rutaKey: "all",
      gapTier: "all",
      query: "",
      onlyChileCuida: false,
      onlyNoCediam: true
    });
    expect(noCediam).toHaveLength(anchors.care_supply.no_cediam_comuna_n);
  });

  it("sorts schools stably by IVCO, seats, and care distances", () => {
    const byIvcoDesc = sortSchools(data.schools, "ivco", "desc");
    expect(byIvcoDesc[0].ivco).toBeGreaterThanOrEqual(byIvcoDesc[byIvcoDesc.length - 1].ivco);
    expect(byIvcoDesc[0].rbd).toBe(5145);

    const byCedAsc = sortSchools(data.schools, "d_cediam", "asc");
    expect(byCedAsc[0].d_cediam).toBeLessThanOrEqual(byCedAsc[byCedAsc.length - 1].d_cediam);

    const bySeatsDesc = sortSchools(data.schools, "seats", "desc");
    expect(bySeatsDesc[0].seats).toBeGreaterThanOrEqual(bySeatsDesc[bySeatsDesc.length - 1].seats);
  });

  it("builds valid GeoJSON restricted to R1+R3 links (<=5 km) and selected receiver markers", () => {
    const sc = buildSchoolsGeoJSON(data.schools);
    expect(sc.features).toHaveLength(154);

    const expectedTransfers = data.schools.filter((s) => isTransferRoute(s.ruta)).length;
    const arcs = buildReceiverArcsGeoJSON(data.schools);
    expect(arcs.features).toHaveLength(expectedTransfers);
    expect(
      arcs.features.every((f) => {
        const rc = f.properties?.rutaCode;
        return (rc === "r1" || rc === "r3") && Number(f.properties?.km_val) <= 5.0;
      })
    ).toBe(true);

    const transferRow = data.schools.find((s) => isTransferRoute(s.ruta));
    const ruralRow = data.schools.find((s) => routeCode(s.ruta) === "rural");
    expect(buildSelectedReceiverGeoJSON(transferRow).features).toHaveLength(1);
    expect(buildSelectedReceiverGeoJSON(ruralRow).features).toHaveLength(0);

    const cccp = buildCarePointsGeoJSON(data.cccp, "CCCP");
    expect(cccp.features).toHaveLength(anchors.care_supply.cccp_valid_points);
    expect(cccp.features.every((f) => f.geometry.type === "Point")).toBe(true);

    expect(() => routeCode("Ruta desconocida")).toThrow(/Unknown indicative pathway/);
    expect(translateGapTier(CARE_GAP_TIERS[0], "en")).toContain("No nearby day-care coverage inside Chile Cuida 140");
    expect(translateDepe("Particular Subvencionado", "en")).toContain("Private-Subsidized");
    expect(translateRegion(13, "Metropolitana", "en")).toBe("Metropolitan");
    expect(translateCccpStatus("Inicio de Obras", "en")).toBe("Under construction");
  });

  it("supports cascading municipality filter, S5/desert/p4a7 presets, and RFC-4180 CSV export", () => {
    const s5 = filterSchools(data.schools, {
      regId: "all",
      rutaKey: "all",
      gapTier: "all",
      query: "",
      onlyChileCuida: false,
      onlyNoCediam: false,
      preset: "s5"
    });
    expect(s5).toHaveLength(17);
    expect(s5.every((s) => isS5NoSafeguard(s))).toBe(true);

    const deserts = filterSchools(data.schools, {
      regId: "all",
      rutaKey: "all",
      gapTier: "__desert__",
      query: "",
      onlyChileCuida: false,
      onlyNoCediam: false
    });
    expect(deserts).toHaveLength(72);

    const caneteCut = filterSchools(data.schools, {
      regId: "8",
      comunaCut: "8203",
      rutaKey: "all",
      gapTier: "all",
      query: "",
      onlyChileCuida: false,
      onlyNoCediam: false
    });
    expect(caneteCut.length).toBeGreaterThan(0);
    expect(caneteCut.every((s) => s.cut_com === 8203)).toBe(true);

    const csv = schoolsToCsv(s5);
    const lines = csv.split("\n");
    expect(lines).toHaveLength(18);
    expect(lines[0]).toContain("rbd,nombre,region,comuna");
    expect(lines[0]).toContain("bip_2024_2027_total,bip_eleam,bip_cediam,bip_cvt_cam,bip_jardin,bip_jardin_nueva_cap");
  });

  it("includes reproducible 2024-2027 BIP municipal pipeline metadata and preset filter", () => {
    expect(data.bip_metadata?.cutoff).toBe("2026-11-30");
    expect(data.bip_metadata?.in80_total_idis).toBe(158);
    expect(data.bip_metadata?.in80_communes_any).toBe(54);
    const bipFiltered = filterSchools(data.schools, {
      regId: "all",
      rutaKey: "all",
      gapTier: "all",
      query: "",
      onlyChileCuida: false,
      onlyNoCediam: false,
      preset: "bip"
    });
    expect(bipFiltered).toHaveLength(121);
    expect(bipFiltered.every((s) => (s.bip?.total ?? 0) > 0)).toBe(true);
    expect(data.schools.filter((s) => (s.bip?.jar_new ?? 0) > 0)).toHaveLength(77);
    expect(data.schools.filter((s) => (s.bip?.care_am ?? 0) > 0)).toHaveLength(45);
  });
});
