(function () {
  'use strict';
  var d = document;
  var quieto = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- tablero de proceso ---------- */
  var T = d.getElementById('tablero');
  if (T) {
    var log = T.querySelector('.log'), decide = T.querySelector('.decide'), btnPlay = T.querySelector('[data-accion="play"]');
    var ESC = {
      total: {
        0: ['Correo de «Suministros Ejemplo, S.L.» con un PDF adjunto.'],
        1: ['Extraídos: n.º F-0412, base 400,00 €, IVA 84,00 €, total 494,00 €.'],
        2: ['Base + IVA = 484,00 €, pero el documento dice 494,00 €. Diferencia: 10,00 €.', 'h'],
        3: ['El flujo se detiene. No registra nada hasta que decidas.', 'h'],
        4: ['Registrada con la corrección anotada y tu nombre en el historial.', 'ok'],
        5: ['PDF archivado por proveedor y fecha. Aviso enviado.', 'ok'],
        pregunta: 'El total no cuadra por 10,00 €. ¿Registrar con el importe corregido?',
        si: 'Aprobado: se registra 484,00 € y queda la incidencia anotada.', no: 'Rechazada: no se registra. Se prepara una petición de factura rectificativa para que la revises.'
      },
      ok: {
        0: ['Correo de «Suministros Ejemplo, S.L.» con un PDF adjunto.'],
        1: ['Extraídos: n.º F-0413, base 250,00 €, IVA 52,50 €, total 302,50 €.'],
        2: ['NIF válido, sumas correctas, no está duplicada. Sigue sola.', 'ok'],
        4: ['Registrada en contabilidad sin intervención.', 'ok'],
        5: ['PDF archivado por proveedor y fecha.', 'ok']
      },
      nuevo: {
        0: ['Llega una factura de un remitente que no está en tu lista.'],
        1: ['Extraídos: proveedor «Servicios Nuevos Demo», total 1.210,00 €.'],
        2: ['Las sumas cuadran, pero el proveedor no existe en el maestro.', 'h'],
        3: ['Dar de alta un proveedor es decisión de una persona.', 'h'],
        4: ['Alta revisada y factura registrada.', 'ok'],
        5: ['PDF archivado. Aviso enviado.', 'ok'],
        pregunta: 'Proveedor desconocido por 1.210,00 €. ¿Lo das de alta y registras?',
        si: 'Aprobado: proveedor dado de alta.', no: 'Rechazada: va a cuarentena y no se paga nada.'
      }
    };
    var esc = 'total', actual = -1, decision = null, timer = null, anim = null;
    var ruta = function () {
      if (esc === 'ok') return [0, 1, 2, 4, 5];
      return decision === 'no' ? [0, 1, 2, 3, 5] : [0, 1, 2, 3, 4, 5];
    };
    var escribe = function (t, cls) { var li = NV.el('li', t, cls); log.appendChild(li); log.scrollTop = log.scrollHeight; };
    var nodos = function (i) { return T.querySelectorAll('[data-n="' + i + '"]'); };
    var arista = function (a, b) { return T.querySelectorAll('[data-e="' + a + '-' + b + '"]'); };
    var viajar = function (a, b) {
      if (quieto) return;
      var svg = Array.prototype.filter.call(T.querySelectorAll('svg'), function (s) { return s.getBoundingClientRect().width > 0; })[0];
      if (!svg) return;
      var path = svg.querySelector('[data-e="' + a + '-' + b + '"]'), c = svg.querySelector('.pulso');
      if (!path) return;
      var len = path.getTotalLength(), t0 = null;
      cancelAnimationFrame(anim);
      var f = function (t) {
        t0 = t0 || t; var k = Math.min(1, (t - t0) / 450), p = path.getPointAtLength(len * k);
        c.setAttribute('cx', p.x); c.setAttribute('cy', p.y);
        if (k < 1) anim = requestAnimationFrame(f); else { c.setAttribute('cx', -20); c.setAttribute('cy', -20); }
      };
      anim = requestAnimationFrame(f);
    };
    var parar = function () { clearTimeout(timer); timer = null; btnPlay.querySelector('span').textContent = 'Reproducir'; };
    var reset = function () {
      parar(); cancelAnimationFrame(anim); actual = -1; decision = null; decide.hidden = true; log.textContent = '';
      T.querySelectorAll('.n').forEach(function (n) { n.classList.remove('activo', 'hecho', 'mal'); });
      T.querySelectorAll('.e').forEach(function (n) { n.classList.remove('on', 'onh'); });
      T.querySelectorAll('.pulso').forEach(function (c) { c.setAttribute('cx', -20); c.setAttribute('cy', -20); });
    };
    var avanzar = function () {
      var r = ruta(), pos = r.indexOf(actual);
      if (actual === 3 && !decision) return false;
      if (pos === r.length - 1) return false;
      var sig = r[pos + 1];
      if (actual >= 0) {
        nodos(actual).forEach(function (n) { n.classList.remove('activo'); n.classList.add('hecho'); });
        arista(actual, sig).forEach(function (x) { x.classList.add(sig === 3 || actual === 3 ? 'onh' : 'on'); });
        viajar(actual, sig);
      }
      actual = sig;
      nodos(sig).forEach(function (n) { n.classList.add('activo'); if (sig === 2 && esc !== 'ok') { n.classList.add('mal'); n.classList.remove('activo'); } });
      var m = ESC[esc][sig];
      if (m && !(decision === 'no' && sig === 5)) escribe(m[0], m[1]);
      if (decision === 'no' && sig === 5) escribe('Documento archivado como rechazado. Nada se ha registrado ni pagado.', 'h');
      if (sig === 3) { decide.hidden = false; decide.querySelector('p').textContent = ESC[esc].pregunta; if (tocado) decide.scrollIntoView({ block: 'nearest' }); parar(); return false; }
      if (sig === 5) { nodos(5).forEach(function (n) { n.classList.add('hecho'); }); escribe('Fin del recorrido.'); parar(); return false; }
      return true;
    };
    var bucle = function () { if (avanzar()) timer = setTimeout(bucle, quieto ? 700 : 1100); };
    var play = function () {
      if (timer) { parar(); return; }
      if (actual === 5) reset();
      if (actual < 0) log.textContent = '';
      if (actual === 3 && !decision) { decide.querySelector('button').focus(); return; }
      btnPlay.querySelector('span').textContent = 'Pausar'; bucle();
    };
    btnPlay.addEventListener('click', function () { tocado = true; play(); });
    T.querySelector('[data-accion="paso"]').addEventListener('click', function () { tocado = true; parar(); if (actual === 5) reset(); if (actual < 0) log.textContent = ''; avanzar(); });
    T.querySelector('[data-accion="reset"]').addEventListener('click', function () { tocado = true; reset(); escribe('Reiniciado.'); });
    T.querySelectorAll('[data-esc]').forEach(function (b) {
      b.addEventListener('click', function () {
        tocado = true; reset(); esc = b.getAttribute('data-esc');
        T.querySelectorAll('[data-esc]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        play();
      });
    });
    decide.querySelectorAll('[data-dec]').forEach(function (b) {
      b.addEventListener('click', function () {
        decision = b.getAttribute('data-dec'); decide.hidden = true;
        escribe('Tu decisión → ' + ESC[esc][decision], 'h'); btnPlay.querySelector('span').textContent = 'Pausar'; btnPlay.focus(); bucle();
      });
    });
    var tocado = false;
    if (!quieto && 'IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        if (es[0].isIntersecting) { io.disconnect(); if (!tocado) setTimeout(function () { if (!tocado) play(); }, 500); }
      }, { threshold: 0.45 });
      io.observe(T.querySelector('.lienzo'));
    }
  }

  /* ---------- antes / después ---------- */
  var C = d.getElementById('comparador-ad');
  if (C) {
    var n = d.getElementById('ad-n');
    var pinta = function () {
      var min = C.classList.contains('despues') ? 2 : 14, q = +n.value;
      d.getElementById('ad-n-out').textContent = q;
      d.getElementById('ad-min').textContent = min + ' min';
      d.getElementById('ad-h').textContent = NV.num(q * min / 60) + ' h';
    };
    n.addEventListener('input', pinta);
    C.querySelectorAll('[data-ad]').forEach(function (b) {
      b.addEventListener('click', function () {
        C.classList.toggle('despues', b.getAttribute('data-ad') === 'despues');
        C.querySelectorAll('[data-ad]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        pinta();
      });
    });
    pinta();
  }

  /* ---------- pestañas por departamento ---------- */
  var tabs = Array.prototype.slice.call(d.querySelectorAll('.dep [role="tab"]'));
  var sel = function (t, foco) {
    tabs.forEach(function (x) {
      var on = x === t; x.setAttribute('aria-selected', String(on)); x.tabIndex = on ? 0 : -1;
      d.getElementById(x.getAttribute('aria-controls')).hidden = !on;
    });
    if (foco) t.focus();
  };
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { sel(t); });
    t.addEventListener('keydown', function (ev) {
      var k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[ev.key];
      if (k) { ev.preventDefault(); sel(tabs[(i + k + tabs.length) % tabs.length], true); }
    });
  });
})();
