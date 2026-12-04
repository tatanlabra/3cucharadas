#!/usr/bin/env node
/**
 * Paired local LCP/CLS benchmark using host Playwright Chromium (zero extra deps in repo).
 * Supports A/A calibration, A/B formal evaluation, and --inject-candidate-delay-ms falsification.
 */
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { homedir, loadavg, platform, cpus } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = resolve(__dirname, '..');
const SERVER_JS = join(REPO_ROOT, 'scripts/catastro_sii/serve_range_static.mjs');

function parseArgs(argv) {
  const opts = {
    pairs: 5,
    viewport: '1440x1000',
    dpr: 1,
    label: 'formal',
    portBase: 4061,
    windowMs: 5000,
    injectCandidateDelayMs: 0,
    mode: 'ab',
    pages: [
      'autopoiesis-iv=/ia/productividad/desarrollo/multiagente-penta-agent-autopoiesis-parte-iv/',
      'costos-cierre=/datos/educacion/politica-publica/costos-cierre-escolar-trayectorias/',
    ],
  };
  const customPages = [];
  for (let i = 2; i < argv.length; i += 1) {
    const k = argv[i];
    const v = argv[i + 1];
    if (k === '--baseline-root') { opts.baselineRoot = resolve(v); i += 1; }
    else if (k === '--candidate-root') { opts.candidateRoot = resolve(v); i += 1; }
    else if (k === '--output') { opts.output = resolve(v); i += 1; }
    else if (k === '--pairs') { opts.pairs = Number(v); i += 1; }
    else if (k === '--viewport') { opts.viewport = v; i += 1; }
    else if (k === '--dpr') { opts.dpr = Number(v); i += 1; }
    else if (k === '--label') { opts.label = v; i += 1; }
    else if (k === '--port-base') { opts.portBase = Number(v); i += 1; }
    else if (k === '--window-ms') { opts.windowMs = Number(v); i += 1; }
    else if (k === '--inject-candidate-delay-ms') { opts.injectCandidateDelayMs = Number(v); i += 1; }
    else if (k === '--mode') { opts.mode = v; i += 1; }
    else if (k === '--page') { customPages.push(v); i += 1; }
    else if (k === '--playwright-core') { opts.playwrightCore = resolve(v); i += 1; }
    else { throw new Error(`Unknown argument: ${k}`); }
  }
  if (customPages.length) opts.pages = customPages;
  if (!opts.baselineRoot || !opts.candidateRoot || !opts.output) {
    throw new Error('Required: --baseline-root --candidate-root --output');
  }
  return opts;
}

function resolvePlaywrightCore(explicitPath) {
  const candidates = [
    explicitPath,
    process.env.PLAYWRIGHT_CORE_PATH,
    resolve(REPO_ROOT, '../../penta-agent/tools/playwright-local-mcp/node_modules/playwright-core'),
  ].filter(Boolean);
  for (const p of candidates) {
    if (existsSync(p)) return p;
  }
  throw new Error(`Could not locate playwright-core. Tried: ${candidates.join(', ')}`);
}

function sha256(path) {
  return createHash('sha256').update(readFileSync(path)).digest('hex');
}

function median(values) {
  const sorted = [...values].sort((a, b) => a - b);
  const mid = Math.floor(sorted.length / 2);
  return sorted.length % 2 ? sorted[mid] : (sorted[mid - 1] + sorted[mid]) / 2;
}

function windowCls(entries) {
  let best = 0;
  let score = 0;
  let start = null;
  let previous = null;
  for (const e of [...entries].sort((a, b) => a.startTime - b.startTime)) {
    const t = e.startTime;
    if (start === null || t - previous >= 1000 || t - start >= 5000) {
      start = t;
      score = 0;
    }
    score += e.value;
    if (score > best) best = score;
    previous = t;
  }
  return best;
}

