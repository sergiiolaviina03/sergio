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
  d.querySelectorAll('[data-imprimir]').forEach(function (x) { x.addEventListener('click', function () { window.print(); }); });
})();
