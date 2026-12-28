(function () {
  'use strict';
  var d = document, C = window.NVCalc, D = NV.datos('datos-herr');
  if (!D) return;
  var form = d.getElementById('herr'), res = d.getElementById('res');
  var H = D.herramienta, el = NV.el, num = NV.num, eur = NV.eur;
  var v = function (n) { var x = form.elements[n]; return x ? (x.type === 'checkbox' ? x.checked : x.value) : ''; };
  var add = function (tag, t, cls, padre) { var x = el(tag, t, cls); (padre || res).appendChild(x); return x; };
  var kpi = function (etq, valor, nota, cls) { var k = add('div', null, 'kpi' + (cls ? ' ' + cls : '')); add('span', etq, '', k); add('b', valor, '', k); if (nota) add('p', nota, '', k); return k; };
  var barra = function (p, padre) { var b = add('div', null, 'barra', padre); var i = add('i', null, '', b); i.style.width = Math.max(0, Math.min(100, p)) + '%'; };
  var lista = function (items, padre) { var u = add('ul', null, 'ticks', padre); items.forEach(function (t) { add('li', t, '', u); }); return u; };
  var enlace = function (texto, url, padre) { var a = add('a', texto, '', padre); a.href = NV.url(url); return a; };
  var tabla = function (cab, filas) {
    var w = add('div', null, 'tabla'); w.tabIndex = 0;
    var t = add('table', null, '', w), tr = add('tr', null, '', add('thead', null, '', t));
    cab.forEach(function (c) { add('th', c, '', tr).scope = 'col'; });
    var tb = add('tbody', null, '', t);
    filas.forEach(function (f) { var r = add('tr', null, '', tb); f.forEach(function (c, i) { add(i ? 'td' : 'th', c, '', r); }); });
  };
  var leer = function (ids) { var o = {}; ids.forEach(function (i) { o[i] = v(i); }); return o; };
  var meses = function (m) { return m === null ? 'No se recupera' : m > 120 ? 'Más de 10 años' : num(m, 1) + ' meses'; };
  var autoLista = function (items) {
    var u = add('ul', null, 'ticks');
    items.forEach(function (x) { var li = add('li', null, '', u); enlace(x.a.nombre, '/soluciones/' + x.a.slug + '/', li); li.appendChild(d.createTextNode(' · Índice NODA ' + x.i + ' · desde ' + eur(x.a.coste.implantacion_desde))); });
  };

  var R = {
    'calculadora-ahorro': function () {
      var r = C.ahorro(leer(['ops', 'minManual', 'minAuto', 'pctExcepciones', 'minExcepcion', 'costeHora', 'gastoEvitable', 'costeMensual']));
      add('h2', 'Resultado mensual');
      kpi('1 · Tiempo ahorrado', num(r.horas, 1) + ' h', 'De ' + num(r.horasManual, 1) + ' h a ' + num(r.horasNuevo, 1) + ' h al mes. Al año: ' + num(r.horasAnio) + ' h.');
      kpi('2 · Capacidad recuperada', eur(r.capacidad), 'Valor de esas horas. No es dinero en caja.');
      kpi('3 · Ahorro económico real', eur(r.real), r.real > 0 ? 'Gasto que deja de salir, ya restado el coste del sistema.' : 'No dejas de pagar más de lo que cuesta el sistema. La mejora, si la hay, está en la capacidad.', 'real');
      if (r.empeora) add('p', 'Con estas cifras el flujo exigiría más tiempo que hacerlo a mano.');
    },
    'calculadora-roi': function () {
      var o = leer(['inversion', 'capacidad', 'pctAprovechado', 'gastoEvitable', 'costeMensual', 'meses']), r = C.roi(o);
      add('h2', 'Recuperación de la inversión');
      var p = r[1];
      add('p', meses(p.recuperacion), 'gran');
      add('p', 'en el escenario probable. Contando solo dinero que deja de salir: ' + meses(p.recuperacionCaja).toLowerCase() + '.');
      tabla(['Escenario', 'Beneficio al mes', 'Recupera en', 'Neto a ' + o.meses + ' m', 'ROI'], r.map(function (s) {
        return [s.nombre, eur(s.mensual), meses(s.recuperacion), eur(s.neto), s.roi === null ? '—' : num(s.roi) + ' %'];
      }));
    },
    'madurez-digital': function () {
      var r = C.madurez(D.dimensiones.map(function (dim, i) { return { dim: dim, v: v('m' + i) }; }));
      add('h2', 'Tu punto de partida'); add('p', r.total + '/100', 'gran'); add('p', r.nivel);
      r.dimensiones.forEach(function (x) { var k = kpi(x.dim, x.valor + '/100'); barra(x.valor, k); });
      var consejo = { Datos: 'Decide qué sistema manda en cada dato y limpia duplicados.', Procesos: 'Escribe los pasos de las tres tareas más frecuentes y cronométralas una semana.', Herramientas: 'Comprueba qué permite exportar o conectar cada programa antes de comprar otro.', Personas: 'Nombra un responsable por proceso y reserva tiempo para revisarlo.', Seguridad: 'Usuarios individuales, doble factor y una prueba de restauración de copias, antes que nada.' };
      add('h3', 'Empieza por aquí'); lista(r.debiles.map(function (x) { return consejo[x.dim]; }));
    },
    'potencial-automatizacion': function () {
      var r = C.potencial(leer(['horasSemana', 'pctRepetitivo', 'reglas', 'digital', 'estabilidad', 'pctExcepciones']));
      add('h2', 'Potencial estimado'); add('p', r.min + '–' + r.max + ' %', 'gran'); add('p', r.lectura + '.'); barra(r.max, res);
      kpi('Horas al mes que podrían liberarse', num(r.horasMin) + '–' + num(r.horasMax) + ' h', 'Estimación heurística. Se confirma observando la tarea.');
    },
    'indice-noda': function () {
      var o = leer(D.criterios.map(function (c) { return c.id; })), i = C.indiceNoda(o, D.criterios), b = C.banda(i, D.bandas);
      add('h2', 'Índice NODA'); add('p', i + '/100', 'gran'); add('p', b.nombre + ' · ' + b.accion); barra(i, res);
      if (C.veto(o)) add('p', 'Veto activo. ' + D.veto);
      add('h3', 'Lo que más resta');
      var faltan = D.criterios.map(function (c) { var x = +o[c.id]; if (c.inverso) x = 6 - x; return { n: c.nombre, p: c.peso * (5 - x) / 4 }; }).filter(function (x) { return x.p > 0; }).sort(function (a, b) { return b.p - a.p; }).slice(0, 3);
      lista(faltan.length ? faltan.map(function (x) { return x.n + ': −' + num(x.p, 1) + ' puntos'; }) : ['Nada: puntuación máxima.']);
    },
    'diagnostico-inicial': function () {
      var o = leer(['sector', 'claro', 'ops', 'minutos', 'costeHora', 'datos', 'reglas', 'sensibles', 'responsable']);
      o.departamentos = Array.prototype.filter.call(form.querySelectorAll('[name="dep[]"]'), function (x) { return x.checked; }).map(function (x) { return x.value; });
      var r = C.diagnostico(o, D.autos, D.criterios, D.precios);
      add('h2', 'Informe preliminar');
      add('p', 'Fecha: ' + new Date().toLocaleDateString('es-ES') + ' · Sector: ' + (D.sectores[o.sector] || 'sin especificar') + ' · Áreas: ' + (o.departamentos.map(function (x) { return D.deps[x]; }).join(', ') || 'sin especificar'));
      kpi('Vía recomendada', 'Ruta ' + r.ruta, r.ruta === 'A' ? 'Descubrimiento: primero priorizar.' : 'Proceso concreto: ficha, viabilidad y piloto.');
      kpi('Primer paso', r.paquete.nombre, (r.paquete.unidad === 'desde' ? 'Desde ' : '') + eur(r.paquete.precio) + ' + IVA');
      kpi('Tarea principal hoy', num(r.horas.horasManual) + ' h/mes', 'Si el flujo dejara un 20 % de trabajo manual (supuesto), liberaría unas ' + num(r.horas.horas) + ' h, con un valor de ' + eur(r.horas.capacidad) + '. No es ahorro en caja.');
      add('h3', 'Candidatas a estudiar'); autoLista(r.candidatas);
      if (r.avisos.length) { add('h3', 'Antes de construir'); lista(r.avisos); }
      add('h3', 'Siguientes pasos'); lista(['Cronometra la tarea durante una semana.', 'Anota las excepciones que aparezcan.', 'Pide una conversación de 20 minutos con este informe delante.']);
      add('p', 'Informe orientativo generado con reglas fijas a partir de tus respuestas. No es una auditoría ni una oferta.');
    },
    'selector': function () {
      var r = C.seleccionar(D.autos, leer(['departamento', 'sector', 'complejidad', 'presupuesto']), D.criterios);
      add('h2', r.length + (r.length === 1 ? ' coincidencia' : ' coincidencias'));
      if (!r.length) { add('p', 'Prueba a subir el presupuesto o la complejidad.'); return; }
      autoLista(r.slice(0, 8));
      if (r.length > 8) add('p', 'Se muestran las 8 primeras. El catálogo completo permite ver todas.');
    },
    'comparador': function () {
      var pesos = leer(Object.keys(D.etiquetas)), r = C.comparar(D.plataformas, pesos);
      add('h2', 'Encaje según tus prioridades');
      if (!r.some(function (x) { return x.puntos; })) { add('p', 'Marca al menos una prioridad.'); return; }
      r.forEach(function (x) { var k = kpi(x.nombre, x.puntos + ' %'); barra(x.puntos, k); enlace('Ver ficha', '/tecnologias/' + x.id + '/', k); });
      add('h3', 'Notas utilizadas (1–5)');
      tabla(['Criterio'].concat(D.plataformas.map(function (p) { return p.nombre; })), Object.keys(D.etiquetas).map(function (k) { return [D.etiquetas[k]].concat(D.plataformas.map(function (p) { return String(p.notas[k]); })); }));
    },
    'estimador': function () {
      var r = C.estimar(leer(['flujos', 'sistemas', 'complejidad', 'ia', 'documentos', 'migracion', 'sesiones', 'mantenimiento']), D.precios);
      add('h2', 'Rango orientativo'); add('p', eur(r.desde) + ' – ' + eur(r.hasta), 'gran');
      add('p', 'Sin IVA, licencias ni consumos. Encaja como ' + (r.paquete === 'piloto' ? 'piloto' : 'proyecto') + '.');
      tabla(['Bloque', 'Horas aprox.'], r.lineas.map(function (l) { return [l[0], num(l[1])]; }));
      kpi('Después, cada mes', r.mensual ? eur(r.mensual) : '0 €', r.mantenimiento);
      var a = add('p', null); enlace('Pedir un presupuesto con estos datos', '/presupuesto/', a);
    }
  };

  function pinta() {
    res.textContent = '';
    form.querySelectorAll('input[type="range"]').forEach(function (x) { var o = d.getElementById(x.id + '-o'); if (o) o.textContent = x.value; });
    R[H]();
  }
  form.addEventListener('input', pinta);
  form.addEventListener('change', pinta);
  form.addEventListener('submit', function (ev) { ev.preventDefault(); });
  pinta();

  d.getElementById('descargar').addEventListener('click', function () {
    var copia = res.cloneNode(true);
    copia.querySelectorAll('.barra').forEach(function (x) { x.remove(); });
    copia.querySelectorAll('a[href]').forEach(function (a) { a.setAttribute('href', new URL(a.getAttribute('href'), location.href).href); });
    var entradas = Array.prototype.filter.call(form.elements, function (x) { return x.labels && x.labels.length && (x.type !== 'checkbox' || x.checked); }).map(function (x) {
      var l = x.labels[0].cloneNode(true); l.querySelectorAll('select,input,output').forEach(function (y) { y.remove(); });
      var val = x.tagName === 'SELECT' ? x.options[x.selectedIndex].text : x.type === 'checkbox' ? 'Sí' : x.value;
      var li = el('li', l.textContent.trim().replace(/:$/, '') + ': ' + val); return li.outerHTML;
    }).join('');
    var doc = '<!doctype html><html lang="es"><meta charset="utf-8"><title>Informe orientativo · Nodavecta</title><style>body{font:15px/1.55 system-ui,sans-serif;max-width:760px;margin:40px auto;padding:0 20px;color:#0E1726}h1{border-bottom:4px solid #2440E6;padding-bottom:10px}table{border-collapse:collapse;width:100%}th,td{border:1px solid #DCD7CB;padding:6px 8px;text-align:left}.kpi{border-top:1px solid #DCD7CB;padding:8px 0}.kpi b{display:block;font-size:22px}.gran{font-size:34px;font-weight:700}</style><h1>nodavecta · ' + d.querySelector('h1').textContent + '</h1>' + copia.innerHTML + '<h2>Datos introducidos</h2><ul>' + entradas + '</ul><p><small>Cálculo orientativo realizado en tu navegador. No constituye oferta ni asesoramiento.</small></p></html>';
    var a = d.createElement('a');
    a.href = URL.createObjectURL(new Blob([doc], { type: 'text/html;charset=utf-8' }));
    a.download = 'nodavecta-' + H + '.html';
    d.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
  });
})();
