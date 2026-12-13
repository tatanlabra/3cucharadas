(function () {
  if (window.__fcGlossInit) return;
  window.__fcGlossInit = true;

  function closeAll(except) {
    document.querySelectorAll('.fc-gloss.is-open').forEach(function (el) {
      if (el !== except) {
        el.classList.remove('is-open');
        var btn = el.querySelector('.fc-term');
        if (btn) btn.setAttribute('aria-expanded', 'false');
      }
    });
  }

  document.addEventListener('click', function (ev) {
    var btn = ev.target && ev.target.closest ? ev.target.closest('.fc-term') : null;
    if (btn) {
      var wrap = btn.closest('.fc-gloss');
      if (!wrap) return;
      var willOpen = !wrap.classList.contains('is-open');
      closeAll(willOpen ? wrap : null);
      wrap.classList.toggle('is-open', willOpen);
      btn.setAttribute('aria-expanded', willOpen ? 'true' : 'false');
      return;
    }
    if (!ev.target || !ev.target.closest || !ev.target.closest('.fc-bubble')) {
      closeAll(null);
    }
  });

  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape') closeAll(null);
  });
})();
