/* Lógica de cálculo pura (sin DOM). Se usa en el navegador (window.NVCalc) y en node (require). */
(function (raiz, f) { if (typeof module === 'object' && module.exports) module.exports = f(); else raiz.NVCalc = f(); })(this, function () {
  'use strict';
  var nn = function (x) { x = Number(x); return isFinite(x) && x > 0 ? x : 0; };
  var pct = function (x) { return Math.min(100, nn(x)); };
  var lim = function (x, a, b) { x = Math.round(Number(x)); return isFinite(x) ? Math.min(b, Math.max(a, x)) : a; };

  function indiceNoda(v, criterios) {
    var t = criterios.reduce(function (s, c) {
      var x = lim(v[c.id], 1, 5); if (c.inverso) x = 6 - x;
      return s + c.peso * (x - 1) / 4;
    }, 0);
    return Math.round(t);
  }
  function banda(i, bandas) { return bandas.filter(function (b) { return i >= b.desde; })[0]; }
  function veto(v) { return Number(v.riesgo) === 5 || Number(v.datos) === 1; }

  /* Tres magnitudes distintas: tiempo (horas), capacidad (valor de esas horas) y dinero que deja de salir. */
  function ahorro(o) {
    var manual = nn(o.ops) * nn(o.minManual) / 60;
    var nuevo = nn(o.ops) * (nn(o.minAuto) + pct(o.pctExcepciones) / 100 * nn(o.minExcepcion)) / 60;
    var horas = Math.max(0, manual - nuevo);
    return { horasManual: manual, horasNuevo: nuevo, horas: horas, horasAnio: horas * 12, capacidad: horas * nn(o.costeHora),
             real: nn(o.gastoEvitable) - nn(o.costeMensual), empeora: nuevo > manual };
  }

  var ESCENARIOS = [
    { id: 'prudente', nombre: 'Prudente', beneficio: 0.6, inversion: 1.25 },
    { id: 'probable', nombre: 'Probable', beneficio: 1, inversion: 1 },
    { id: 'favorable', nombre: 'Favorable', beneficio: 1.15, inversion: 0.95 }
  ];
  function roi(o) {
    var meses = nn(o.meses) || 24;
    return ESCENARIOS.map(function (s) {
      var inv = nn(o.inversion) * s.inversion;
      var bruto = (nn(o.gastoEvitable) + nn(o.capacidad) * pct(o.pctAprovechado) / 100) * s.beneficio;
      var mensual = bruto - nn(o.costeMensual);
      var caja = nn(o.gastoEvitable) * s.beneficio - nn(o.costeMensual);
      return { id: s.id, nombre: s.nombre, inversion: inv, mensual: mensual, caja: caja,
               recuperacion: mensual > 0 ? inv / mensual : null, recuperacionCaja: caja > 0 ? inv / caja : null,
               neto: mensual * meses - inv, roi: inv > 0 ? (mensual * meses - inv) / inv * 100 : null };
    });
  }

  /* respuestas: [{dim, v (1..5)}] */
  function madurez(respuestas) {
    var dims = {}, total = 0;
    respuestas.forEach(function (r) {
      var p = (lim(r.v, 1, 5) - 1) / 4 * 100;
      (dims[r.dim] = dims[r.dim] || []).push(p); total += p;
    });
    var out = Object.keys(dims).map(function (k) { return { dim: k, valor: Math.round(dims[k].reduce(function (a, b) { return a + b; }, 0) / dims[k].length) }; });
    var g = respuestas.length ? Math.round(total / respuestas.length) : 0;
    var nivel = g >= 75 ? 'Avanzado' : g >= 50 ? 'En marcha' : g >= 25 ? 'Inicial' : 'En papel y memoria';
    return { total: g, nivel: nivel, dimensiones: out, debiles: out.slice().sort(function (a, b) { return a.valor - b.valor; }).slice(0, 2) };
  }

  function potencial(o) {
    var r = (lim(o.reglas, 1, 5) - 1) / 4, d = (lim(o.digital, 1, 5) - 1) / 4, s = (lim(o.estabilidad, 1, 5) - 1) / 4;
    var base = pct(o.pctRepetitivo) * r * (0.4 + 0.6 * d) * (0.5 + 0.5 * s) * (1 - pct(o.pctExcepciones) / 100);
    var min = Math.round(base * 0.7), max = Math.min(90, Math.round(base * 1.1));
    var h = nn(o.horasSemana) * 52 / 12;
    return { min: min, max: max, horasMin: h * min / 100, horasMax: h * max / 100,
             lectura: max >= 50 ? 'Buen candidato' : max >= 25 ? 'Candidato parcial: simplifica antes' : 'Poco potencial hoy' };
  }

  var HORAS_FLUJO = { baja: 14, media: 18, alta: 32 };
  function estimar(o, P) {
    var flujos = lim(o.flujos, 1, 12), sistemas = lim(o.sistemas, 1, 10), c = HORAS_FLUJO[o.complejidad] ? o.complejidad : 'media';
    var lineas = [['Análisis, construcción y pruebas (' + flujos + (flujos > 1 ? ' flujos' : ' flujo') + ')', HORAS_FLUJO[c] * (1 + 0.75 * (flujos - 1))]];
    if (sistemas > 2) lineas.push(['Sistemas adicionales', 6 * (sistemas - 2)]);
    if (o.ia) lineas.push(['Evaluación y control de IA', 14]);
    if (o.documentos) lineas.push(['Lectura de documentos y bandeja de revisión', 10]);
    if (o.migracion) lineas.push(['Depuración y carga de datos existentes', 12]);
    var ses = lim(o.sesiones || 0, 0, 10);
    if (ses) lineas.push(['Formación (' + ses + ' sesiones)', 4 * ses]);
    var horas = lineas.reduce(function (s, l) { return s + l[1]; }, 0);
    var esPiloto = flujos === 1 && sistemas <= 2 && !o.ia && !o.migracion;
    var pid = esPiloto ? 'piloto' : 'proyecto';
    var pq = P.paquetes.filter(function (p) { return p.id === pid; })[0], suelo = pq.precio, tarifa = pq.precio / pq.horas;
    var red = function (x) { return Math.round(x / 50) * 50; };
    var desde = Math.max(suelo, red(horas * 0.85 * tarifa));
    var hasta = Math.max(red(desde * 1.25), red(horas * 1.3 * tarifa));
    var mant = P.mantenimiento.filter(function (m) { return m.id === o.mantenimiento; })[0];
    return { horas: Math.round(horas), lineas: lineas, desde: desde, hasta: hasta, paquete: pid, mensual: mant ? mant.precio_mes : 0, mantenimiento: mant ? mant.nombre : 'Sin plan mensual' };
  }

  function comparar(plataformas, pesos) {
    var suma = Object.keys(pesos).reduce(function (s, k) { return s + nn(pesos[k]); }, 0);
    return plataformas.map(function (p) {
      var t = Object.keys(pesos).reduce(function (s, k) { return s + nn(pesos[k]) * (p.notas[k] - 1) / 4; }, 0);
      return { id: p.id, nombre: p.nombre, puntos: suma ? Math.round(t / suma * 100) : 0 };
    }).sort(function (a, b) { return b.puntos - a.puntos; });
  }

  function seleccionar(autos, f, criterios) {
    var orden = { baja: 1, media: 2, alta: 3 };
    return autos.filter(function (a) {
      return (!f.departamento || a.departamento === f.departamento) &&
        (!f.sector || a.sectores.indexOf(f.sector) >= 0 || a.sectores.indexOf('todos') >= 0) &&
        (!f.complejidad || orden[a.complejidad] <= orden[f.complejidad]) &&
        (!f.presupuesto || a.coste.implantacion_desde <= Number(f.presupuesto));
    }).map(function (a) { return { a: a, i: indiceNoda(a.indice, criterios) }; })
      .sort(function (x, y) {
        /* a igualdad de condiciones, primero lo específico del sector */
        var sx = f.sector && x.a.sectores.indexOf(f.sector) >= 0 ? 1 : 0, sy = f.sector && y.a.sectores.indexOf(f.sector) >= 0 ? 1 : 0;
        return (sy - sx) || (y.i - x.i) || x.a.id.localeCompare(y.a.id);
      });
  }

  function diagnostico(r, autos, criterios, P) {
    var deps = r.departamentos || [];
    var vistas = [];
    var listas = (deps.length ? deps : ['']).map(function (d) { return seleccionar(autos, { departamento: d, sector: r.sector }, criterios); });
    for (var k = 0; vistas.length < 5 && k < 5; k++) listas.forEach(function (l) { if (l[k] && vistas.length < 5) vistas.push(l[k]); });
    var avisos = [];
    if (r.datos === 'papel') avisos.push('La información llega en papel: el primer paso es digitalizarla, y eso puede cambiar el orden de prioridades.');
    if (r.reglas === 'no') avisos.push('Si las reglas no están escritas, conviene acordarlas antes de construir nada.');
    if (r.sensibles === 'si') avisos.push('Hay datos sensibles o decisiones sobre personas: se requiere revisión de protección de datos antes del diseño.');
    if (r.responsable === 'no') avisos.push('Falta una persona responsable del proceso. Sin ella, las excepciones se quedan sin dueño.');
    var ruta = r.claro === 'si' ? 'B' : 'A';
    var paso = ruta === 'B' && r.datos !== 'papel' && r.reglas !== 'no' && r.sensibles !== 'si' ? 'piloto' : (deps.length > 2 ? 'auditoria' : 'diagnostico');
    return { ruta: ruta, paquete: P.paquetes.filter(function (p) { return p.id === paso; })[0], candidatas: vistas, avisos: avisos,
             horas: ahorro({ ops: r.ops, minManual: r.minutos, minAuto: nn(r.minutos) * 0.2, costeHora: r.costeHora }) };
  }

  return { indiceNoda: indiceNoda, banda: banda, veto: veto, ahorro: ahorro, roi: roi, ESCENARIOS: ESCENARIOS, madurez: madurez,
           potencial: potencial, estimar: estimar, comparar: comparar, seleccionar: seleccionar, diagnostico: diagnostico };
});
