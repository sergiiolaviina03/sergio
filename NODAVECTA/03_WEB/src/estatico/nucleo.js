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
    m.addEventListener('focusout', function (ev) { var r = ev.relatedTarget; if (r && r !== b && !m.contains(r)) cerrar(); });
    d.addEventListener('click', function (ev) { if (m.classList.contains('abierto') && !m.contains(ev.target) && !b.contains(ev.target)) cerrar(); });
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
  var cv = d.querySelector('.x-red'), g = cv && cv.getContext('2d'), parado = false, alCambiar = function () {};
  if (g) {
    var W, H, P = [], px = -999, py = -999, visible = true, raf = 0, antes = 0;
    var mide = function () {
      var r = cv.getBoundingClientRect(), k = Math.min(window.devicePixelRatio || 1, 1.5);
      W = r.width; H = r.height; cv.width = W * k; cv.height = H * k; g.setTransform(k, 0, 0, k, 0, 0);
      var n = Math.round(Math.min(56, W * H / 16000)); P = [];
      for (var i = 0; i < n; i++) P.push({ x: Math.random() * W, y: Math.random() * H, vx: Math.random() - 0.3, vy: (Math.random() - 0.5) * 0.7, h: i % 9 === 0 });
    };
    var dibuja = function (mueve) {
      /* las líneas se agrupan en tres intensidades: tres trazos por fotograma en lugar de cientos */
      var redes = [new Path2D(), new Path2D(), new Path2D()], puntos = new Path2D(), humanos = new Path2D(), lazo = new Path2D();
      g.clearRect(0, 0, W, H);
      for (var i = 0; i < P.length; i++) {
        var a = P[i];
        if (mueve) { a.x = (a.x + a.vx + W) % W; a.y = (a.y + a.vy + H) % H; }
        for (var j = i + 1; j < P.length; j++) {
          var b = P[j], dx = a.x - b.x, dy = a.y - b.y, q = dx * dx + dy * dy;
          if (q < 18000) { var l = redes[q < 6000 ? 0 : q < 12000 ? 1 : 2]; l.moveTo(a.x, a.y); l.lineTo(b.x, b.y); }
        }
        var cerca = (a.x - px) * (a.x - px) + (a.y - py) * (a.y - py) < 26000;
        if (cerca) { lazo.moveTo(a.x, a.y); lazo.lineTo(px, py); }
        if (a.h || cerca) humanos.rect(a.x - 3, a.y - 3, 6, 6); else { puntos.moveTo(a.x + 2, a.y); puntos.arc(a.x, a.y, 2, 0, 6.3); }
      }
      [0.3, 0.19, 0.08].forEach(function (o, n) { g.strokeStyle = 'rgba(143,160,255,' + o + ')'; g.stroke(redes[n]); });
      g.strokeStyle = 'rgba(255,106,43,.55)'; g.stroke(lazo);
      g.fillStyle = '#8FA0FF'; g.fill(puntos); g.fillStyle = '#FF6A2B'; g.fill(humanos);
    };
    var sigue = function () { return !quieto && !parado && visible && !d.hidden; };
    var bucle = function (t) {
      if (t - antes > 30) { antes = t; dibuja(true); }
      raf = sigue() ? requestAnimationFrame(bucle) : 0;
    };
    var arranca = function () { if (!raf && sigue()) raf = requestAnimationFrame(bucle); };
    alCambiar = arranca;
    mide(); dibuja(false); arranca();
    var ancho = window.innerWidth;
    window.addEventListener('resize', function () { if (window.innerWidth === ancho) return; ancho = window.innerWidth; mide(); dibuja(false); });
    cv.parentNode.addEventListener('pointermove', function (ev) { var r = cv.getBoundingClientRect(); px = ev.clientX - r.left; py = ev.clientY - r.top; }, { passive: true });
    d.addEventListener('visibilitychange', arranca);
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; if (visible) arranca(); }).observe(cv);
  }
  var pausa = d.querySelector('.x-pausa');
  if (pausa && !quieto) {
    pausa.hidden = false;
    pausa.addEventListener('click', function () {
      parado = !parado; html.classList.toggle('pausa', parado); pausa.setAttribute('aria-pressed', String(parado));
      pausa.querySelector('span').textContent = parado ? 'Reanudar movimiento' : 'Pausar movimiento'; alCambiar();
    });
  }
  d.querySelectorAll('[data-imprimir]').forEach(function (x) { x.addEventListener('click', function () { window.print(); }); });
})();
