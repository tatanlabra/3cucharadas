import "./style.css";
import * as echarts from "echarts/core";
import { ScatterChart, CustomChart } from "echarts/charts";
import {
  GridComponent,
  TooltipComponent,
  MarkLineComponent,
  LegendComponent,
} from "echarts/components";
import { CanvasRenderer } from "echarts/renderers";
import type { ECharts } from "echarts/core";

echarts.use([
  ScatterChart,
  CustomChart,
  GridComponent,
  TooltipComponent,
  MarkLineComponent,
  LegendComponent,
  CanvasRenderer,
]);

type Lang = "es" | "en";

interface DimInfo {
  id: string;
  es: string;
  en: string;
  short_es: string;
  short_en: string;
}

interface PermItem {
  id: string;
  dim: string;
  es: string;
  en: string;
  lvl: "communal" | "uv_rsh" | "uv_env";
  w: number;
  b_com: number;
  lo_com: number;
  hi_com: number;
  q_com: number;
  b_reg: number;
  lo_reg: number;
  hi_reg: number;
  q_reg: number;
}

// [x_pp, y_pp, pt_id, dom_i, cos7, dist_km, uv_i, com_i, ig_i, uv_j, com_j, ig_j, p7_i, p7_j]
type FalseTwinTuple = [
  number, number, number, number, number, number,
  string, string, number,
  string, string, number,
  number[], number[]
];

// [x_pp, y_pp, pt_id, dom_i, com_i, com_j]
type BgTuple = [number, number, number, number, string, string];

interface InteractivePayload {
  schema: string;
  data_mode: string;
  data_provenance: string;
  is_simulated: boolean;
  dimensions: DimInfo[];
  communes: Record<string, string>;
  fig2_permeability: {
    refs: { ig18_com: number; uv16_com: number; ig18_reg: number; uv16_reg: number };
    indicators: PermItem[];
  };
  fig5_wombling: {
    n_total_edges: number;
    n_false_twins: number;
    n_near_scalar: number;
    share_among_near_scalar: number;
    scalar_tol_pp: number;
    l1_p90_pp: number;
    cos_p90: number;
    bg_sample_count: number;
    bootstrap_ari_7d: number;
    multi_uv_2plus_share: number;
    false_twins: FalseTwinTuple[];
    bg_sample: BgTuple[];
  };
}

const PAIR_LABELS: Record<Lang, string[]> = {
  es: ["Intra-comuna", "Inter-comuna (misma región)", "Inter-región"],
  en: ["Within commune", "Cross-commune (same region)", "Cross-region"],
};

const LEVEL_LABELS: Record<Lang, Record<string, string>> = {
  es: {
    communal: "Nivel comunal (imputado igual a cada UV)",
    uv_rsh: "Nivel UV — RSH",
    uv_env: "Nivel UV — Entorno / delitos / acceso",
  },
  en: {
    communal: "Communal level (constant within commune)",
    uv_rsh: "UV level — Social Registry (RSH)",
    uv_env: "UV level — Environment / crime / access",
  },
};

function getLang(): Lang {
  const raw = (document.documentElement.getAttribute("lang") || "es").toLowerCase();
  return raw.startsWith("en") ? "en" : "es";
}

function isDarkTheme(): boolean {
  const dt = document.documentElement.getAttribute("data-theme");
  return dt === "academic-night" || dt === "tokyo-night" || dt === "dark";
}

function fmt(val: number, lang: Lang, dec = 2): string {
  const s = val.toFixed(dec);
  return lang === "es" ? s.replace(".", ",") : s;
}

function fmtSigned(val: number, lang: Lang, dec = 2): string {
  const sign = val >= 0 ? "+" : "−";
  return `${sign}${fmt(Math.abs(val), lang, dec)}`;
}

