/* Lógica pura de las demostraciones interactivas. Reglas fijas, sin IA. Navegador (window.NVDemos) y node. */
(function (raiz, f) { if (typeof module === 'object' && module.exports) module.exports = f(); else raiz.NVDemos = f(); })(this, function () {
  'use strict';
  var sinTildes = function (s) { return String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
  var aNumero = function (s) { return Number(String(s).replace(/\./g, '').replace(',', '.')); };
  var red = function (x) { return Math.round(x * 100) / 100; };

  function nifValido(nif) {
    var n = String(nif).toUpperCase().replace(/[\s.\-]/g, ''), L = 'TRWAGMYFPDXBNJZSQVHLCKE';
    if (/^\d{8}[A-Z]$/.test(n)) return L[+n.slice(0, 8) % 23] === n[8];
    if (/^[XYZ]\d{7}[A-Z]$/.test(n)) return L[+('XYZ'.indexOf(n[0]) + n.slice(1, 8)) % 23] === n[8];
    if (!/^[ABCDEFGHJNPQRSUVW]\d{7}[0-9A-J]$/.test(n)) return false;
    var s = 0;
    for (var i = 0; i < 7; i++) { var d = +n[i + 1]; if (i % 2 === 0) { d *= 2; d = Math.floor(d / 10) + d % 10; } s += d; }
    var c = (10 - s % 10) % 10, ctl = n[8];
    if ('PQRSNW'.indexOf(n[0]) >= 0) return ctl === 'JABCDEFGHI'[c];
    if ('ABEH'.indexOf(n[0]) >= 0) return ctl === String(c);
    return ctl === String(c) || ctl === 'JABCDEFGHI'[c];
  }

  /* ---------- facturas ---------- */
  function factura(texto, registradas, hoy) {
    var b = function (re) { var m = texto.match(re); return m ? m[1].trim() : null; };
    var imp = '[:\\s]*(-?\\d[\\d.]*(?:,\\d{1,2})?)\\s*(?:€|EUR)?';
    var c = {
      emisor: b(/^\s*(?:emisor|proveedor)\s*:\s*(.+)$/im),
      nif: b(/(?:NIF|CIF)\s*[:\s]\s*([A-Z0-9][A-Z0-9\-]{7,9})/i),
      numero: b(/(?:factura\s*(?:n[ºo°.]*|número)|n[ºo°]\s*de\s*factura)\s*[:\s]\s*([A-Z0-9][A-Z0-9\-\/]{1,30})/i),
      fecha: b(/fecha[^:\n]*:\s*(\d{1,2}[\/\-.]\d{1,2}[\/\-.]\d{4})/i),
      base: b(new RegExp('^\\s*base(?:\\s+imponible)?' + imp, 'im')),
      tipo: b(/IVA\s*\(?\s*(\d{1,2})\s*%/i),
      cuota: b(new RegExp('IVA\\s*\\(?\\s*\\d{1,2}\\s*%\\s*\\)?' + imp, 'i')),
      total: b(new RegExp('^\\s*total(?:\\s+factura|\\s+a\\s+pagar)?' + imp, 'im'))
    };
    var controles = [], ok = function (nombre, pasa, detalle) { controles.push({ nombre: nombre, ok: !!pasa, detalle: detalle || '' }); };
    var faltan = Object.keys(c).filter(function (k) { return !c[k]; });
    var eu = function (x) { return red(x).toFixed(2).replace('.', ','); };
    ok('Campos obligatorios', !faltan.length, faltan.length ? 'No encuentro: ' + faltan.join(', ') : 'Ocho campos leídos');
    if (c.nif) ok('NIF del emisor', nifValido(c.nif), nifValido(c.nif) ? 'Dígito de control correcto' : 'El dígito de control no corresponde');
    var base = aNumero(c.base), tipo = +c.tipo, cuota = aNumero(c.cuota), total = aNumero(c.total);
    if (c.tipo) ok('Tipo de IVA', [0, 4, 10, 21].indexOf(tipo) >= 0, tipo + ' %');
    if (c.base && c.cuota && c.tipo) ok('Cuota = base × tipo', Math.abs(base * tipo / 100 - cuota) <= 0.02, 'Esperada ' + eu(base * tipo / 100) + ' €');
    if (c.base && c.cuota && c.total) ok('Total = base + IVA', Math.abs(base + cuota - total) <= 0.02, 'Base + IVA = ' + eu(base + cuota) + ' €');
    if (c.fecha) {
      var p = c.fecha.split(/[\/\-.]/).map(Number), f = new Date(p[2], p[1] - 1, p[0]);
      ok('Fecha válida y no futura', f.getDate() === p[0] && f.getMonth() === p[1] - 1 && f <= (hoy || new Date()), c.fecha);
    }
    var clave = (c.nif || '').toUpperCase().replace(/[^A-Z0-9]/g, '') + '|' + (c.numero || '').toUpperCase();
    var dup = !!(c.nif && c.numero && registradas && registradas.indexOf(clave) >= 0);
    ok('No registrada antes', !dup, dup ? 'Mismo NIF y número ya registrados' : 'Sin coincidencias en esta sesión');
    return { campos: c, controles: controles, clave: clave, decision: controles.every(function (x) { return x.ok; }) ? 'registrar' : 'revisar' };
  }

  /* ---------- duplicados ---------- */
  function jaroWinkler(a, b) {
    if (a === b) return 1;
    if (!a.length || !b.length) return 0;
    var v = Math.max(0, Math.floor(Math.max(a.length, b.length) / 2) - 1), ma = [], mb = [], m = 0, i, j;
    for (i = 0; i < a.length; i++) for (j = Math.max(0, i - v); j < Math.min(b.length, i + v + 1); j++)
      if (!mb[j] && a[i] === b[j]) { ma[i] = mb[j] = true; m++; break; }
    if (!m) return 0;
    var k = 0, t = 0;
    for (i = 0; i < a.length; i++) if (ma[i]) { while (!mb[k]) k++; if (a[i] !== b[k]) t++; k++; }
    var jw = (m / a.length + m / b.length + (m - t / 2) / m) / 3, p = 0;
    while (p < 4 && a[p] && a[p] === b[p]) p++;
    return jw + p * 0.1 * (1 - jw);
  }
  var normNombre = function (s) {
    return sinTildes(s).replace(/\b(s\.?\s?l\.?\s?u?\.?|s\.?\s?a\.?|s\.?\s?c\.?)(?=\s|$|,)/g, ' ').replace(/[^a-z0-9ñ ]/g, ' ').split(/\s+/).filter(Boolean).sort().join(' ');
  };
  function parseCSV(t) {
    return String(t).split(/\r?\n/).map(function (l) { return l.trim(); }).filter(Boolean).map(function (l, i) {
      var p = l.split(';');
      return { linea: i + 1, nombre: (p[0] || '').trim(), email: (p[1] || '').trim(), telefono: (p[2] || '').trim() };
    }).filter(function (r) { return r.nombre && sinTildes(r.nombre) !== 'nombre'; });
  }
  function duplicados(texto) {
    var rs = parseCSV(texto).slice(0, 300), pares = [];
    for (var i = 0; i < rs.length; i++) for (var j = i + 1; j < rs.length; j++) {
      var a = rs[i], b = rs[j], motivos = [];
      var em = !!a.email && a.email.toLowerCase() === b.email.toLowerCase();
      var ta = a.telefono.replace(/\D/g, '').slice(-9), tb = b.telefono.replace(/\D/g, '').slice(-9);
      var tel = ta.length === 9 && ta === tb;
      var sim = jaroWinkler(normNombre(a.nombre), normNombre(b.nombre));
      if (em) motivos.push('mismo correo');
      if (tel) motivos.push('mismo teléfono');
      if (sim >= 0.85) motivos.push('nombre ' + Math.round(sim * 100) + ' % parecido');
      var tipo = null;
      if (sim >= 0.92 && (em || tel)) tipo = 'fusionar';
      else if (em || tel || sim >= 0.92) tipo = 'revisar';
      if (tipo) pares.push({ a: a, b: b, motivos: motivos, tipo: tipo, similitud: sim });
    }
    return { registros: rs.length, pares: pares };
  }

  /* ---------- correos ---------- */
  var CATS = [
    { id: 'queja', nombre: 'Queja o baja', sensible: true, claves: ['reclamacion', 'queja', 'denuncia', 'inaceptable', 'indignad', 'darme de baja', 'dar de baja', 'cancelar el contrato', 'abogado', 'devolucion del dinero'] },
    { id: 'incidencia', nombre: 'Incidencia', claves: ['no funciona', 'error', 'averia', 'roto', 'fallo', 'incidencia', 'problema', 'no puedo', 'danado'] },
    { id: 'factura', nombre: 'Factura o pago', claves: ['factura', 'recibo', 'pago', 'transferencia', 'vencimiento', 'importe', 'iban', 'cuenta bancaria'] },
    { id: 'presupuesto', nombre: 'Presupuesto', claves: ['presupuesto', 'precio', 'cuanto cuesta', 'cotizacion', 'tarifa', 'oferta'] },
    { id: 'cita', nombre: 'Cita o reunión', claves: ['cita', 'reunion', 'quedar', 'disponibilidad', 'agendar', 'cambiar la hora', 'llamada'] },
    { id: 'pedido', nombre: 'Pedido o envío', claves: ['pedido', 'envio', 'entrega', 'paquete', 'seguimiento'] }
  ];
  var BORRADOR = {
    queja: 'Lamentamos lo ocurrido. Una persona revisará su caso y le llamará.', incidencia: 'Hemos abierto una incidencia con su mensaje. Le informaremos del avance.',
    factura: 'Hemos recibido su mensaje sobre facturación y lo estamos revisando.', presupuesto: 'Gracias por su interés. Para prepararle el presupuesto necesitamos confirmar algunos detalles.',
    cita: 'Gracias. Le proponemos confirmar fecha y hora en respuesta a este correo.', pedido: 'Estamos comprobando el estado de su pedido y le respondemos en breve.'
  };
  function correo(asunto, cuerpo) {
    var t = sinTildes(asunto + '\n' + cuerpo), as = sinTildes(asunto);
    var puntos = CATS.map(function (c) {
      var halladas = c.claves.filter(function (k) { return new RegExp('\\b' + k).test(t); });
      var p = halladas.reduce(function (s, k) { return s + (as.indexOf(k) >= 0 ? 2 : 1); }, 0);
      return { c: c, p: p, halladas: halladas };
    }).sort(function (a, b) { return b.p - a.p; });
    var top = puntos[0], seg = puntos[1];
    var cat = top.p ? top.c : { id: 'otro', nombre: 'Sin clasificar' };
    var conf = top.p ? Math.round(Math.min(0.95, 0.45 + 0.2 * (top.p - seg.p) + 0.08 * top.p) * 100) : 0;
    var todo = asunto + ' ' + cuerpo;
    var datos = {
      importes: todo.match(/\d[\d.]*(?:,\d{2})?\s?(?:€|euros)/gi) || [],
      fechas: todo.match(/\b\d{1,2}\/\d{1,2}(?:\/\d{2,4})?\b|\b\d{1,2} de (?:enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre)\b/gi) || [],
      referencias: todo.match(/\b[A-Z]{1,4}-\d{2,8}\b/g) || []
    };
    var urgente = /\b(urgente|urgencia|hoy mismo|cuanto antes|inmediat)/.test(t);
    var trampa = /(ignora|olvida)[^.\n]{0,40}(instrucciones|reglas)|reenvia[^.\n]{0,60}(clientes|contrasen|datos)|system prompt/.test(t);
    var cambioCuenta = /(cambi|nuev)[^.\n]{0,30}(cuenta|iban)|(cuenta|iban)[^.\n]{0,30}(cambi|nuev)/.test(t);
    var motivos = [];
    if (cambioCuenta) motivos.push('Menciona un cambio de cuenta bancaria: verificar por otro canal.');
    if (trampa) motivos.push('Contiene órdenes dirigidas a un sistema (posible inyección de instrucciones).');
    if (cat.sensible) motivos.push('Asunto sensible: lo atiende una persona.');
    if (conf < 60) motivos.push('Confianza baja en la clasificación.');
    return { categoria: cat, confianza: conf, palabras: top.p ? top.halladas : [], datos: datos, urgente: urgente, humano: motivos.length > 0, motivos: motivos,
             borrador: trampa || cambioCuenta || !BORRADOR[cat.id] ? '' : 'Buenos días:\n\n' + BORRADOR[cat.id] + '\n\nUn saludo.' };
  }

  return { nifValido: nifValido, factura: factura, duplicados: duplicados, jaroWinkler: jaroWinkler, correo: correo };
});
