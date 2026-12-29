(function () {
  'use strict';
  var d = document, html = d.documentElement;
  html.classList.remove('no-js'); html.classList.add('js');
  var root = d.body.getAttribute('data-root') || '/';
  var local = location.protocol === 'file:';
  function arregla(h) { return local && /\/($|[?#])/.test(h) && !/^[a-z]+:/i.test(h) ? h.replace(/\/($|[?#])/, '/index.html$1') : h; }
  window.NV = {
    url: function (p) { return arregla(root + p.replace(/^\//, '')); },
    num: function (n, dec) { return new Intl.NumberFormat('es-ES', { maximumFractionDigits: dec || 0, minimumFractionDigits: dec || 0, useGrouping: true }).format(n); },
    eur: function (n, dec) { return NV.num(n, dec) + ' €'; },
    el: function (tag, texto, cls) { var x = d.createElement(tag); if (texto !== undefined && texto !== null) x.textContent = texto; if (cls) x.className = cls; return x; },
    datos: function (id) { var s = d.getElementById(id); return s ? JSON.parse(s.textContent) : null; }
  };
  d.addEventListener('click', function (ev) {
    var a = local && ev.target.closest && ev.target.closest('a[href]');
    if (a) a.setAttribute('href', arregla(a.getAttribute('href')));
  }, true);
  var b = d.querySelector('.burger'), m = d.getElementById('menu');
  if (b && m) {
    var cerrar = function () { m.classList.remove('abierto'); b.setAttribute('aria-expanded', 'false'); };
    b.addEventListener('click', function () { var o = m.classList.toggle('abierto'); b.setAttribute('aria-expanded', String(o)); });
    d.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && m.classList.contains('abierto')) { cerrar(); b.focus(); } });
  }
  if (window.matchMedia('(max-width: 900px)').matches) d.querySelectorAll('.toc details').forEach(function (x) { x.open = false; });
  /* movimiento: aparición al hacer scroll, foco de luz en tarjetas y red de la portada */
  var quieto = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!quieto && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('visto'); io.unobserve(x.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    d.querySelectorAll('.sec .sh, .sec .cards>li, .sec .filas>li, .sec .vecta>li, .sec .panel, .veredictos>li, .precio, .cta-grid>*').forEach(function (x) {
      if (x.getBoundingClientRect().top < window.innerHeight) return;
      var i = Array.prototype.indexOf.call(x.parentNode.children, x);
      x.style.setProperty('--d', (i % 4) * 0.08 + 's'); x.classList.add('rv'); io.observe(x);
    });
  }
  d.addEventListener('pointermove', function (ev) {
    var t = ev.target.closest && ev.target.closest('.cards a');
    if (!t) return;
    var r = t.getBoundingClientRect();
    t.style.setProperty('--mx', (ev.clientX - r.left) + 'px'); t.style.setProperty('--my', (ev.clientY - r.top) + 'px');
  }, { passive: true });
  var cv = d.querySelector('.x-red'), g = cv && cv.getContext('2d');
  if (g) {
    var W, H, P = [], px = -999, py = -999, visible = true, raf = 0;
    var mide = function () {
      var r = cv.getBoundingClientRect(), k = Math.min(window.devicePixelRatio || 1, 2);
      W = r.width; H = r.height; cv.width = W * k; cv.height = H * k; g.setTransform(k, 0, 0, k, 0, 0);
      var n = Math.round(Math.min(90, W * H / 14000)); P = [];
      for (var i = 0; i < n; i++) P.push({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - 0.3) * 0.5, vy: (Math.random() - 0.5) * 0.35, h: i % 9 === 0 });
    };
    var pinta = function () {
      g.clearRect(0, 0, W, H);
      for (var i = 0; i < P.length; i++) {
        var a = P[i];
        if (!quieto) { a.x = (a.x + a.vx + W) % W; a.y = (a.y + a.vy + H) % H; }
        for (var j = i + 1; j < P.length; j++) {
          var b = P[j], dx = a.x - b.x, dy = a.y - b.y, q = dx * dx + dy * dy;
          if (q < 17000) { g.strokeStyle = 'rgba(143,160,255,' + (0.34 * (1 - q / 17000)) + ')'; g.beginPath(); g.moveTo(a.x, a.y); g.lineTo(b.x, b.y); g.stroke(); }
        }
        var cerca = (a.x - px) * (a.x - px) + (a.y - py) * (a.y - py) < 26000;
        if (cerca) { g.strokeStyle = 'rgba(255,106,43,.55)'; g.beginPath(); g.moveTo(a.x, a.y); g.lineTo(px, py); g.stroke(); }
        g.fillStyle = a.h || cerca ? '#FF6A2B' : '#8FA0FF';
        if (a.h) g.fillRect(a.x - 3, a.y - 3, 6, 6); else { g.beginPath(); g.arc(a.x, a.y, 2, 0, 6.3); g.fill(); }
      }
      raf = !quieto && visible && !d.hidden ? requestAnimationFrame(pinta) : 0;
    };
    var arranca = function () { if (!raf) pinta(); };
    mide(); pinta();
    window.addEventListener('resize', function () { mide(); arranca(); });
    cv.parentNode.addEventListener('pointermove', function (ev) { var r = cv.getBoundingClientRect(); px = ev.clientX - r.left; py = ev.clientY - r.top; }, { passive: true });
    d.addEventListener('visibilitychange', arranca);
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; if (visible) arranca(); }).observe(cv);
  }
  d.querySelectorAll('[data-imprimir]').forEach(function (x) { x.addEventListener('click', function () { window.print(); }); });
})();
