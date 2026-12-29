/* Comportamiento base del sitio sin jQuery (capa 2, fase A; auditoría UX 2026-10-17).

   Reemplaza assets/js/main.min.js de Minimal Mistakes (124 KB: jQuery 3, FitVids,
   SmoothScroll, Gumshoe, Magnific Popup y su _main.js). Cada bloque reproduce lo que
   hacía el tema, con las mismas clases de estado, para que su CSS siga valiendo:

   - «Seguir» del autor: .author__urls.is--visible y button.open, ahora con
     aria-expanded;
   - buscador: .search-content.is--visible e .initial-content.is--hidden, Esc
     cierra y el foco va al campo (lunr-site.js sincroniza aria-expanded);
   - desplazamiento suave: en CSS (scroll-behavior), solo sin movimiento reducido;
   - índice activo: li.active en nav.toc, como Gumshoe con offset de 20 px, y el
     índice fijo se desplaza para mantener visible el ítem activo;
   - anclas de títulos: a.header-link en los títulos con id;
   - copiar código: botón en cada pre > code de .page__content;
   - imágenes ampliables: <dialog> nativo en vez de Magnific Popup, con galería,
     teclado y foco restaurado al cerrar.

   FitVids no se reemplaza: el sitio no tiene videos incrustados; los iframes de
   visores ya traen su tamaño. */
