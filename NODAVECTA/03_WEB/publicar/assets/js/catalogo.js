(function () {
  'use strict';
  var d = document, ul = d.getElementById('catalogo');
  if (!ul) return;
  var items = Array.prototype.slice.call(ul.children);
  var norm = function (s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
  items.forEach(function (li) { li._t = norm(li.getAttribute('data-txt')); });
  var f = { q: d.getElementById('q'), dep: d.getElementById('f-dep'), sec: d.getElementById('f-sec'), cpx: d.getElementById('f-cpx') };
  var orden = d.getElementById('f-ord'), cuenta = d.getElementById('cuenta'), vacio = d.getElementById('vacio');
  var PASO = 24, limite = PASO;
  var mas = d.createElement('button');
  mas.type = 'button'; mas.className = 'btn btn-linea mas';
  ul.after(mas);
  mas.addEventListener('click', function () {
    var primera = limite; limite += PASO; aplica(true);
    var v = items.filter(function (li) { return !li.hidden; })[primera];
    if (v) v.querySelector('a').focus();
  });
  function aplica(seguir) {
    if (seguir !== true) limite = PASO;
    var q = norm(f.q.value.trim()).split(/\s+/).filter(Boolean), n = 0;
    items.forEach(function (li) {
      var secs = li.getAttribute('data-sec').split(' ');
      var ok = q.every(function (p) { return li._t.indexOf(p) >= 0; }) &&
        (!f.dep.value || li.getAttribute('data-dep') === f.dep.value) &&
        (!f.cpx.value || li.getAttribute('data-cpx') === f.cpx.value) &&
        (!f.sec.value || secs.indexOf(f.sec.value) >= 0 || secs.indexOf('todos') >= 0);
      if (ok) n++;
      li.hidden = !ok || n > limite;
    });
    cuenta.textContent = n + ' de ' + items.length + ' automatizaciones';
    vacio.hidden = n > 0;
    mas.hidden = n <= limite;
    mas.textContent = 'Mostrar más (' + Math.max(0, n - limite) + ' restantes)';
    var p = new URLSearchParams();
    Object.keys(f).forEach(function (k) { if (f[k].value) p.set(k, f[k].value); });
    if (location.protocol !== 'file:') history.replaceState(null, '', p.toString() ? '?' + p : location.pathname);
  }
  var ini = new URLSearchParams(location.search);
  Object.keys(f).forEach(function (k) { if (ini.get(k)) f[k].value = ini.get(k); f[k].addEventListener(k === 'q' ? 'input' : 'change', aplica); });
  orden.addEventListener('change', function () {
    items.sort(function (a, b) {
      return orden.value === 'nom' ? a.getAttribute('data-nom').localeCompare(b.getAttribute('data-nom'), 'es') : b.getAttribute('data-idx') - a.getAttribute('data-idx');
    }).forEach(function (li) { ul.appendChild(li); });
    aplica();
  });
  d.getElementById('filtros').addEventListener('submit', function (ev) { ev.preventDefault(); });
  aplica();
})();
