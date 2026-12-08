/* Der Aufräumer Cuxhaven – kleine Helfer, ohne Bibliotheken, ohne Cookies */
(function () {
  'use strict';
  var d = document;

  /* Kopfzeile: Schatten beim Scrollen */
  var header = d.querySelector('.header');
  function onScroll() { if (header) header.classList.toggle('scrolled', window.scrollY > 8); }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* Mobiles Menü */
  var burger = d.querySelector('.burger');
  var nav = d.getElementById('nav');
  var backdrop = d.querySelector('.nav-backdrop');
  function setNav(open) {
    if (!burger || !nav) return;
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    burger.setAttribute('aria-label', open ? 'Menü schließen' : 'Menü öffnen');
    nav.classList.toggle('open', open);
    if (backdrop) backdrop.classList.toggle('open', open);
    d.documentElement.style.overflow = open ? 'hidden' : '';
  }
  if (burger) burger.addEventListener('click', function () { setNav(burger.getAttribute('aria-expanded') !== 'true'); });
  if (backdrop) backdrop.addEventListener('click', function () { setNav(false); });
  window.addEventListener('resize', function () { if (window.innerWidth > 1120) setNav(false); });

  /* Untermenü „Leistungen“ */
  var subBtn = d.querySelector('.has-sub > button');
  var subWrap = subBtn ? subBtn.parentNode : null;
  function setSub(open) {
    if (!subWrap) return;
    subWrap.classList.toggle('open', open);
    subBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  }
  if (subBtn) {
    subBtn.addEventListener('click', function (e) { e.stopPropagation(); setSub(!subWrap.classList.contains('open')); });
    d.addEventListener('click', function (e) { if (!subWrap.contains(e.target)) setSub(false); });
  }
  d.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { setSub(false); setNav(false); }
  });

  /* Einblenden beim Scrollen */
  var reveals = [].slice.call(d.querySelectorAll('.reveal'));
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
    /* Sicherheitsnetz: nach 4 s alles zeigen, was schon im Fenster liegt */
    setTimeout(function () {
      reveals.forEach(function (el) {
        if (el.getBoundingClientRect().top < window.innerHeight) el.classList.add('in');
      });
    }, 4000);
  } else {
    reveals.forEach(function (el) { el.classList.add('in'); });
  }

  /* Vorher-nachher-Regler */
  [].forEach.call(d.querySelectorAll('.ba'), function (ba) {
    var input = ba.querySelector('input');
    if (!input) return;
    var touched = false;
    function set(v) { ba.style.setProperty('--pos', v + '%'); }
    input.addEventListener('input', function () { touched = true; set(input.value); });
    set(input.value);
    /* kleine Vorführung, sobald der Regler sichtbar wird */
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduce || !('IntersectionObserver' in window)) return;
    var seen = new IntersectionObserver(function (en) {
      if (!en[0].isIntersecting) return;
      seen.disconnect();
      var keys = [[0, 50], [700, 78], [1700, 22], [2600, 50]];
      var start = null;
      function ease(t) { return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }
      function frame(ts) {
        if (touched) return;
        if (start === null) start = ts;
        var t = ts - start, i = 0;
        while (i < keys.length - 2 && t > keys[i + 1][0]) i++;
        var a = keys[i], b = keys[i + 1];
        var p = Math.min(1, Math.max(0, (t - a[0]) / (b[0] - a[0])));
        var v = a[1] + (b[1] - a[1]) * ease(p);
        input.value = v; set(v);
        if (t < keys[keys.length - 1][0]) requestAnimationFrame(frame);
      }
      setTimeout(function () { requestAnimationFrame(frame); }, 900);
    }, { threshold: 0.5 });
    seen.observe(ba);
  });

  /* Anfrageformular: baut eine fertige Nachricht für WhatsApp oder das E-Mail-Programm.
     Es wird nichts an einen Server geschickt. */
  var form = d.getElementById('anfrage');
  if (form) {
    var val = function (n) { var el = form.elements[n]; return el ? String(el.value || '').trim() : ''; };
    var build = function () {
      var lines = ['Hallo Herr Borrmann,', '', 'ich bitte um ein unverbindliches Angebot.', ''];
      if (val('leistung')) lines.push('Leistung: ' + val('leistung'));
      if (val('ort')) lines.push('Ort: ' + val('ort'));
      if (val('termin')) lines.push('Wunschtermin: ' + val('termin'));
      if (val('nachricht')) lines.push('', val('nachricht'));
      lines.push('', 'Name: ' + val('name'));
      if (val('telefon')) lines.push('Telefon: ' + val('telefon'));
      return lines.join('\n');
    };
    var check = function () {
      if (form.reportValidity && !form.reportValidity()) return false;
      return true;
    };
    form.addEventListener('submit', function (e) { e.preventDefault(); });
    var wa = d.getElementById('send-wa');
    var ml = d.getElementById('send-mail');
    if (wa) wa.addEventListener('click', function () {
      if (!check()) return;
      window.open('https://wa.me/' + form.dataset.wa + '?text=' + encodeURIComponent(build()), '_blank', 'noopener');
    });
    if (ml) ml.addEventListener('click', function () {
      if (!check()) return;
      var subject = 'Anfrage' + (val('leistung') ? ': ' + val('leistung') : '') + (val('ort') ? ' in ' + val('ort') : '');
      window.location.href = 'mailto:' + form.dataset.mail + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(build());
    });
  }

  /* Jahr im Fuß */
  var y = d.getElementById('jahr');
  if (y) y.textContent = new Date().getFullYear();
})();