function assess(base, cand, mode = 'ab') {
  if (base === null || cand === null) return 'missing';
  if (mode === 'aa') {
    const rel = Math.abs(cand / base - 1);
    return cand <= 2500 && base <= 2500 && rel < 0.1 ? 'pass' : 'fail';
  }
  return cand <= 2500 && cand <= base * 1.1 ? 'pass' : 'fail';
}

const INIT_SCRIPT = (windowMs) => `(() => {
  if (window.__HERO_PERF_INIT__) return;
  window.__HERO_PERF_INIT__ = true;
  const state = { lcp: null, fcp: null, shifts: [], errors: [] };
  window.__HERO_PERF_STATE__ = state;
  try {
    new PerformanceObserver((list) => {
      const entries = list.getEntries();
      if (entries.length > 0) {
        const last = entries[entries.length - 1];
        state.lcp = {
          startTime: Math.round(last.startTime * 100) / 100,
          size: last.size,
          element: last.element && last.element.tagName ? last.element.tagName.toLowerCase() : null,
          url: last.url || null,
        };
      }
    }).observe({ type: 'largest-contentful-paint', buffered: true });
  } catch (e) { state.errors.push('lcp:' + e); }
  try {
    new PerformanceObserver((list) => {
      for (const e of list.getEntries()) {
        if (!e.hadRecentInput) {
          state.shifts.push({ value: e.value, startTime: e.startTime });
        }
      }
    }).observe({ type: 'layout-shift', buffered: true });
  } catch (e) { state.errors.push('cls:' + e); }
  try {
    new PerformanceObserver((list) => {
      for (const e of list.getEntries()) {
        if (e.name === 'first-contentful-paint') {
          state.fcp = Math.round(e.startTime * 100) / 100;
        }
      }
    }).observe({ type: 'paint', buffered: true });
  } catch (e) { state.errors.push('paint:' + e); }
  setTimeout(() => {
    window.__HERO_PERF_FINAL__ = {
      capturedAt: performance.now(),
      timeOrigin: performance.timeOrigin,
      url: location.href,
      visibility: document.visibilityState,
      readyState: document.readyState,
      state: JSON.parse(JSON.stringify(state)),
      navigation: performance.getEntriesByType('navigation').map((e) => e.toJSON()),
      resources: performance.getEntriesByType('resource').map((e) => e.toJSON()),
      device: { width: innerWidth, height: innerHeight, dpr: devicePixelRatio },
      h1Count: document.querySelectorAll('h1').length,
    };
  }, ${windowMs});
})();`;

async function waitForServer(port) {
  for (let i = 0; i < 50; i += 1) {
    try {
      const res = await fetch(`http://127.0.0.1:${port}/`);
      if (res.status < 500) return res;
    } catch {}
    await new Promise((r) => setTimeout(r, 150));
  }
  throw new Error(`Static server did not start on port ${port}`);
}

