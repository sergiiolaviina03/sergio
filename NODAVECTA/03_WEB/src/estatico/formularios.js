(function () {
  'use strict';
  var d = document, q = new URLSearchParams(location.search);
  var MSG = function (c) {
    var v = c.validity;
    if (c.type === 'checkbox') return v.valueMissing ? 'Necesitamos tu aceptación para poder responderte.' : '';
    if (v.valueMissing) return 'Este campo es obligatorio.';
    if (v.typeMismatch || v.patternMismatch) return c.type === 'email' ? 'Revisa el correo: falta algo (ejemplo: nombre@empresa.es).' : 'Formato no válido.';
    if (c.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(c.value)) return 'Revisa el correo (ejemplo: nombre@empresa.es).';
    if (c.minLength > 0 && c.value.trim().length < c.minLength) return 'Escribe al menos ' + c.minLength + ' caracteres.';
    if (c.type === 'tel' && c.value && !/^[+\d][\d\s().-]{7,}$/.test(c.value)) return 'Revisa el teléfono.';
    if (c.type === 'number' && c.value && +c.value < 0) return 'Indica un número positivo.';
    return '';
  };

  d.querySelectorAll('.f-envio').forEach(function (f) {
    f.noValidate = true;
    var estado = f.querySelector('.estado-form');
    ['solucion', 'sector'].forEach(function (n) { if (q.get(n) && f.elements[n]) f.elements[n].value = q.get(n); });
    var campos = function () { return Array.prototype.filter.call(f.elements, function (c) { return c.name && c.type !== 'hidden' && c.type !== 'submit' && c.name !== 'web'; }); };
    var valida = function (c) {
      var m = MSG(c), caja = c.closest('.campo') || c.closest('.check').parentNode, id = 'err-' + c.name, p = d.getElementById(id);
      if (m) {
        if (!p) { p = NV.el('p', null, 'error'); p.id = id; if (c.type === 'checkbox') c.closest('.check').after(p); else caja.appendChild(p); }
        p.textContent = m; c.setAttribute('aria-invalid', 'true'); c.setAttribute('aria-describedby', id);
      } else { if (p) p.remove(); c.removeAttribute('aria-invalid'); c.removeAttribute('aria-describedby'); }
      return !m;
    };
    campos().forEach(function (c) { c.addEventListener('change', function () { if (c.getAttribute('aria-invalid')) valida(c); }); });
    f.addEventListener('submit', function (ev) {
      var malos = campos().filter(function (c) { return !valida(c); });
      estado.textContent = '';
      if (malos.length) { ev.preventDefault(); estado.textContent = 'Revisa ' + malos.length + (malos.length === 1 ? ' campo.' : ' campos.'); malos[0].focus(); return; }
      if (f.elements.web.value) { ev.preventDefault(); estado.textContent = 'Solicitud no enviada.'; return; }
      var modo = f.getAttribute('data-modo');
      if (modo === 'local') {
        ev.preventDefault();
        estado.textContent = '';
        estado.appendChild(NV.el('p', 'No se ha enviado nada. Tus datos son válidos, pero esta es la versión local y todavía no hay un servicio que reciba el formulario. Lo que has escrito sigue en la página.', 'callout aviso'));
        return;
      }
      if (modo === 'endpoint') {
        ev.preventDefault();
        var b = f.querySelector('button[type="submit"]'); b.disabled = true; estado.textContent = 'Enviando…';
        var datos = {}; new FormData(f).forEach(function (v, k) { datos[k] = v; });
        fetch(f.action, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(datos) })
          .then(function (r) { if (!r.ok) throw new Error(r.status); location.href = NV.url('/gracias/'); })
          .catch(function () { b.disabled = false; estado.textContent = 'No se ha podido enviar. Inténtalo de nuevo en unos minutos.'; });
      }
    });
  });
})();
