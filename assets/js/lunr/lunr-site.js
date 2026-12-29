/* Search behavior shared by the two language-specific Jekyll stores.
 * Loads lunr.min.js and the localized search-store.js lazily on first interaction
 * so initial page views do not download ~188 KB eagerly. */
(function () {
  "use strict";

  var scriptTag = document.getElementById("lunr-site-script") || document.currentScript;
  var lunrSrc = scriptTag && scriptTag.getAttribute("data-lunr-src");
  var storeSrc = scriptTag && scriptTag.getAttribute("data-search-store");

  var searchMain = document.getElementById("search-main");
  var toggle = document.querySelector(".search__toggle");
  var skipContent = document.getElementById("skip-content-link");
  var results = document.getElementById("results");
  var input = document.getElementById("search");

  var idx = null;
  var loadState = "idle"; // idle | loading | ready | error
  var pendingCallbacks = [];

  function loadScript(src, onDone, onError) {
    var node = document.createElement("script");
    node.src = src;
    node.async = false;
    node.onload = onDone;
    node.onerror = onError;
    document.head.appendChild(node);
  }

  // Un artículo por vez y devolviendo el control cada 12 ms: indexarlos de una vez
  // congelaba la página al abrir el buscador (1,2 a 2,1 s en un teléfono lento).
  // Mismos campos y pipeline que `lunr(fn)` sin el trimmer.
  function buildIndex(onDone) {
    var lunr = window.lunr;
    if (typeof lunr !== "function" || typeof window.store === "undefined") {
      onDone(false);
      return;
    }
    var builder = new lunr.Builder();
    builder.pipeline.add(lunr.stopWordFilter, lunr.stemmer);
    builder.searchPipeline.add(lunr.stemmer);
    ["title", "excerpt", "categories", "tags"].forEach(function (name) { builder.field(name); });
    builder.ref("id");

    var items = Object.keys(window.store);
    var next = 0;
    function step() {
      var start = performance.now();
      while (next < items.length && performance.now() - start < 12) {
        var item = items[next];
        next += 1;
        builder.add({
          title: window.store[item].title,
          excerpt: window.store[item].excerpt,
          categories: window.store[item].categories,
          tags: window.store[item].tags,
          id: item
        });
      }
      if (next < items.length) {
        window.setTimeout(step, 0);
        return;
      }
      window.setTimeout(function () {
        idx = builder.build();
        onDone(true);
      }, 0);
    }
    step();
  }

  function flushCallbacks() {
    var queue = pendingCallbacks.slice();
    pendingCallbacks = [];
    queue.forEach(function (fn) { fn(); });
  }

  function ensureReady(callback) {
    if (callback) pendingCallbacks.push(callback);
    if (loadState === "ready") {
      flushCallbacks();
      return;
    }
    if (loadState === "loading") return;

    var finish = function (ok) {
      loadState = ok ? "ready" : "error";
      flushCallbacks();
    };

    if (typeof window.lunr === "function" && typeof window.store !== "undefined") {
      loadState = "loading";
      buildIndex(finish);
      return;
    }

    if (!lunrSrc || !storeSrc) {
      loadState = "error";
      pendingCallbacks = [];
      return;
    }

    loadState = "loading";
    var onFail = function () {
      loadState = "error";
      pendingCallbacks = [];
    };

    var loadStore = function () {
      if (typeof window.store !== "undefined") {
        buildIndex(finish);
        return;
      }
      loadScript(storeSrc, function () {
        buildIndex(finish);
      }, onFail);
    };

    if (typeof window.lunr === "function") {
      loadStore();
    } else {
      loadScript(lunrSrc, loadStore, onFail);
    }
  }

  function syncSearchState() {
    var open = searchMain.classList.contains("is--visible");
    toggle.setAttribute("aria-expanded", String(open));
    skipContent.setAttribute("href", open ? "#search-main" : "#main");
    if (open) ensureReady();
    if (!open && searchMain.contains(document.activeElement)) toggle.focus();
  }

  if (searchMain && toggle && skipContent) {
    new MutationObserver(syncSearchState).observe(searchMain, {
      attributes: true,
      attributeFilter: ["class"]
    });
    syncSearchState();
  }

  function el(tag, attrs, text) {
    var node = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (key) { node.setAttribute(key, attrs[key]); });
    if (text !== undefined) node.textContent = text;
    return node;
  }

  if (!input || !results) return;

  function renderResults() {
    var query = input.value.toLowerCase().trim();
    results.textContent = "";
    if (!query || !idx) return;

    var matches = idx.query(function (search) {
      query.split(window.lunr.tokenizer.separator).forEach(function (term) {
        if (!term) return;
        search.term(term, { boost: 100 });
        if (query.lastIndexOf(" ") !== query.length - 1) {
          search.term(term, { usePipeline: false, wildcard: window.lunr.Query.wildcard.TRAILING, boost: 10 });
        }
        search.term(term, { usePipeline: false, editDistance: 1, boost: 1 });
      });
    });

    // «1 resultado encontrado» / «5 resultados encontrados»: antes «resultado(s)».
    var label = matches.length === 1
      ? (results.dataset.resultsFoundOne || results.dataset.resultsFound)
      : results.dataset.resultsFound;
    results.appendChild(el("p", { "class": "results__found" }, matches.length + " " + label));

    matches.forEach(function (match) {
      var entry = window.store[match.ref];
      var article = el("article", { "class": "archive__item", itemscope: "", itemtype: "https://schema.org/CreativeWork" });
      var heading = el("h2", { "class": "archive__item-title", itemprop: "headline" });
      heading.appendChild(el("a", { href: entry.url, rel: "permalink" }, entry.title));
      article.appendChild(heading);
      if (entry.teaser) {
        var teaser = el("div", { "class": "archive__item-teaser" });
        teaser.appendChild(el("img", { src: entry.teaser, alt: "" }));
        article.appendChild(teaser);
      }
      article.appendChild(el("p", { "class": "archive__item-excerpt", itemprop: "description" },
        entry.excerpt.split(" ").slice(0, 20).join(" ") + "…"));
      var item = el("div", { "class": "list__item" });
      item.appendChild(article);
      results.appendChild(item);
    });
  }

  input.addEventListener("focus", function () { ensureReady(); }, { once: true });
  input.addEventListener("input", function () {
    if (!input.value.trim()) {
      results.textContent = "";
      return;
    }
    ensureReady(renderResults);
  });
})();
