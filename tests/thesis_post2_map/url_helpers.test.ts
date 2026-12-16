import { describe, expect, it } from "vitest";
import { resolveAssetTemplate, resolveOrdinaryAsset } from "../../assets/src/thesis_post2_map/url_helpers";
import {
  applyMapTheme,
  getMapThemePalette,
  isDarkTheme,
  makeOsmFallbackStyle
} from "../../assets/src/thesis_post2_map/main";

function relativeLuminance(hex: string): number {
  const clean = hex.replace("#", "");
  const [r, g, b] = [0, 2, 4].map((offset) => {
    const channel = parseInt(clean.slice(offset, offset + 2), 16) / 255;
    return channel <= 0.03928 ? channel / 12.92 : ((channel + 0.055) / 1.055) ** 2.4;
  });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

function contrastRatio(a: string, b: string): number {
  const [l1, l2] = [relativeLuminance(a), relativeLuminance(b)].sort((x, y) => y - x);
  return (l1 + 0.05) / (l2 + 0.05);
}

describe("resolveAssetTemplate", () => {
  it("preserves MapLibre glyph placeholders literally", () => {
    expect(resolveAssetTemplate("https://tiles.example/base", "fonts/{fontstack}/{range}.pbf"))
      .toBe("https://tiles.example/base/fonts/{fontstack}/{range}.pbf");
  });

  it("resolves ordinary relative assets without a duplicate slash", () => {
    expect(resolveAssetTemplate("https://tiles.example/base/", "/map.pmtiles"))
      .toBe("https://tiles.example/base/map.pmtiles");
  });

  it("leaves absolute URLs untouched", () => {
    expect(resolveAssetTemplate("https://tiles.example/base", "https://cdn.example/style.json"))
      .toBe("https://cdn.example/style.json");
  });

  it("normalises ordinary paths while preserving query and hash", () => {
    expect(resolveOrdinaryAsset("https://tiles.example/base/dir", "../map.pmtiles?rev=2#tile"))
      .toBe("https://tiles.example/base/map.pmtiles?rev=2#tile");
  });
});

describe("thesis_post2_map native academic-night theme helpers", () => {
  it("detects academic-night from documentElement data-theme and defaults to false safely", () => {
    const fakeDoc = (theme: string | null) => ({
      documentElement: { getAttribute: (name: string) => (name === "data-theme" ? theme : null) } as unknown as HTMLElement
    });
    expect(isDarkTheme(fakeDoc("academic-night"))).toBe(true);
    expect(isDarkTheme(fakeDoc("light"))).toBe(false);
    expect(isDarkTheme(fakeDoc(null))).toBe(false);
    expect(isDarkTheme(null)).toBe(false);
  });

  it("provides AA/AAA contrast palettes without legacy neon colors in both themes", () => {
    const light = getMapThemePalette(false);
    const dark = getMapThemePalette(true);
    const allHexes = [...Object.values(light), ...Object.values(dark)].map(String);

    for (const neon of ["#ff4fd8", "#37e7ff", "#b8ff3c"]) {
      expect(allHexes).not.toContain(neon);
    }

    expect(contrastRatio(light.schoolLabelText, light.schoolLabelHalo)).toBeGreaterThanOrEqual(7);
    expect(contrastRatio(dark.schoolLabelText, dark.schoolLabelHalo)).toBeGreaterThanOrEqual(7);
    expect(contrastRatio(light.roadLabelText, light.roadLabelHalo)).toBeGreaterThanOrEqual(4.5);
    expect(contrastRatio(dark.roadLabelText, dark.roadLabelHalo)).toBeGreaterThanOrEqual(7);
    expect(contrastRatio(light.pointClosure, light.earth)).toBeGreaterThanOrEqual(4.5);
    expect(contrastRatio(dark.pointClosure, dark.earth)).toBeGreaterThanOrEqual(4.5);
    expect(contrastRatio(light.pointReceiver, light.earth)).toBeGreaterThanOrEqual(4.5);
    expect(contrastRatio(dark.pointReceiver, dark.earth)).toBeGreaterThanOrEqual(7);
    expect(contrastRatio(light.pointEntry, light.earth)).toBeGreaterThanOrEqual(3);
    expect(contrastRatio(dark.pointEntry, dark.earth)).toBeGreaterThanOrEqual(7);

    expect(dark.rasterBrightnessMax).toBeLessThan(1);
    expect(dark.rasterSaturation).toBeLessThan(0);
    expect(light.rasterBrightnessMax).toBe(1);
    expect(light.rasterSaturation).toBe(0);
  });

  it("builds themed OSM fallback style without introducing external CDNs", () => {
    const darkStyle = makeOsmFallbackStyle(true);
    const bgLayer = darkStyle.layers.find((layer) => layer.id === "background");
    const rasterLayer = darkStyle.layers.find((layer) => layer.id === "osm-raster");
    expect(bgLayer?.type === "background" ? bgLayer.paint?.["background-color"] : undefined).toBe("#161926");
    expect(rasterLayer?.type === "raster" ? rasterLayer.paint?.["raster-brightness-max"] : undefined).toBe(0.58);
    expect(rasterLayer?.type === "raster" ? rasterLayer.paint?.["raster-saturation"] : undefined).toBe(-0.35);
  });

  it("applies paint updates only to existing basemap and thematic layers", () => {
    const presentLayers = new Set([
      "background",
      "earth",
      "water",
      "roads-glow",
      "roads-neon-core",
      "places-cities",
      "case-links",
      "case-school-points",
      "case-school-labels",
      "roads-name-post2"
    ]);
    const calls: Array<[string, string, unknown]> = [];
    const fakeMap = {
      getLayer: (id: string) => (presentLayers.has(id) ? { id } : undefined),
      setPaintProperty: (layerId: string, name: string, value: unknown) => {
        calls.push([layerId, name, value]);
      }
    };

    const applied = applyMapTheme(fakeMap, true);
    expect(applied.background).toBe("#161926");
    expect(calls).toContainEqual(["background", "background-color", "#161926"]);
    expect(calls).toContainEqual(["water", "fill-color", "#131829"]);
    expect(calls).toContainEqual(["case-links", "line-color", "#64d8e9"]);
    expect(calls).toContainEqual(["case-school-labels", "text-color", "#f2f5f8"]);
    expect(calls).toContainEqual(["case-school-labels", "text-halo-color", "#121724"]);
    expect(calls).toContainEqual(["roads-name-post2", "text-color", "#c0cad7"]);
    expect(calls.some(([layerId]) => layerId === "osm-raster")).toBe(false);
  });

  it("applies native osm-raster dimming in dark mode and resets it in light mode", () => {
    const presentLayers = new Set(["background", "osm-raster", "case-links", "case-school-points", "case-school-labels"]);
    const calls: Array<[string, string, unknown]> = [];
    const fakeMap = {
      getLayer: (id: string) => (presentLayers.has(id) ? { id } : undefined),
      setPaintProperty: (layerId: string, name: string, value: unknown) => {
        calls.push([layerId, name, value]);
      }
    };

    applyMapTheme(fakeMap, true);
    expect(calls).toContainEqual(["osm-raster", "raster-brightness-max", 0.58]);
    expect(calls).toContainEqual(["osm-raster", "raster-saturation", -0.35]);
    expect(calls.some(([layerId]) => layerId === "roads-name-post2")).toBe(false);

    calls.length = 0;
    applyMapTheme(fakeMap, false);
    expect(calls).toContainEqual(["osm-raster", "raster-brightness-max", 1]);
    expect(calls).toContainEqual(["osm-raster", "raster-saturation", 0]);
    expect(calls).toContainEqual(["case-school-labels", "text-color", "#172033"]);
    expect(calls).toContainEqual(["case-school-labels", "text-halo-color", "#ffffff"]);
  });
});
