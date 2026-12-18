/* Cargador del visor territorial independiente del Post V (MapLibre GL + DPA 2023 / PMTiles). */
(() => {
  "use strict";

  const host = document.querySelector("[data-thesis-post5-explorer]");
  if (!host) return;
  const distUrl = host.dataset.distUrl || "/assets/dist/thesis_post5_map/";
  const base = new URL(distUrl, window.location.href);
  const isStandalone = host.dataset.standalone === "true";

  const statusEl = host.querySelector("[data-p5-status]");
  const fallback = (err) => {
    if (err) console.error("[post5-map-loader] Fallback triggered:", err);
    host.dataset.mapState = "fallback";
    const app = host.querySelector("[data-p5-app]");
    if (app) app.hidden = true;
    const fb = host.querySelector("[data-p5-fallback]");
    if (fb) fb.hidden = false;
    if (statusEl) statusEl.hidden = true;
  };

  function loadStylesheet(href) {
    return new Promise((resolve, reject) => {
      const link = document.createElement("link");
      link.rel = "stylesheet";
      link.href = href;
      link.addEventListener("load", () => resolve(), { once: true });
      link.addEventListener("error", () => reject(new Error(`CSS failed: ${href}`)), { once: true });
      document.head.appendChild(link);
    });
  }

  async function load() {
    const resp = await fetch(new URL("manifest.json", base), { cache: "no-cache" });
    if (!resp.ok) throw new Error(`manifest HTTP ${resp.status}`);
    const manifest = await resp.json();
    const entry = manifest["assets/src/thesis_post5_map/main.ts"];
    if (!entry?.file) throw new Error("missing vite entry");

    await Promise.all((entry.css || []).map((css) => loadStylesheet(new URL(css, base).href)));

    const script = document.createElement("script");
    script.type = "module";
    script.src = new URL(entry.file, base).href;
    script.addEventListener("error", () => fallback(new Error("module script load failed")), { once: true });
    document.body.appendChild(script);
  }

  host.addEventListener("thesis-post5-map:fallback", () => fallback());
  const start = () => load().catch(fallback);
  if (isStandalone || !("IntersectionObserver" in window)) {
    start();
    return;
  }
  const obs = new IntersectionObserver(
    (entries) => {
      if (!entries.some((e) => e.isIntersecting)) return;
      obs.disconnect();
      start();
    },
    { rootMargin: "600px" }
  );
  obs.observe(host);
})();