(function () {
  "use strict";

  var lang = (document.documentElement.getAttribute("lang") || "es").slice(0, 2);
  var t = lang === "en"
    ? { permalink: "Permalink", copy: "Copy code", copied: "Copied", close: "Close", prev: "Previous image", next: "Next image", of: "of", swipe: "Swipe →", cinemaTitle: "Animation in cinema mode" }
    : { permalink: "Enlace permanente", copy: "Copiar código", copied: "Copiado", close: "Cerrar", prev: "Imagen anterior", next: "Imagen siguiente", of: "de", swipe: "Desliza →", cinemaTitle: "Animación en modo cine" };

  function ready(fn) {
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fn);
    else fn();
  }

  ready(function () {
    followMenu();
    searchToggle();
    tocSpy();
    headingAnchors();
    copyButtons();
    citationCopyButtons();
    tableScrollHints();
    lightbox();
    cinemaLightbox();
  });

  function followMenu() {
    var button = document.querySelector(".author__urls-wrapper button");
    var list = document.querySelector(".author__urls");
    if (!button || !list) return;
    if (!list.id) list.id = "author-urls";
    button.setAttribute("aria-controls", list.id);
    button.setAttribute("aria-expanded", "false");
    button.addEventListener("click", function () {
      var open = list.classList.toggle("is--visible");
      button.classList.toggle("open", open);
      button.setAttribute("aria-expanded", String(open));
    });
  }

  function searchToggle() {
    var toggle = document.querySelector(".search__toggle");
    var search = document.querySelector(".search-content");
    var initial = document.querySelector(".initial-content");
    if (!toggle || !search || !initial) return;

    function setOpen(open) {
      search.classList.toggle("is--visible", open);
      initial.classList.toggle("is--hidden", open);
      if (open) {
        // El panel entra con una transición del tema; enfocar antes la cortaría.
        window.setTimeout(function () {
          var input = search.querySelector("input");
          if (input) input.focus();
        }, 400);
      }
    }

    toggle.addEventListener("click", function () {
      setOpen(!search.classList.contains("is--visible"));
    });
    document.addEventListener("keyup", function (event) {
      if (event.key === "Escape" && initial.classList.contains("is--hidden")) setOpen(false);
    });
  }

  function tocSpy() {
    var links = Array.prototype.slice.call(document.querySelectorAll("nav.toc a[href^='#']"));
    if (!links.length) return;
    var OFFSET = 20;
    var targets = links.map(function (a) {
      var id = decodeURIComponent(a.getAttribute("href").slice(1));
      return { link: a, item: a.parentElement, target: document.getElementById(id) };
    }).filter(function (x) { return x.target; });
    if (!targets.length) return;
    var current = null;
    var pending = false;

    function keepVisible(link) {
      var aside = document.querySelector("aside.sidebar__right.sticky");
      if (!aside || window.getComputedStyle(aside).position !== "sticky") return;
      for (var box = link.parentElement; box && box !== aside.parentElement; box = box.parentElement) {
        if (box.scrollHeight > box.clientHeight + 1 && /(auto|scroll)/.test(window.getComputedStyle(box).overflowY)) {
          var top = link.offsetTop - box.offsetTop;
          if (top < box.scrollTop) box.scrollTop = top;
          else if (top + link.offsetHeight > box.scrollTop + box.clientHeight) box.scrollTop = top + link.offsetHeight - box.clientHeight;
          return;
        }
      }
    }

    function update() {
      pending = false;
      var active = null;
      for (var i = 0; i < targets.length; i++) {
        if (targets[i].target.getBoundingClientRect().top - OFFSET <= 1) active = targets[i];
      }
      if (active === current) return;
      if (current) current.item.classList.remove("active");
      current = active;
      if (current) {
        current.item.classList.add("active");
        keepVisible(current.link);
      }
    }

    window.addEventListener("scroll", function () {
      if (!pending) { pending = true; window.requestAnimationFrame(update); }
    }, { passive: true });
    window.addEventListener("resize", update);
    update();
  }

  function headingAnchors() {
    var content = document.querySelector(".page__content");
    if (!content) return;
    content.querySelectorAll("h1[id], h2[id], h3[id], h4[id], h5[id], h6[id]").forEach(function (heading) {
      if (heading.querySelector(".header-link")) return;
      var anchor = document.createElement("a");
      anchor.className = "header-link";
      anchor.href = "#" + heading.id;
      anchor.title = t.permalink;
      anchor.innerHTML = '<span class="sr-only">' + t.permalink + '</span><i class="fas fa-link" aria-hidden="true"></i>';
      heading.appendChild(anchor);
    });
  }

  function copyButtons() {
    if (!window.enable_copy_code_button) return;
    document.querySelectorAll(".page__content pre > code").forEach(function (code) {
      var pre = code.parentElement;
      if (pre.querySelector(".clipboard-copy-button")) return;
      var button = document.createElement("button");
      button.type = "button";
      button.className = "clipboard-copy-button";
      button.title = t.copy;
      button.innerHTML = '<span class="sr-only">' + t.copy + '</span><i class="far fa-fw fa-copy" aria-hidden="true"></i><i class="fas fa-fw fa-check copied" aria-hidden="true"></i>';
      button.addEventListener("click", function () {
        var source = code.querySelector("td.code, td.rouge-code") || code;
        var done = function () {
          button.classList.add("copied");
          button.setAttribute("aria-label", t.copied);
          window.setTimeout(function () {
            button.classList.remove("copied");
            button.removeAttribute("aria-label");
          }, 1500);
        };
        if (navigator.clipboard && window.isSecureContext) {
          navigator.clipboard.writeText(source.innerText).then(done, function () {});
        }
      });
      pre.insertBefore(button, pre.firstChild);
    });
  }

  function citationCopyButtons() {
    document.querySelectorAll(".como-citar .como-citar__copy").forEach(function (button) {
      button.addEventListener("click", function () {
        var box = button.closest(".como-citar");
        var target = box && box.querySelector(".como-citar__text");
        var status = box && box.querySelector(".como-citar__status");
        if (!target) return;
        var text = target.innerText.replace(/\s+/g, " ").trim();
        var defaultLabel = button.getAttribute("data-copy-label") || button.textContent;
        var copiedLabel = button.getAttribute("data-copied-label") || t.copied;
        var failedLabel = button.getAttribute("data-failed-label") || defaultLabel;
        var resetTimer = null;
        var announce = function (msg, ok) {
          if (resetTimer) window.clearTimeout(resetTimer);
          button.classList.toggle("is-copied", ok);
          button.textContent = msg;
          if (status) {
            status.textContent = "";
            window.setTimeout(function () { status.textContent = msg; }, 20);
          }
          resetTimer = window.setTimeout(function () {
            button.classList.remove("is-copied");
            button.textContent = defaultLabel;
          }, 1800);
        };
        if (navigator.clipboard && window.isSecureContext) {
          navigator.clipboard.writeText(text).then(
            function () { announce(copiedLabel, true); },
            function () { announce(failedLabel, false); }
          );
        } else {
          var area = document.createElement("textarea");
          area.value = text;
          area.setAttribute("readonly", "");
          area.style.position = "fixed";
          area.style.opacity = "0";
          document.body.appendChild(area);
          area.select();
          var copied = false;
          try { copied = document.execCommand("copy"); } catch (e) {}
          document.body.removeChild(area);
          button.focus();
          announce(copied ? copiedLabel : failedLabel, copied);
        }
      });
    });
  }

  function tableScrollHints() {
    document.querySelectorAll(".page__content .tabla-desliza").forEach(function (box) {
      if (box.previousElementSibling && box.previousElementSibling.classList.contains("tabla-desliza__hint")) return;
      var hint = document.createElement("p");
      hint.className = "tabla-desliza__hint";
      hint.setAttribute("aria-hidden", "true");
      hint.textContent = t.swipe;
      box.parentNode.insertBefore(hint, box);
      var dismissed = false;
      function sync() {
        if (dismissed) return;
        hint.classList.toggle("is-visible", box.scrollWidth > box.clientWidth + 4);
      }
      box.addEventListener("scroll", function () {
        if (Math.abs(box.scrollLeft) > 8) {
          dismissed = true;
          hint.classList.remove("is-visible");
        }
      }, { passive: true });
      window.addEventListener("resize", sync, { passive: true });
      sync();
    });
  }

  function lightbox() {
    var selector = "a[href$='.jpg'],a[href$='.jpeg'],a[href$='.JPG'],a[href$='.png'],a[href$='.gif'],a[href$='.webp'],a[href$='.svg']";
    document.querySelectorAll(selector).forEach(function (a) {
      if (a.querySelector(":scope > img, :scope > picture > img")) a.classList.add("image-popup");
    });
    var links = Array.prototype.slice.call(document.querySelectorAll("a.image-popup"));
    if (!links.length || typeof HTMLDialogElement !== "function") return;

    var dialog = document.createElement("dialog");
    dialog.className = "lightbox";
    dialog.innerHTML =
      '<figure class="lightbox__figure"><img class="lightbox__img" alt=""><figcaption class="lightbox__caption"></figcaption></figure>' +
      '<button type="button" class="lightbox__close" aria-label="' + t.close + '">×</button>' +
      '<button type="button" class="lightbox__prev" aria-label="' + t.prev + '">‹</button>' +
      '<button type="button" class="lightbox__next" aria-label="' + t.next + '">›</button>';
    document.body.appendChild(dialog);
    var img = dialog.querySelector(".lightbox__img");
    var caption = dialog.querySelector(".lightbox__caption");
    var prev = dialog.querySelector(".lightbox__prev");
    var next = dialog.querySelector(".lightbox__next");
    var index = 0;

    function show(i) {
      index = (i + links.length) % links.length;
      var link = links[index];
      var thumb = link.querySelector("img");
      img.src = link.getAttribute("href");
      img.alt = thumb ? thumb.getAttribute("alt") || "" : "";
      var label = img.alt || "";
      caption.textContent = links.length > 1 ? (index + 1) + " " + t.of + " " + links.length + (label ? " · " + label : "") : label;
      prev.hidden = next.hidden = links.length < 2;
    }

    links.forEach(function (link, i) {
      link.addEventListener("click", function (event) {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || event.button !== 0) return;
        event.preventDefault();
        show(i);
        dialog.showModal();
      });
    });
    dialog.querySelector(".lightbox__close").addEventListener("click", function () { dialog.close(); });
    prev.addEventListener("click", function () { show(index - 1); });
    next.addEventListener("click", function () { show(index + 1); });
    // Como Magnific Popup con closeOnContentClick: clic en la imagen o el fondo cierra.
    dialog.addEventListener("click", function (event) {
      if (event.target === dialog || event.target === img) dialog.close();
    });
    dialog.addEventListener("keydown", function (event) {
      if (links.length < 2) return;
      if (event.key === "ArrowLeft") show(index - 1);
      if (event.key === "ArrowRight") show(index + 1);
    });
  }

  function cinemaLightbox() {
    var triggers = Array.prototype.slice.call(document.querySelectorAll(".cinema-trigger"));
    if (!triggers.length || typeof HTMLDialogElement !== "function") return;

    var dialog = document.createElement("dialog");
    dialog.className = "lightbox lightbox--cinema";
    dialog.setAttribute("aria-label", t.cinemaTitle);
    dialog.innerHTML =
      '<figure class="lightbox__figure lightbox__figure--cinema">' +
        '<video class="lightbox__video" controls muted playsinline preload="auto"></video>' +
        '<figcaption class="lightbox__caption"></figcaption>' +
      '</figure>' +
      '<button type="button" class="lightbox__close" aria-label="' + t.close + '">×</button>';
    document.body.appendChild(dialog);

    var video = dialog.querySelector(".lightbox__video");
    var caption = dialog.querySelector(".lightbox__caption");
    var closeBtn = dialog.querySelector(".lightbox__close");
    var lastTrigger = null;
    var currentSrc = "";

    function isDark() {
      return document.documentElement.getAttribute("data-theme") === "academic-night";
    }

    function openCinema(button) {
      lastTrigger = button;
      var dark = isDark();
      var src = (dark && button.getAttribute("data-video-dark")) || button.getAttribute("data-video-light") || "";
      var poster = (dark && button.getAttribute("data-poster-dark")) || button.getAttribute("data-poster-light") || "";
      var title = button.getAttribute("data-video-title") || "";
      if (!src) return;
      currentSrc = src;
      video.pause();
      if (poster) video.setAttribute("poster", poster);
      else video.removeAttribute("poster");
      video.muted = true;
      video.setAttribute("src", src);
      video.setAttribute("aria-label", title || t.cinemaTitle);
      caption.textContent = title;
      dialog.showModal();
      video.load();
      var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      if (!reduced) {
        var promise = video.play();
        if (promise && typeof promise.catch === "function") promise.catch(function () {});
      }
    }

    video.addEventListener("error", function () {
      if (!dialog.open || !currentSrc) return;
      var msg = lang === "en" ? "Could not play inline. Open MP4 directly" : "No se pudo reproducir aquí. Abrir MP4 directo";
      caption.textContent = "";
      var link = document.createElement("a");
      link.href = currentSrc;
      link.target = "_blank";
      link.rel = "noopener";
      link.textContent = msg;
      caption.appendChild(link);
    });

    function cleanup() {
      currentSrc = "";
      video.pause();
      video.removeAttribute("src");
      video.load();
      if (lastTrigger && typeof lastTrigger.focus === "function") {
        lastTrigger.focus();
      }
      lastTrigger = null;
    }

    triggers.forEach(function (button) {
      button.addEventListener("click", function () { openCinema(button); });
    });

    document.querySelectorAll(".cinema-zoom-btn").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var fig = btn.closest("figure");
        var link = fig && fig.querySelector("a.post3-theme-link");
        if (link) link.click();
      });
    });

    closeBtn.addEventListener("click", function () { dialog.close(); });
    dialog.addEventListener("click", function (event) {
      if (event.target === dialog) dialog.close();
    });
    dialog.addEventListener("close", cleanup);
  }
})();