function esc(s: string): string {
  return s
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function palette(dark: boolean) {
  return dark
    ? {
        bg: "transparent",
        ink: "#edf2f7",
        muted: "#aeb9c9",
        grid: "#364154",
        panel: "#202838",
        com: "#f59e0b",
        rsh: "#56cfe1",
        env: "#a78bfa",
        ft: "#f59e0b",
        ftHl: "#38f9d7",
        bgDot: "rgba(148, 163, 184, 0.34)",
        ref18: "#56cfe1",
        ref16: "#34d399",
      }
    : {
        bg: "transparent",
        ink: "#1b2a41",
        muted: "#526071",
        grid: "#cbd5e1",
        panel: "#f1ede4",
        com: "#b45309",
        rsh: "#176b7b",
        env: "#6d28d9",
        ft: "#c2410c",
        ftHl: "#0d9488",
        bgDot: "rgba(100, 116, 139, 0.30)",
        ref18: "#176b7b",
        ref16: "#059669",
      };
}

function wireExpandButton(host: HTMLElement, btn: HTMLButtonElement) {
  btn.addEventListener("click", () => {
    const link = host.querySelector<HTMLAnchorElement>("[data-fronteras-fallback] a.image-popup");
    if (link) link.click();
  });
}

function createEl<K extends keyof HTMLElementTagNameMap>(
  tag: K,
  cls?: string,
  text?: string
): HTMLElementTagNameMap[K] {
  const el = document.createElement(tag);
  if (cls) el.className = cls;
  if (text !== undefined) el.textContent = text;
  return el;
}

const activeRenderers: Array<() => void> = [];
const activeCharts: ECharts[] = [];

function mountFig2Permeability(host: HTMLElement, payload: InteractivePayload, lang: Lang) {
  const mount = host.querySelector<HTMLElement>(".fc-mount");
  if (!mount) return;
  const es = lang === "es";

  let borderMode: "com" | "reg" = "com";
  let subsetMode: "all" | "uv16" | "sig" = "all";

  const root = createEl("div", "fc-widget");
  if (payload.is_simulated) {
    root.append(
      createEl(
        "div",
        "fc-sim-pill",
        es
          ? "SIMULACIÓN SINTÉTICA (19 INDICADORES [0,1] CALIBRADOS A BIDAT) · REEMPLAZAR CON DATOS OFICIALES EL 10 DE DICIEMBRE DE 2026"
          : "SYNTHETIC SIMULATION (19 [0,1] INDICATORS CALIBRATED TO BIDAT) · REPLACE WITH OFFICIAL BIDAT RELEASE ON DEC 10, 2026"
      )
    );
  }

  const header = createEl("div", "fc-header");
  const tg = createEl("div", "fc-title-group");
  tg.append(
    createEl(
      "p",
      "fc-title",
      es
        ? "Permeabilidad fronteriza interactiva de los 18 indicadores del SIVUST"
        : "Interactive border permeability across all 18 SIVUST indicators"
    ),
    createEl(
      "p",
      "fc-subtitle",
      es
        ? "Pase el cursor sobre cualquier indicador para inspeccionar β, IC 95 %, significancia BH-FDR y peso nominal AFE."
        : "Hover over any indicator to inspect β, 95% CI, BH-FDR significance, and nominal EFA weight."
    )
  );
  const expandBtn = createEl("button", "fc-expand-btn", es ? "Ampliar lámina SVG" : "Expand SVG plate");
  expandBtn.type = "button";
  wireExpandButton(host, expandBtn);
  header.append(tg, expandBtn);
  root.append(header);

  const toolbar = createEl("div", "fc-toolbar");
  const borderSeg = createEl("div", "fc-seg");
  borderSeg.setAttribute("role", "group");
  borderSeg.setAttribute("aria-label", es ? "Tipo de frontera" : "Border type");
  const btnCom = createEl("button", undefined, es ? "Frontera comunal" : "Communal border");
  const btnReg = createEl("button", undefined, es ? "Frontera regional" : "Regional border");
  btnCom.type = "button";
  btnReg.type = "button";
  borderSeg.append(btnCom, btnReg);

  const subSeg = createEl("div", "fc-seg");
  subSeg.setAttribute("role", "group");
  subSeg.setAttribute("aria-label", es ? "Filtro de indicadores" : "Indicator filter");
  const btnAll = createEl("button", undefined, es ? "Todos (18)" : "All (18)");
  const btnUv16 = createEl("button", undefined, es ? "Solo 16 a escala UV" : "16 UV-native only");
  const btnSig = createEl("button", undefined, es ? "Significativos (q < 0,05)" : "Significant (q < 0.05)");
  btnAll.type = "button";
  btnUv16.type = "button";
  btnSig.type = "button";
  subSeg.append(btnAll, btnUv16, btnSig);
  toolbar.append(borderSeg, subSeg);
  root.append(toolbar);

  const chartBox = createEl("div", "fc-canvas fc-canvas--perm");
  chartBox.setAttribute("role", "img");
  chartBox.setAttribute(
    "aria-label",
    es
      ? "Gráfico forest plot interactivo de permeabilidad fronteriza en los 18 indicadores del SIVUST"
      : "Interactive forest plot of border permeability across the 18 SIVUST indicators"
  );
  const statusLine = createEl("p", "fc-status");
  root.append(chartBox, statusLine);

  mount.replaceChildren(root);
  host.dataset.chartState = "ready";

  const chart = echarts.init(chartBox, undefined, { renderer: "canvas" });
  activeCharts.push(chart);

  function render() {
    btnCom.setAttribute("aria-pressed", String(borderMode === "com"));
    btnReg.setAttribute("aria-pressed", String(borderMode === "reg"));
    btnAll.setAttribute("aria-pressed", String(subsetMode === "all"));
    btnUv16.setAttribute("aria-pressed", String(subsetMode === "uv16"));
    btnSig.setAttribute("aria-pressed", String(subsetMode === "sig"));

    const pal = palette(isDarkTheme());
    const refs = payload.fig2_permeability.refs;
    const ref18 = borderMode === "com" ? refs.ig18_com : refs.ig18_reg;
    const ref16 = borderMode === "com" ? refs.uv16_com : refs.uv16_reg;

    let rows = payload.fig2_permeability.indicators.slice();
    if (subsetMode === "uv16") rows = rows.filter((r) => r.lvl !== "communal");
    if (subsetMode === "sig") {
      rows = rows.filter((r) => (borderMode === "com" ? r.q_com : r.q_reg) < 0.05);
    }
    rows.sort((a, b) =>
      borderMode === "com" ? a.b_com - b.b_com : a.b_reg - b.b_reg
    );

    const nSig = rows.filter((r) => (borderMode === "com" ? r.q_com : r.q_reg) < 0.05).length;
    statusLine.textContent = es
      ? `Mostrando ${rows.length} indicadores (${nSig} significativos tras ajuste BH-FDR q < 0,05) · Líneas verticales: IGVUST-18 (${fmtSigned(ref18, lang)} pp) y UV-16 (${fmtSigned(ref16, lang)} pp).`
      : `Showing ${rows.length} indicators (${nSig} significant after BH-FDR q < 0.05) · Vertical guides: IGVUST-18 (${fmtSigned(ref18, lang)} pp) and UV-16 (${fmtSigned(ref16, lang)} pp).`;

    const yCats = rows.map((r) => (es ? r.es : r.en));
    const colorOf = (lvl: PermItem["lvl"]) =>
      lvl === "communal" ? pal.com : lvl === "uv_rsh" ? pal.rsh : pal.env;

    // Custom series data: [yIdx, beta, lo, hi, q, lvlIdx]
    const customData = rows.map((r, idx) => {
      const b = borderMode === "com" ? r.b_com : r.b_reg;
      const lo = borderMode === "com" ? r.lo_com : r.lo_reg;
      const hi = borderMode === "com" ? r.hi_com : r.hi_reg;
      const q = borderMode === "com" ? r.q_com : r.q_reg;
      return {
        value: [idx, b, lo, hi, q],
        item: r,
      };
    });

    const allVals = customData.flatMap((d) => [d.value[2], d.value[3], 0, ref18, ref16]);
    const minX = Math.min(-2.2, Math.floor(Math.min(...allVals) - 0.8));
    const maxX = Math.max(2.5, Math.ceil(Math.max(...allVals) + 1.2));

    chart.setOption(
      {
        animation: false,
        backgroundColor: pal.bg,
        grid: { left: 195, right: 28, top: 24, bottom: 44, containLabel: false },
        tooltip: {
          trigger: "item",
          confine: true,
          backgroundColor: pal.panel,
          borderColor: pal.grid,
          textStyle: { color: pal.ink, fontSize: 12 },
          formatter: (params: unknown) => {
            const p = params as { data?: { item?: PermItem; value?: number[] } };
            const it = p.data?.item;
            if (!it) return "";
            const b = borderMode === "com" ? it.b_com : it.b_reg;
            const lo = borderMode === "com" ? it.lo_com : it.lo_reg;
            const hi = borderMode === "com" ? it.hi_com : it.hi_reg;
            const q = borderMode === "com" ? it.q_com : it.q_reg;
            const sigTxt =
              q < 0.05
                ? es
                  ? "Significativo (BH-FDR q < 0,05)"
                  : "Significant (BH-FDR q < 0.05)"
                : es
                  ? "No significativo (q ≥ 0,05)"
                  : "Not significant (q ≥ 0.05)";
            return [
              `<strong>${esc(es ? it.es : it.en)}</strong>`,
              `${esc(LEVEL_LABELS[lang][it.lvl])}`,
              `${es ? "Peso nominal AFE" : "Nominal EFA weight"}: <strong>${fmt(it.w, lang, 1)}%</strong>`,
              `${es ? "Salto controlado β" : "Controlled jump β"}: <strong>${fmtSigned(b, lang, 2)} pp</strong>`,
              `${es ? "IC 95 % (bloques 2 vías)" : "95% CI (2-way cluster)"}: [${fmt(lo, lang, 2)}; ${fmt(hi, lang, 2)}] pp`,
              `BH-FDR q = ${fmt(q, lang, 4)} · ${sigTxt}`,
            ].join("<br>");
          },
        },
        xAxis: {
          type: "value",
          min: minX,
          max: maxX,
          name: es
            ? "Salto fronterizo controlado (pp escala 0–100 · IC 95 %)"
            : "Controlled border jump (0–100 scale pp · 95% CI)",
          nameLocation: "middle",
          nameGap: 28,
          nameTextStyle: { color: pal.muted, fontSize: 11 },
          axisLabel: { color: pal.muted, fontSize: 11 },
          splitLine: { lineStyle: { color: pal.grid, type: "dotted", opacity: 0.65 } },
        },
        yAxis: {
          type: "category",
          data: yCats,
          axisLabel: {
            color: pal.ink,
            fontSize: 11,
            width: 185,
            overflow: "truncate",
          },
          axisLine: { lineStyle: { color: pal.grid } },
          axisTick: { show: false },
        },
        series: [
          {
            type: "custom",
            name: "CI",
            silent: true,
            renderItem: (
              _params: unknown,
              api: {
                value: (idx: number) => number;
                coord: (val: [number, number]) => [number, number];
              }
            ) => {
              const yIdx = api.value(0);
              const lo = api.value(2);
              const hi = api.value(3);
              const item = rows[yIdx];
              const col = colorOf(item.lvl);
              const pLo = api.coord([lo, yIdx]);
              const pHi = api.coord([hi, yIdx]);
              return {
                type: "line",
                shape: { x1: pLo[0], y1: pLo[1], x2: pHi[0], y2: pHi[1] },
                style: { stroke: col, lineWidth: 2.2, opacity: 0.9 },
              };
            },
            data: customData,
          },
          {
            type: "scatter",
            name: "Beta",
            z: 5,
            symbolSize: (_val: unknown, params: { data?: { item?: PermItem } }) =>
              params.data?.item?.lvl === "communal" ? 12 : 10,
            symbol: (_val: unknown, params: { data?: { item?: PermItem } }) => {
              const lvl = params.data?.item?.lvl;
              return lvl === "communal" ? "rect" : lvl === "uv_env" ? "diamond" : "circle";
            },
            data: customData.map((d) => {
              const col = colorOf(d.item.lvl);
              const sig = d.value[4] < 0.05;
              return {
                value: [d.value[1], d.value[0]],
                item: d.item,
                itemStyle: {
                  color: sig ? col : isDarkTheme() ? "#171c26" : "#faf7f0",
                  borderColor: col,
                  borderWidth: 2.2,
                },
              };
            }),
            markLine: {
              symbol: "none",
              silent: true,
              label: { fontSize: 10, color: pal.muted, position: "insideEndTop" },
              data: [
                { xAxis: 0, lineStyle: { color: pal.grid, type: "solid", width: 1.4 }, label: { show: false } },
                {
                  xAxis: ref18,
                  lineStyle: { color: pal.ref18, type: "dashed", width: 1.3 },
                  label: { formatter: "IGVUST-18", color: pal.ref18 },
                },
                {
                  xAxis: ref16,
                  lineStyle: { color: pal.ref16, type: "dotted", width: 1.5 },
                  label: { formatter: "UV-16", color: pal.ref16, position: "insideStartTop" },
                },
              ],
            },
          },
        ],
      },
      true
    );
  }

  btnCom.addEventListener("click", () => { borderMode = "com"; render(); });
  btnReg.addEventListener("click", () => { borderMode = "reg"; render(); });
  btnAll.addEventListener("click", () => { subsetMode = "all"; render(); });
  btnUv16.addEventListener("click", () => { subsetMode = "uv16"; render(); });
  btnSig.addEventListener("click", () => { subsetMode = "sig"; render(); });

  render();
  activeRenderers.push(render);
}

function mountFig5Wombling(host: HTMLElement, payload: InteractivePayload, lang: Lang) {
  const mount = host.querySelector<HTMLElement>(".fc-mount");
  if (!mount) return;
  const es = lang === "es";
  const w = payload.fig5_wombling;
  const dims = payload.dimensions;
  const communes = payload.communes;

  let pairFilter = "all"; // "all" | "0" | "1" | "2"
  let dimFilter = "all";  // "all" | "0".."6"
  let showBg = true;
  let searchComCode = "";
  let selectedFt: FalseTwinTuple | null = w.false_twins[0] ?? null;

  const root = createEl("div", "fc-widget");
  if (payload.is_simulated) {
    root.append(
      createEl(
        "div",
        "fc-sim-pill",
        es
          ? "SIMULACIÓN SINTÉTICA (19 INDICADORES [0,1] CALIBRADOS A BIDAT) · REEMPLAZAR CON DATOS OFICIALES EL 10 DE DICIEMBRE DE 2026"
          : "SYNTHETIC SIMULATION (19 [0,1] INDICATORS CALIBRATED TO BIDAT) · REPLACE WITH OFFICIAL BIDAT RELEASE ON DEC 10, 2026"
      )
    );
  }

  const header = createEl("div", "fc-header");
  const tg = createEl("div", "fc-title-group");
  tg.append(
    createEl(
      "p",
      "fc-title",
      es
        ? `Explorador interactivo de "gemelos falsos" (${w.n_false_twins.toLocaleString("es-CL")} pares críticos + ${w.bg_sample_count.toLocaleString("es-CL")} aristas de fondo)`
        : `Interactive "false twins" scatter explorer (${w.n_false_twins.toLocaleString("en-GB")} critical pairs + ${w.bg_sample_count.toLocaleString("en-GB")} background edges)`
    ),
    createEl(
      "p",
      "fc-subtitle",
      es
        ? "Haga clic en cualquier punto naranja para comparar cara a cara los perfiles 7D de ambas Unidades Vecinales contiguas."
        : "Click any highlighted dot to compare the 7D vulnerability profiles of both neighboring Neighborhood Units side by side."
    )
  );
  const expandBtn = createEl("button", "fc-expand-btn", es ? "Ampliar lámina SVG" : "Expand SVG plate");
  expandBtn.type = "button";
  wireExpandButton(host, expandBtn);
  header.append(tg, expandBtn);
  root.append(header);

  // Filters toolbar
  const toolbar = createEl("div", "fc-toolbar");

  const pairWrap = createEl("label", "fc-control");
  pairWrap.append(createEl("span", undefined, es ? "Borde:" : "Border:"));
  const pairSel = createEl("select");
  pairSel.append(new Option(es ? "Todos los bordes" : "All borders", "all"));
  PAIR_LABELS[lang].forEach((lbl, idx) => pairSel.append(new Option(lbl, String(idx))));
  pairWrap.append(pairSel);

  const dimWrap = createEl("label", "fc-control");
  dimWrap.append(createEl("span", undefined, es ? "Dimensión:" : "Dimension:"));
  const dimSel = createEl("select");
  dimSel.append(new Option(es ? "Todas (7)" : "All (7)", "all"));
  dims.forEach((d, idx) => dimSel.append(new Option(es ? d.short_es : d.short_en, String(idx))));
  dimWrap.append(dimSel);

  const comWrap = createEl("label", "fc-control");
  comWrap.append(createEl("span", undefined, es ? "Comuna:" : "Commune:"));
  const listId = `fc-com-list-${Math.random().toString(36).slice(2, 8)}`;
  const comInput = createEl("input");
  comInput.type = "search";
  comInput.setAttribute("list", listId);
  comInput.placeholder = es ? "Buscar comuna…" : "Search commune…";
  const datalist = createEl("datalist");
  datalist.id = listId;
  const comEntries = Object.entries(communes).sort((a, b) => a[1].localeCompare(b[1], es ? "es-CL" : "en-GB"));
  const nameToCode = new Map<string, string>();
  for (const [code, name] of comEntries) {
    datalist.append(new Option(name));
    nameToCode.set(name.toLowerCase(), code);
  }
  comWrap.append(comInput, datalist);

  const bgLbl = createEl("label", "fc-check");
  const bgChk = createEl("input");
  bgChk.type = "checkbox";
  bgChk.checked = true;
  bgLbl.append(bgChk, createEl("span", undefined, es ? "Mostrar fondo muestral (2.000)" : "Show background sample (2,000)"));

  toolbar.append(pairWrap, dimWrap, comWrap, bgLbl);
  root.append(toolbar);

  const chartBox = createEl("div", "fc-canvas");
  chartBox.setAttribute("role", "img");
  chartBox.setAttribute(
    "aria-label",
    es
      ? `Gráfico de dispersión interactivo de salto escalar IGVUST frente a distancia multivariada L1 18D con ${w.n_false_twins} pares de gemelos falsos`
      : `Interactive scatter plot of scalar IGVUST jump versus 18D L1 multivariate distance highlighting ${w.n_false_twins} false-twin pairs`
  );
  const statusLine = createEl("p", "fc-status");
  const cardBox = createEl("div", "fc-card");
  cardBox.setAttribute("aria-live", "polite");

  root.append(chartBox, statusLine, cardBox);
  mount.replaceChildren(root);
  host.dataset.chartState = "ready";

  const chart = echarts.init(chartBox, undefined, { renderer: "canvas" });
  activeCharts.push(chart);

  function renderCard(ft: FalseTwinTuple | null) {
    cardBox.replaceChildren();
    if (!ft) {
      cardBox.append(
        createEl(
          "p",
          "fc-card-meta",
          es
            ? "Ningún gemelo falso coincide con el filtro actual. Limpie la comuna o el filtro para inspeccionar un par."
            : "No false-twin edge matches the current filter. Clear filters to inspect a pair."
        )
      );
      return;
    }
    const [xPp, yPp, ptId, domI, cos7, distKm, uvI, comI, igI, uvJ, comJ, igJ, p7I, p7J] = ft;
    const comNameA = communes[comI] || comI;
    const comNameB = communes[comJ] || comJ;
    const domLabel = es ? dims[domI].es : dims[domI].en;

    const head = createEl("div", "fc-card-head");
    head.append(
      createEl(
        "div",
        "fc-card-pair",
        `${comNameA} (UV ${uvI}) ↔ ${comNameB} (UV ${uvJ})`
      ),
      createEl(
        "div",
        "fc-card-meta",
        es
          ? `${PAIR_LABELS.es[ptId]} · |Δ IGVUST| = ${fmt(xPp, lang, 2)} pp · L1 18D = ${fmt(yPp, lang, 2)} pp · cos 7D = ${fmt(cos7, lang, 3)} · ${fmt(distKm, lang, 1)} km · quiebre dominante: ${domLabel}`
          : `${PAIR_LABELS.en[ptId]} · |Δ IGVUST| = ${fmt(xPp, lang, 2)} pp · 18D L1 = ${fmt(yPp, lang, 2)} pp · 7D cos = ${fmt(cos7, lang, 3)} · ${fmt(distKm, lang, 1)} km · dominant cliff: ${domLabel}`
      )
    );

    const leg = createEl("div", "fc-legend-pair");
    const legA = createEl("span");
    legA.innerHTML = `<span class="fc-swatch fc-swatch--a"></span><strong>${esc(comNameA)} · UV ${esc(uvI)}</strong> (IGVUST ${fmt(igI, lang, 1)})`;
    const legB = createEl("span");
    legB.innerHTML = `<span class="fc-swatch fc-swatch--b"></span><strong>${esc(comNameB)} · UV ${esc(uvJ)}</strong> (IGVUST ${fmt(igJ, lang, 1)})`;
    leg.append(legA, legB);

    const bars = createEl("div", "fc-bars-7d");
    dims.forEach((d, idx) => {
      const va = p7I[idx] ?? 0;
      const vb = p7J[idx] ?? 0;
      const row = createEl("div", idx === domI ? "fc-bar-row fc-bar-row--dom" : "fc-bar-row");
      const lbl = createEl("span", undefined, (es ? d.short_es : d.short_en) + (idx === domI ? " ★" : ""));
      const tracks = createEl("div", "fc-bar-tracks");
      const ta = createEl("div", "fc-track");
      const fa = createEl("div", "fc-fill--a");
      fa.style.width = `${Math.max(0, Math.min(100, va))}%`;
      ta.append(fa);
      const tb = createEl("div", "fc-track");
      const fb = createEl("div", "fc-fill--b");
      fb.style.width = `${Math.max(0, Math.min(100, vb))}%`;
      tb.append(fb);
      tracks.append(ta, tb);
      const vals = createEl("span", "fc-bar-vals", `${fmt(va, lang, 1)} vs ${fmt(vb, lang, 1)}`);
      row.append(lbl, tracks, vals);
      bars.append(row);
    });

    cardBox.append(head, leg, bars);
  }

  function render() {
    const pal = palette(isDarkTheme());
    const matchesCom = (cA: string, cB: string) =>
      !searchComCode || cA === searchComCode || cB === searchComCode;

    const ftFiltered = w.false_twins.filter((t) => {
      if (pairFilter !== "all" && String(t[2]) !== pairFilter) return false;
      if (dimFilter !== "all" && String(t[3]) !== dimFilter) return false;
      return matchesCom(t[7], t[10]);
    });

    const bgFiltered = showBg
      ? w.bg_sample.filter((t) => {
          if (pairFilter !== "all" && String(t[2]) !== pairFilter) return false;
          if (dimFilter !== "all" && String(t[3]) !== dimFilter) return false;
          return matchesCom(t[4], t[5]);
        })
      : [];

    if (selectedFt && !ftFiltered.includes(selectedFt)) {
      selectedFt = ftFiltered[0] ?? null;
    } else if (!selectedFt && ftFiltered.length) {
      selectedFt = ftFiltered[0];
    }

    const activeComTxt = searchComCode ? ` · ${communes[searchComCode] || searchComCode}` : "";
    statusLine.textContent = es
      ? `Mostrando ${ftFiltered.length} de ${w.n_false_twins} "gemelos falsos"${showBg ? ` + ${bgFiltered.length} aristas de fondo` : ""}${activeComTxt} (universo total: ${w.n_total_edges.toLocaleString("es-CL")} aristas rook).`
      : `Showing ${ftFiltered.length} of ${w.n_false_twins} "false twins"${showBg ? ` + ${bgFiltered.length} background edges` : ""}${activeComTxt} (full universe: ${w.n_total_edges.toLocaleString("en-GB")} rook edges).`;

    const maxX = Math.max(16, ...bgFiltered.map((t) => t[0]), ...ftFiltered.map((t) => t[0])) * 1.03;
    const maxY = Math.max(18, ...bgFiltered.map((t) => t[1]), ...ftFiltered.map((t) => t[1])) * 1.06;

    const series: unknown[] = [];
    if (showBg) {
      series.push({
        name: es ? "Otras aristas rook (muestra)" : "Other rook edges (sample)",
        type: "scatter",
        symbolSize: 5,
        large: true,
        itemStyle: { color: pal.bgDot },
        data: bgFiltered.map((t) => ({
          value: [t[0], t[1]],
          bg: t,
        })),
      });
    }

    series.push({
      name: es ? `"Gemelos falsos" (${ftFiltered.length})` : `"False twins" (${ftFiltered.length})`,
      type: "scatter",
      z: 6,
      symbolSize: (_v: unknown, p: { data?: { ft?: FalseTwinTuple } }) =>
        p.data?.ft === selectedFt ? 13 : 7.5,
      itemStyle: {
        color: pal.ft,
        opacity: 0.84,
      },
      emphasis: {
        scale: 1.45,
        itemStyle: { borderColor: pal.ink, borderWidth: 1.5, opacity: 1 },
      },
      data: ftFiltered.map((t) => ({
        value: [t[0], t[1]],
        ft: t,
        itemStyle:
          t === selectedFt
            ? { color: pal.ftHl, borderColor: pal.ink, borderWidth: 2, opacity: 1 }
            : undefined,
      })),
      markLine: {
        symbol: "none",
        silent: true,
        label: { fontSize: 10, color: pal.muted },
        data: [
          {
            xAxis: w.scalar_tol_pp,
            lineStyle: { color: pal.ref18, type: "dashed", width: 1.3 },
            label: { formatter: "≤ 2 pp", position: "insideEndTop", color: pal.ref18 },
          },
          {
            yAxis: w.l1_p90_pp,
            lineStyle: { color: pal.env, type: "dotted", width: 1.3 },
            label: { formatter: `L1 p90 (${fmt(w.l1_p90_pp, lang, 1)})`, position: "insideEndTop", color: pal.env },
          },
          [
            { coord: [0, 0], lineStyle: { color: pal.grid, type: "dashDot", width: 1 } },
            { coord: [Math.min(maxX, maxY), Math.min(maxX, maxY)] },
          ],
        ],
      },
    });

    chart.setOption(
      {
        animation: false,
        backgroundColor: pal.bg,
        grid: { left: 58, right: 24, top: 34, bottom: 48 },
        legend: {
          top: 2,
          right: 8,
          textStyle: { color: pal.muted, fontSize: 11 },
        },
        tooltip: {
          trigger: "item",
          confine: true,
          backgroundColor: pal.panel,
          borderColor: pal.grid,
          textStyle: { color: pal.ink, fontSize: 12 },
          formatter: (params: unknown) => {
            const p = params as { data?: { ft?: FalseTwinTuple; bg?: BgTuple } };
            if (p.data?.ft) {
              const t = p.data.ft;
              const cA = communes[t[7]] || t[7];
              const cB = communes[t[10]] || t[10];
              const dom = es ? dims[t[3]].es : dims[t[3]].en;
              return [
                `<strong>${esc(cA)} (UV ${esc(t[6])}) ↔ ${esc(cB)} (UV ${esc(t[9])})</strong>`,
                `${esc(PAIR_LABELS[lang][t[2]])} · ${fmt(t[5], lang, 1)} km`,
                `|Δ IGVUST|: <strong>${fmt(t[0], lang, 2)} pp</strong> · L1 18D: <strong>${fmt(t[1], lang, 2)} pp</strong>`,
                `${es ? "Coseno 7D" : "7D cosine"}: ${fmt(t[4], lang, 3)} · ${es ? "Quiebre" : "Cliff"}: ${esc(dom)}`,
                `<em>${es ? "Clic para comparar perfiles 7D abajo" : "Click to compare 7D profiles below"}</em>`,
              ].join("<br>");
            }
            if (p.data?.bg) {
              const b = p.data.bg;
              const cA = communes[b[4]] || b[4];
              const cB = communes[b[5]] || b[5];
              return [
                `<strong>${esc(cA)} ↔ ${esc(cB)}</strong>`,
                `${esc(PAIR_LABELS[lang][b[2]])}`,
                `|Δ IGVUST|: ${fmt(b[0], lang, 2)} pp · L1 18D: ${fmt(b[1], lang, 2)} pp`,
              ].join("<br>");
            }
            return "";
          },
        },
        xAxis: {
          type: "value",
          min: 0,
          max: Number(maxX.toFixed(1)),
          name: es ? "|Δ IGVUST escalar| (pp escala 0–100)" : "|Δ scalar IGVUST| (0–100 scale pp)",
          nameLocation: "middle",
          nameGap: 30,
          nameTextStyle: { color: pal.muted, fontSize: 11 },
          axisLabel: { color: pal.muted, fontSize: 11 },
          splitLine: { lineStyle: { color: pal.grid, type: "dotted", opacity: 0.55 } },
        },
        yAxis: {
          type: "value",
          min: 0,
          max: Number(maxY.toFixed(1)),
          name: es ? "Distancia L1 18D (pp ponderados)" : "18D L1 distance (weighted pp)",
          nameLocation: "middle",
          nameGap: 40,
          nameTextStyle: { color: pal.muted, fontSize: 11 },
          axisLabel: { color: pal.muted, fontSize: 11 },
          splitLine: { lineStyle: { color: pal.grid, type: "dotted", opacity: 0.55 } },
        },
        series,
      },
      true
    );

    renderCard(selectedFt);
  }

  chart.on("click", (params: unknown) => {
    const p = params as { data?: { ft?: FalseTwinTuple } };
    if (p.data?.ft) {
      selectedFt = p.data.ft;
      render();
    }
  });

  pairSel.addEventListener("change", () => { pairFilter = pairSel.value; render(); });
  dimSel.addEventListener("change", () => { dimFilter = dimSel.value; render(); });
  bgChk.addEventListener("change", () => { showBg = bgChk.checked; render(); });
  comInput.addEventListener("input", () => {
    const q = comInput.value.trim().toLowerCase();
    if (!q) {
      searchComCode = "";
      render();
      return;
    }
    const exact = nameToCode.get(q);
    if (exact) {
      searchComCode = exact;
      render();
      return;
    }
    const partial = comEntries.find(([, name]) => name.toLowerCase().includes(q));
    searchComCode = partial ? partial[0] : "__none__";
    render();
  });

  render();
  activeRenderers.push(render);
}

async function boot() {
  const hosts = Array.from(document.querySelectorAll<HTMLElement>("[data-fronteras-chart]"));
  if (!hosts.length) return;
  const dataUrl = hosts[0].dataset.chartData || "/assets/data/fronteras-chile/sivust19_interactive.json";
  const resp = await fetch(dataUrl, { cache: "no-cache" });
  if (!resp.ok) throw new Error(`interactive data HTTP ${resp.status}`);
  const payload = (await resp.json()) as InteractivePayload;
  const lang = getLang();

  for (const host of hosts) {
    const kind = host.dataset.fronterasChart;
    if (kind === "fig2-permeability") {
      mountFig2Permeability(host, payload, lang);
    } else if (kind === "fig5-wombling") {
      mountFig5Wombling(host, payload, lang);
    }
  }

  // Live theme sync with theme-toggle.js (data-theme="academic-night" <-> "light")
  const mo = new MutationObserver(() => {
    for (const fn of activeRenderers) fn();
  });
  mo.observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

  window.addEventListener("resize", () => {
    for (const ch of activeCharts) ch.resize();
  });
}

void boot().catch((err) => {
  console.warn("[fronteras-charts] fallback to static SVG:", err);
  document.querySelectorAll<HTMLElement>("[data-fronteras-chart]").forEach((h) => {
    h.dataset.chartState = "fallback";
  });
});