async function main() {
  const opts = parseArgs(process.argv);
  const [vw, vh] = opts.viewport.split('x').map(Number);
  mkdirSync(opts.output, { recursive: true });
  const dump = (name, obj) => writeFileSync(join(opts.output, name), JSON.stringify(obj, null, 2) + '\n');

  // Deterministic negative controls before touching browser
  const controls = [
    { name: 'missing', observed: assess(1000, null), expected: 'missing' },
    { name: 'regression', observed: assess(1000, 1200), expected: 'fail' },
    { name: 'absolute', observed: assess(3000, 2800), expected: 'fail' },
    { name: 'green', observed: assess(1000, 1050), expected: 'pass' },
    { name: 'aa-drift', observed: assess(1000, 850, 'aa'), expected: 'fail' },
    { name: 'cls-windows', observed: Number(windowCls([{ startTime: 0, value: 0.05 }, { startTime: 500, value: 0.06 }, { startTime: 2000, value: 0.08 }]).toFixed(2)), expected: 0.11 },
  ];
  if (!controls.every((c) => c.observed === c.expected)) {
    throw new Error(`Deterministic controls failed: ${JSON.stringify(controls)}`);
  }
  dump('measurement-controls.json', controls);

  if (!process.env.PLAYWRIGHT_BROWSERS_PATH) {
    const xdg = process.env.XDG_DATA_HOME || join(homedir(), '.local/share');
    process.env.PLAYWRIGHT_BROWSERS_PATH = join(xdg, 'ms-playwright');
  }
  const pwPath = resolvePlaywrightCore(opts.playwrightCore);
  const require = createRequire(import.meta.url);
  const { chromium } = require(pwPath);

  const pages = Object.fromEntries(opts.pages.map((entry) => {
    const idx = entry.indexOf('=');
    return [entry.slice(0, idx), entry.slice(idx + 1)];
  }));
  const roots = { baseline: opts.baselineRoot, candidate: opts.candidateRoot };
  const ports = { baseline: opts.portBase, candidate: opts.portBase + 1 };
  const servers = {};
  const rows = [];

  try {
    for (const side of ['baseline', 'candidate']) {
      servers[side] = spawn('node', [SERVER_JS, roots[side], String(ports[side]), '127.0.0.1'], { stdio: 'ignore' });
    }
    const headers = {};
    for (const side of ['baseline', 'candidate']) {
      const res = await waitForServer(ports[side]);
      headers[side] = Object.fromEntries(res.headers.entries());
      if (headers[side]['cache-control'] !== 'no-store') {
        throw new Error(`Expected Cache-Control: no-store on ${side}`);
      }
    }

    dump('settings.json', {
      label: opts.label,
      mode: opts.mode,
      pairs: opts.pairs,
      viewport: [vw, vh],
      dpr: opts.dpr,
      windowMs: opts.windowMs,
      injectCandidateDelayMs: opts.injectCandidateDelayMs,
      driver: 'playwright-core chromium (host pinned)',
      playwrightCorePath: pwPath,
      host: { platform: platform(), cpuCount: cpus().length },
      pages,
      roots,
      headers,
    });

    const pageEntries = Object.entries(pages);
    for (let pair = 1; pair <= opts.pairs; pair += 1) {
      for (let pageIndex = 0; pageIndex < pageEntries.length; pageIndex += 1) {
        const [pageKey, urlPath] = pageEntries[pageIndex];
        const order = (pair + pageIndex) % 2 ? ['baseline', 'candidate'] : ['candidate', 'baseline'];
        for (const side of order) {
          const browser = await chromium.launch({ headless: true });
          try {
            const context = await browser.newContext({
              viewport: { width: vw, height: vh },
              deviceScaleFactor: opts.dpr,
              colorScheme: 'light',
            });
            await context.addInitScript(INIT_SCRIPT(opts.windowMs));
            await context.route('**/*', async (route) => {
              const u = new URL(route.request().url());
              if (u.hostname !== '127.0.0.1') return route.abort();
              if (side === 'candidate' && opts.injectCandidateDelayMs > 0 && u.pathname.includes('heroes-v2')) {
                await new Promise((r) => setTimeout(r, opts.injectCandidateDelayMs));
              }
              return route.continue();
            });
            const page = await context.newPage();

            for (const temperature of ['cold', 'warm']) {
              const row = {
                pair, page: pageKey, side, temperature,
                startedAt: new Date().toISOString(),
                loadavgStart: loadavg(),
                missing: true,
              };
              try {
                if (temperature === 'cold') {
                  await page.goto(`http://127.0.0.1:${ports[side]}${urlPath}`, { waitUntil: 'load', timeout: 30000 });
                } else {
                  await page.reload({ waitUntil: 'load', timeout: 30000 });
                }
                await page.waitForFunction(() => Boolean(window.__HERO_PERF_FINAL__), null, { timeout: opts.windowMs + 15000 });
                const sample = await page.evaluate(() => window.__HERO_PERF_FINAL__);
                const lcp = sample.state.lcp ? sample.state.lcp.startTime : null;
                const cls = sample.state.errors.length === 0 ? windowCls(sample.state.shifts) : null;
                const heroRes = sample.resources.filter((r) => r.name.includes('heroes-v2'));
                row.metrics = {
                  lcp_ms: lcp,
                  lcp_element: sample.state.lcp ? sample.state.lcp.element : null,
                  lcp_url: sample.state.lcp ? sample.state.lcp.url : null,
                  fcp_ms: sample.state.fcp,
                  cls_session_window: cls,
                  dom_complete_ms: sample.navigation[0] ? Math.round(sample.navigation[0].domComplete * 10) / 10 : null,
                  hero_response_end_ms: heroRes[0] ? Math.round(heroRes[0].responseEnd * 10) / 10 : null,
                  hero_resource_count: heroRes.length,
                };
                row.hero_sha256 = {};
                for (const hr of heroRes) {
                  const p = decodeURIComponent(new URL(hr.name).pathname).replace(/^\/+/, '');
                  const full = join(roots[side], p);
                  if (existsSync(full)) row.hero_sha256['/' + p] = sha256(full);
                }
                row.missing = lcp === null || cls === null;
                row.loadavgEnd = loadavg();
                console.log(`${pair} ${pageKey} ${side} ${temperature}: lcp=${lcp} fcp=${row.metrics.fcp_ms} cls=${cls} heroEnd=${row.metrics.hero_response_end_ms}`);
              } catch (err) {
                row.error = String(err);
                console.log(`MISSING ${pair} ${pageKey} ${side} ${temperature}: ${row.error}`);
              }
              rows.push(row);
              dump('runs.json', rows);
            }
          } finally {
            await browser.close();
          }
        }
      }
    }
  } finally {
    for (const srv of Object.values(servers)) {
      srv.kill('SIGTERM');
    }
  }

  const groups = [];
  for (const pageKey of Object.keys(pages)) {
    for (const temperature of ['cold', 'warm']) {
      const grp = {
        baseline: rows.filter((r) => r.page === pageKey && r.temperature === temperature && r.side === 'baseline'),
        candidate: rows.filter((r) => r.page === pageKey && r.temperature === temperature && r.side === 'candidate'),
      };
      const medians = {};
      const maxCls = {};
      for (const side of ['baseline', 'candidate']) {
        const ok = grp[side].length === opts.pairs && grp[side].every((r) => !r.missing);
        medians[side] = ok ? Math.round(median(grp[side].map((r) => r.metrics.lcp_ms)) * 100) / 100 : null;
        maxCls[side] = ok ? Math.max(...grp[side].map((r) => r.metrics.cls_session_window)) : null;
      }
      const regPct = (medians.baseline > 0 && medians.candidate !== null)
        ? Math.round((medians.candidate / medians.baseline - 1) * 10000) / 100
        : null;
      const verdict = assess(medians.baseline, medians.candidate, opts.mode);
      const clsPass = maxCls.candidate !== null && maxCls.candidate <= 0.1;
      groups.push({
        page: pageKey,
        temperature,
        n_expected_each: opts.pairs,
        median_lcp_ms: medians,
        regression_percent: regPct,
        lcp_verdict: verdict,
        max_cls: maxCls,
        cls_pass: clsPass,
      });
    }
  }

  const missingRuns = rows.filter((r) => r.missing).length;
  const allPass = missingRuns === 0 && groups.every((g) => g.lcp_verdict === 'pass' && g.cls_pass);
  const summary = {
    label: opts.label,
    mode: opts.mode,
    pairs: opts.pairs,
    viewport: [vw, vh],
    dpr: opts.dpr,
    injectCandidateDelayMs: opts.injectCandidateDelayMs,
    missing_runs: missingRuns,
    n_runs: rows.length,
    all_pass: allPass,
    groups,
  };
  dump('summary.json', summary);
  console.log(JSON.stringify(summary, null, 2));
  if (!allPass) process.exit(1);
}

main().catch((err) => {
  console.error(err);
  process.exit(2);
});
