/* Pruebas de navegador. Requiere servir.py en BASE:  BASE=http://127.0.0.1:8931 node 03_WEB/tests/e2e.js [--todas] */
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const fs = require('fs'), path = require('path'), assert = require('assert');
const BASE = process.env.BASE || 'http://127.0.0.1:8931', PUB = path.resolve(__dirname, '../publicar');
const res = []; let errores = [];
async function caso(nombre, f) { try { await f(); res.push(['OK', nombre]); } catch (e) { res.push(['FALLO', nombre, e.message.split('\n')[0]]); } }
const urls = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(x => x.isDirectory() ? (x.name === 'assets' ? [] : urls(path.join(d, x.name))) : x.name === 'index.html' ? ['/' + path.relative(PUB, d).split(path.sep).join('/') + (d === PUB ? '' : '/')] : []);

(async () => {
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, acceptDownloads: true });
  const p = await ctx.newPage();
  const terceros = new Set();
  p.on('pageerror', e => errores.push(p.url() + ' ' + e.message));
  p.on('console', m => { if (m.type() === 'error') errores.push(p.url() + ' ' + m.text()); });
  p.on('request', r => { if (!r.url().startsWith(BASE) && !/^(data|blob):/.test(r.url())) terceros.add(r.url()); });
  const ir = u => p.goto(BASE + u, { waitUntil: 'load' });
  const texto = s => p.locator(s).innerText();

  const todas = urls(PUB);
  for (const [nombre, w, h] of [['escritorio 1440', 1440, 900], ['móvil 390', 390, 844]]) {
    await caso(`sin desbordamiento horizontal ni errores de consola en ${todas.length} páginas (${nombre})`, async () => {
      await p.setViewportSize({ width: w, height: h }); const malas = [];
      for (const u of todas) { await ir(u); const sw = await p.evaluate(() => document.documentElement.scrollWidth); if (sw > w) malas.push(u + ' ' + sw); }
      assert.deepStrictEqual(malas.slice(0, 8), []);
    });
  }
  await p.setViewportSize({ width: 1440, height: 900 });
  await caso('ningún recurso de terceros ni cookies', async () => { assert.deepStrictEqual([...terceros], []); assert.strictEqual((await ctx.cookies()).length, 0); });

  await caso('portada: el flujo se detiene en la persona, se aprueba y termina', async () => {
    await ir('/'); await p.locator('#tablero .lienzo').scrollIntoViewIfNeeded();
    await p.locator('#tablero .decide').waitFor({ state: 'visible', timeout: 15000 });
    assert((await texto('#tablero .log')).includes('Diferencia: 10,00'));
    await p.click('#tablero [data-dec="si"]');
    await p.waitForFunction(() => document.querySelector('#tablero .log').textContent.includes('Fin del recorrido'), null, { timeout: 15000 });
  });
  await caso('portada: factura correcta no pide intervención y rechazo no registra', async () => {
    await ir('/'); await p.click('[data-esc="ok"]');
    await p.waitForFunction(() => document.querySelector('#tablero .log').textContent.includes('Fin del recorrido'), null, { timeout: 15000 });
    assert(await p.locator('#tablero .decide').isHidden());
    await p.click('[data-esc="nuevo"]'); await p.locator('#tablero .decide').waitFor({ state: 'visible' }); await p.click('[data-dec="no"]');
    await p.waitForFunction(() => document.querySelector('#tablero .log').textContent.includes('Nada se ha registrado'), null, { timeout: 15000 });
  });
  await caso('portada: comparador antes/después y pestañas por departamento con teclado', async () => {
    await ir('/'); await p.click('[data-ad="despues"]'); assert.strictEqual(await texto('#ad-min'), '2 min');
    await p.locator('#ad-n').fill('300'); assert.strictEqual(await texto('#ad-h'), '10 h');
    await p.focus('#t-administracion'); await p.keyboard.press('ArrowDown');
    assert(await p.locator('#p-correo').isVisible());
  });
  await caso('movimiento reducido: sin reproducción automática', async () => {
    const c = await b.newContext({ reducedMotion: 'reduce' }); const q = await c.newPage(); await q.goto(BASE + '/'); await q.locator('#tablero').scrollIntoViewIfNeeded(); await q.waitForTimeout(2000);
    assert((await q.locator('#tablero .log').innerText()).includes('Pulsa')); await c.close();
  });
  await caso('menú móvil abre, cierra con Escape y navega', async () => {
    await p.setViewportSize({ width: 390, height: 844 }); await ir('/'); assert(await p.locator('#menu').isHidden());
    await p.click('.burger'); assert(await p.locator('#menu').isVisible()); await p.keyboard.press('Escape'); assert(await p.locator('#menu').isHidden());
    await p.click('.burger'); await p.click('#menu >> text=Precios'); await p.waitForURL('**/precios/'); await p.setViewportSize({ width: 1440, height: 900 });
  });
  await caso('catálogo: búsqueda, filtros, orden y parámetro de URL', async () => {
    await ir('/soluciones/'); await p.fill('#q', 'factura'); const n = await p.locator('#catalogo li:visible').count(); assert(n > 0 && n < 118, String(n));
    await p.fill('#q', 'zzzz'); assert(await p.locator('#vacio').isVisible());
    await ir('/soluciones/?dep=ventas'); assert.strictEqual(await p.inputValue('#f-dep'), 'ventas');
    assert((await p.locator('#catalogo li:visible').count()) < 30); await p.selectOption('#f-ord', 'nom');
  });
  await caso('calculadora de ahorro: cifras correctas', async () => {
    await ir('/herramientas/calculadora-ahorro/'); const t = await texto('#res'); assert(t.includes('20,0 h') && t.includes('360 €') && t.includes('-60 €'), t);
    await p.fill('#gastoEvitable', '200'); assert((await texto('#res')).includes('140 €'));
  });
  await caso('ROI: recuperación y escenarios', async () => { await ir('/herramientas/calculadora-roi/'); const t = await texto('#res'); assert(t.includes('23,8 meses') && t.includes('Prudente'), t); });
  await caso('Índice NODA: 50 por defecto, 100 al máximo y veto', async () => {
    await ir('/herramientas/indice-noda/'); assert((await texto('#res .gran')).startsWith('50'));
    for (const id of ['frecuencia', 'tiempo', 'volumen', 'errores', 'estabilidad', 'datos', 'retorno']) await p.locator('#' + id).fill('5');
    for (const id of ['complejidad', 'riesgo']) await p.locator('#' + id).fill('1');
    assert((await texto('#res .gran')).startsWith('100')); await p.locator('#riesgo').fill('5'); assert((await texto('#res')).includes('Veto activo'));
  });
  for (const h of ['madurez-digital', 'potencial-automatizacion', 'diagnostico-inicial', 'selector', 'comparador', 'estimador'])
    await caso(`herramienta ${h}: calcula, reacciona y descarga informe`, async () => {
      await ir(`/herramientas/${h}/`); const antes = await texto('#res'); assert(antes.length > 40 && !/NaN|undefined|Infinity/.test(antes), antes);
      const sel = { 'madurez-digital': ['#m0', '5'], 'diagnostico-inicial': ['#datos', 'papel'], selector: ['#departamento', 'ventas'], comparador: ['#autoalojado', '3'], estimador: ['#complejidad', 'alta'] }[h];
      if (sel) await p.selectOption(sel[0], sel[1]); else await p.locator('#reglas').fill('1');
      const despues = await texto('#res'); assert.notStrictEqual(despues, antes); assert(!/NaN|undefined|Infinity/.test(despues));
      const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#descargar')]);
      const html = fs.readFileSync(await dl.path(), 'utf8'); assert(html.includes('Datos introducidos') && html.length > 700);
    });
  await caso('informe preliminar imprimible a PDF', async () => { await ir('/herramientas/diagnostico-inicial/'); await p.emulateMedia({ media: 'print' }); assert(await p.locator('#herr').isHidden()); assert((await p.pdf()).length > 10000); await p.emulateMedia({ media: null }); });

  for (const [u, extra] of [['/contacto/', async () => p.fill('#mensaje', 'Tecleamos facturas a mano cada viernes por la tarde.')],
    ['/diagnostico/', async () => { await p.selectOption('#sector', { index: 1 }); await p.selectOption('#personas', '3-10'); await p.fill('#procesos', 'Facturas de proveedor y presupuestos.'); }],
    ['/presupuesto/', async () => { await p.fill('#descripcion', 'Copiar pedidos de la tienda al programa.'); await p.fill('#programas', 'Tienda y ERP'); await p.fill('#volumen', '200'); await p.selectOption('#plazo', '3m'); }]])
    await caso(`formulario ${u}: valida, exige consentimiento y en local no envía`, async () => {
      const posts = []; const f = r => { if (r.method() !== 'GET') posts.push(r.url()); }; p.on('request', f);
      await ir(u); await p.click('.f-envio button[type=submit]');
      assert((await p.locator('.error').count()) >= 3); assert.strictEqual(await p.evaluate(() => document.activeElement.id), 'nombre');
      await p.fill('#nombre', 'Persona Ficticia'); await p.fill('#email', 'mal@'); await extra(); await p.click('.f-envio button[type=submit]');
      assert((await texto('.f-envio')).includes('Revisa el correo'));
      await p.fill('#email', 'prueba@example.com'); await p.click('.f-envio button[type=submit]'); assert((await texto('.f-envio')).includes('aceptación'));
      await p.check('[name=consentimiento]'); await p.click('.f-envio button[type=submit]');
      assert((await texto('.estado-form')).includes('No se ha enviado nada')); assert(p.url().endsWith(u), 'no debe redirigir'); assert.deepStrictEqual(posts, []); p.off('request', f);
    });
  await caso('formularios: cada parámetro de la URL rellena solo su campo', async () => {
    await ir('/diagnostico/?solucion=ADM-01&sector=gestorias'); assert.strictEqual(await p.inputValue('#sector'), 'gestorias');
    await ir('/presupuesto/?solucion=ADM-01&sector=gestorias'); assert.strictEqual(await p.inputValue('#solucion'), 'ADM-01');
  });
  await caso('catálogo: muestra por tandas y «Mostrar más» amplía', async () => {
    await ir('/soluciones/'); const n = await p.locator('#catalogo li:visible').count(); assert.strictEqual(n, 24); await p.click('.btn.mas'); assert.strictEqual(await p.locator('#catalogo li:visible').count(), 48);
  });
  await caso('formulario: la trampa antispam bloquea', async () => {
    await ir('/contacto/'); await p.fill('#nombre', 'Bot'); await p.fill('#email', 'bot@example.com'); await p.fill('#mensaje', 'Mensaje automático de publicidad repetida.'); await p.check('[name=consentimiento]');
    await p.evaluate(() => { document.querySelector('[name=web]').value = 'http://spam.example'; }); await p.click('.f-envio button[type=submit]'); assert((await texto('.estado-form')).includes('no enviada'));
  });

  await caso('demo facturas: detecta descuadre, registra la correcta y bloquea el duplicado', async () => {
    await ir('/demos/01-facturas/'); assert((await texto('#sim-out')).toLowerCase().includes('se detiene'));
    await p.click('[data-ej="1"]'); assert((await texto('#sim-out')).toLowerCase().includes('se registra'));
    await p.click('#sim-run'); assert((await texto('#sim-out')).includes('Mismo NIF y número'));
    await p.fill('#sim-texto', 'basura'); await p.click('#sim-run'); assert((await texto('#sim-out')).includes('No encuentro'));
  });
  await caso('demo duplicados: entrada editable', async () => {
    await ir('/demos/05-duplicados/'); assert((await texto('#sim-out')).includes('parejas sospechosas'));
    await p.fill('#sim-texto', 'Uno SL;a@x.example;600000001\nUno S.L.;a@x.example;600000001'); await p.click('#sim-run'); assert((await texto('#sim-out')).includes('1 parejas'));
  });
  await caso('demo correos: el cambio de cuenta va a una persona', async () => { await ir('/demos/02-correos/'); await p.click('[data-ej="2"]'); assert((await texto('#sim-out')).includes('cuenta bancaria')); });
  await caso('404 propia', async () => { const r = await p.goto(BASE + '/no-existe/abc/'); assert.strictEqual(r.status(), 404); assert((await texto('h1')).includes('nodo')); });
  errores = errores.filter(x => !(x.includes('no-existe') && x.includes('404')));
  await caso('abierta desde disco (file://): navegación y herramienta funcionan', async () => {
    const q = await ctx.newPage(); await q.goto('file://' + PUB + '/index.html'); await q.click('#menu >> text=Herramientas'); await q.waitForURL('**/herramientas/index.html');
    await q.click('text=Calculadora de ahorro'); await q.waitForURL('**/calculadora-ahorro/index.html'); assert((await q.locator('#res').innerText()).includes('20,0 h')); await q.close();
  });
  await caso('sin errores de JavaScript ni de CSP en toda la sesión', async () => assert.deepStrictEqual([...new Set(errores)].slice(0, 6), []));
  await b.close();
  res.forEach(r => console.log(r.join('  ')));
  const mal = res.filter(r => r[0] !== 'OK').length; console.log(`\n${res.length - mal}/${res.length} casos superados`); process.exit(mal ? 1 : 0);
})();
