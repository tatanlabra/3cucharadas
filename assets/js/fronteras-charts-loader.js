/* Cargador lazy para los gráficos interactivos inline de fronteras-chile (Fig. 2 y Fig. 5). */
(() => {
  "use strict";

  const hosts = Array.from(document.querySelectorAll("[data-fronteras-chart]"));
  if (!hosts.length) return;
  const base = new URL("/assets/dist/fronteras_charts/", window.location.origin);
  let loaded = false;

  async function loadBundle() {
    if (loaded) return;
    loaded = true;
    try {
      const resp = await fetch(new URL("manifest.json", base), { cache: "no-cache" });
      if (!resp.ok) throw new Error(`manifest HTTP ${resp.status}`);
      const manifest = await resp.json();
      const entry = manifest["assets/src/fronteras_charts/main.ts"];
      if (!entry || !entry.file) throw new Error("entrada Vite fronteras_charts ausente");
      for (const css of entry.css || []) {
        const link = document.createElement("link");
        link.rel = "stylesheet";
        link.href = new URL(css, base).href;
        document.head.append(link);
      }
      const script = document.createElement("script");
      script.type = "module";
      script.src = new URL(entry.file, base).href;
      script.addEventListener("error", fallbackAll, { once: true });
      document.body.append(script);
    } catch {
      fallbackAll();
    }
  }

  function fallbackAll() {
    hosts.forEach((h) => { h.dataset.chartState = "fallback"; });
  }

  if (!("IntersectionObserver" in window)) {
    void loadBundle();
    return;
  }

  const observer = new IntersectionObserver(
    (entries) => {
      if (!entries.some((e) => e.isIntersecting)) return;
      observer.disconnect();
      void loadBundle();
    },
    { rootMargin: "420px" }
  );
  hosts.forEach((h) => observer.observe(h));
})();
