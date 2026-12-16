(function () {
  "use strict";
  if (window.__fcGlossInit) return;
  window.__fcGlossInit = true;

  var isEn = (document.documentElement.getAttribute("lang") || "es").slice(0, 2) === "en";
  var closeLabel = isEn ? "Close explanation" : "Cerrar explicación";
  var desktopQuery = window.matchMedia ? window.matchMedia("(min-width: 48em)") : null;
  var activeWrap = null;
  var rafId = 0;
  var autoSeq = 0;

  function ensureAriaWiring(wrap) {
    var btn = wrap.querySelector(".fc-term");
    var bubble = wrap.querySelector(".fc-bubble");
    if (!btn || !bubble) return;
    if (!bubble.id) {
      autoSeq += 1;
      bubble.id = "fc-gloss-auto-" + autoSeq;
    }
    if (!btn.getAttribute("aria-controls")) {
      btn.setAttribute("aria-controls", bubble.id);
    }
  }

  function initAll() {
    document.querySelectorAll(".fc-gloss").forEach(ensureAriaWiring);
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initAll);
  } else {
    initAll();
  }

  function ensureChrome(wrap, btn, bubble) {
    ensureAriaWiring(wrap);
    if (!bubble || bubble.querySelector(".fc-bubble__close")) return;
    var titleText = bubble.getAttribute("data-term") || (btn ? btn.textContent.trim() : "");
    var head = document.createElement("span");
    head.className = "fc-bubble__head";
    var title = document.createElement("strong");
    title.className = "fc-bubble__title";
    title.textContent = titleText;
    var closeBtn = document.createElement("button");
    closeBtn.type = "button";
    closeBtn.className = "fc-bubble__close";
    closeBtn.setAttribute("aria-label", closeLabel);
    closeBtn.textContent = "×";
    head.appendChild(title);
    head.appendChild(closeBtn);

    var body = document.createElement("span");
    body.className = "fc-bubble__body";
    while (bubble.firstChild) {
      body.appendChild(bubble.firstChild);
    }
    bubble.appendChild(head);
    bubble.appendChild(body);
  }

  function positionBubble(wrap) {
    if (!wrap) return;
    var btn = wrap.querySelector(".fc-term");
    var bubble = wrap.querySelector(".fc-bubble");
    if (!btn || !bubble) return;

    var vv = window.visualViewport;
    if (!desktopQuery || !desktopQuery.matches) {
      bubble.style.removeProperty("--fc-top");
      bubble.style.removeProperty("--fc-left");
      if (vv) {
        var bottomOffset = Math.max(12, Math.round(window.innerHeight - (vv.offsetTop + vv.height) + 12));
        bubble.style.setProperty("--fc-sheet-bottom", bottomOffset + "px");
      } else {
        bubble.style.removeProperty("--fc-sheet-bottom");
      }
      return;
    }

    bubble.style.removeProperty("--fc-sheet-bottom");
    var rect = btn.getBoundingClientRect();
    var vh = vv ? vv.height : (window.innerHeight || document.documentElement.clientHeight);
    var vw = vv ? vv.width : (window.innerWidth || document.documentElement.clientWidth);
    var vTop = vv ? vv.offsetTop : 0;
    var vLeft = vv ? vv.offsetLeft : 0;

    if ((rect.bottom < -12 || rect.top > vh + 12) && !wrap.contains(document.activeElement)) {
      closeAll(null, false);
      return;
    }

    var bw = bubble.offsetWidth || 440;
    var bh = bubble.offsetHeight || 180;
    var margin = 12;
    var gap = 8;

    var left = rect.left;
    if (left + bw > vLeft + vw - margin) left = vLeft + vw - bw - margin;
    if (left < vLeft + margin) left = vLeft + margin;

    var top = rect.bottom + gap;
    if (top + bh > vTop + vh - margin && rect.top - bh - gap >= vTop + margin) {
      top = rect.top - bh - gap;
    } else if (top + bh > vTop + vh - margin) {
      top = Math.max(vTop + margin, vTop + vh - bh - margin);
    }

    bubble.style.setProperty("--fc-top", Math.round(top) + "px");
    bubble.style.setProperty("--fc-left", Math.round(left) + "px");
  }

  function closeAll(except, restoreFocus) {
    var focusTarget = null;
    document.querySelectorAll(".fc-gloss.is-open").forEach(function (el) {
      if (el !== except) {
        el.classList.remove("is-open");
        var btn = el.querySelector(".fc-term");
        if (btn) {
          btn.setAttribute("aria-expanded", "false");
          if (restoreFocus && !focusTarget) focusTarget = btn;
        }
        var bubble = el.querySelector(".fc-bubble");
        if (bubble) {
          bubble.style.removeProperty("--fc-top");
          bubble.style.removeProperty("--fc-left");
          bubble.style.removeProperty("--fc-sheet-bottom");
        }
      }
    });
    if (!except) {
      activeWrap = null;
      document.documentElement.classList.remove("has-fc-gloss-open");
    }
    if (focusTarget) focusTarget.focus();
  }

  function openWrap(wrap, btn) {
    var bubble = wrap.querySelector(".fc-bubble");
    ensureChrome(wrap, btn, bubble);
    closeAll(wrap, false);
    wrap.classList.add("is-open");
    btn.setAttribute("aria-expanded", "true");
    activeWrap = wrap;
    document.documentElement.classList.add("has-fc-gloss-open");
    positionBubble(wrap);
  }

  document.addEventListener("click", function (ev) {
    var closeBtn = ev.target && ev.target.closest ? ev.target.closest(".fc-bubble__close") : null;
    if (closeBtn) {
      ev.preventDefault();
      closeAll(null, true);
      return;
    }

    var btn = ev.target && ev.target.closest ? ev.target.closest(".fc-term") : null;
    if (btn) {
      var wrap = btn.closest(".fc-gloss");
      if (!wrap) return;
      if (wrap.classList.contains("is-open")) {
        closeAll(null, false);
      } else {
        openWrap(wrap, btn);
      }
    }
  });

  document.addEventListener("pointerdown", function (ev) {
    if (!activeWrap) return;
    if (ev.target && ev.target.closest && (ev.target.closest(".fc-term") || ev.target.closest(".fc-bubble"))) {
      return;
    }
    closeAll(null, false);
  });

  document.addEventListener("focusin", function (ev) {
    if (!activeWrap) return;
    if (activeWrap.contains(ev.target)) return;
    closeAll(null, false);
  });

  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape" && activeWrap) {
      var inside = activeWrap.contains(document.activeElement);
      closeAll(null, inside);
    }
  });

  function scheduleReposition() {
    if (!activeWrap || rafId) return;
    rafId = window.requestAnimationFrame(function () {
      rafId = 0;
      positionBubble(activeWrap);
    });
  }

  window.addEventListener("scroll", scheduleReposition, { passive: true });
  window.addEventListener("resize", scheduleReposition, { passive: true });
  if (window.visualViewport) {
    window.visualViewport.addEventListener("resize", scheduleReposition, { passive: true });
    window.visualViewport.addEventListener("scroll", scheduleReposition, { passive: true });
  }
})();
