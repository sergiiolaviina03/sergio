(function () {
  'use strict';
  var d = document, L = window.NVDemos, el = NV.el;
  var box = d.getElementById('sim');
  if (!box) return;
  var tipo = box.getAttribute('data-sim'), out = d.getElementById('sim-out'), ej = NV.datos('sim-ejemplos');
  var area = d.getElementById('sim-texto');
  var add = function (tag, t, cls, p) { var x = el(tag, t, cls); (p || out).appendChild(x); return x; };
  var tabla = function (cab, filas) {
    var w = add('div', null, 'tabla'); w.tabIndex = 0;
    var t = add('table', null, '', w), tr = add('tr', null, '', add('thead', null, '', t));
    cab.forEach(function (c) { add('th', c, '', tr).scope = 'col'; });
    var tb = add('tbody', null, '', t);
    filas.forEach(function (f) { var r = add('tr', null, '', tb); f.forEach(function (c) { var td = add('td', null, '', r); if (c && c.nodeType) td.appendChild(c); else td.textContent = c; }); });
  };
  var pill = function (t, c) { return el('span', t, 'pill' + (c ? ' ' + c : '')); };
  var run, registradas = [], libro = [];

  if (tipo === 'facturas') {
    var pintaLibro = function () {
      var reg = d.getElementById('sim-libro');
      reg.textContent = ''; if (!libro.length) return;
      add('h3', 'Registro de esta sesión', '', reg);
      var u = add('ul', null, 'ticks', reg);
      libro.forEach(function (f) { add('li', f.join(' · '), '', u); });
    };
    run = function (soloMirar) {
      out.textContent = '';
      var r = L.factura(area.value, registradas);
      add('h3', 'Resultado');
      add('p', null).appendChild(pill(r.decision === 'registrar' ? 'Pasa sola: se registra' : 'Se detiene: revisa una persona', r.decision === 'registrar' ? 'ok' : 'h'));
      tabla(['Control', 'Estado', 'Detalle'], r.controles.map(function (c) { return [c.nombre, pill(c.ok ? 'Correcto' : 'Falla', c.ok ? 'ok' : 'h'), c.detalle]; }));
      var registrar = function (marca) { registradas.push(r.clave); libro.push([r.campos.numero || '—', r.campos.emisor || '—', (r.campos.total || '—') + ' €', marca]); pintaLibro(); };
      var acciones = add('p', null);
      add('div', null, '').id = 'sim-libro';
      if (r.decision === 'registrar') { if (soloMirar !== true) registrar('Automática'); else pintaLibro(); }
      else {
        var b = add('button', null, 'btn btn-s', acciones); b.type = 'button'; add('span', 'Revisada: registrar bajo mi responsabilidad', '', b);
        b.addEventListener('click', function () { b.remove(); registrar('Aprobada por persona'); });
        pintaLibro();
      }
    };
  }

  if (tipo === 'duplicados') {
    run = function () {
      out.textContent = '';
      var r = L.duplicados(area.value);
      add('h3', r.registros + ' registros · ' + r.pares.length + ' parejas sospechosas');
      if (!r.pares.length) { add('p', 'No se ha encontrado ningún posible duplicado con estas reglas.'); return; }
      tabla(['Registros', 'Por qué', 'Propuesta'], r.pares.map(function (p) {
        return ['L' + p.a.linea + ' ' + p.a.nombre + '  ↔  L' + p.b.linea + ' ' + p.b.nombre, p.motivos.join(', '), pill(p.tipo === 'fusionar' ? 'Proponer fusión' : 'Decide una persona', p.tipo === 'fusionar' ? '' : 'h')];
      }));
      add('p', 'No se borra ni se fusiona nada: es una propuesta para revisar.');
    };
  }

  if (tipo === 'correos') {
    var as = d.getElementById('sim-asunto');
    run = function () {
      out.textContent = '';
      var r = L.correo(as.value, area.value);
      add('h3', r.categoria.nombre);
      var p = add('p', null);
      p.appendChild(pill(r.humano ? 'Va a una persona' : 'Se enruta solo', r.humano ? 'h' : 'ok'));
      if (r.urgente) { p.appendChild(d.createTextNode(' ')); p.appendChild(pill('Urgente', 'h')); }
      tabla(['Dato', 'Valor'], [['Confianza de la regla', r.confianza + ' %'], ['Palabras que lo deciden', r.palabras.join(', ') || '—'], ['Importes', r.datos.importes.join(', ') || '—'], ['Fechas', r.datos.fechas.join(', ') || '—'], ['Referencias', r.datos.referencias.join(', ') || '—']]);
      if (r.motivos.length) { var u = add('ul', null, 'ticks no'); r.motivos.forEach(function (m) { add('li', m, '', u); }); }
      if (r.borrador) { add('h3', 'Borrador (no se envía)'); add('pre', r.borrador, 'code').tabIndex = 0; } else add('p', 'No se propone borrador: lo redacta una persona.');
    };
  }

  d.getElementById('sim-run').addEventListener('click', function () { run(); });
  d.querySelectorAll('[data-ej]').forEach(function (b) {
    b.addEventListener('click', function () {
      var x = ej[+b.getAttribute('data-ej')];
      if (tipo === 'correos') { d.getElementById('sim-asunto').value = x[0]; area.value = x[1]; } else area.value = x;
      run();
    });
  });
  run(true);
})();
