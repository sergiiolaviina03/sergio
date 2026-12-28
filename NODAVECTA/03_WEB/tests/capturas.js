/* Capturas reales (deviceScaleFactor 2) en 07_CAPTURAS_REALES/web/.  BASE=http://127.0.0.1:8931 node 03_WEB/tests/capturas.js */
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const path = require('path'), fs = require('fs');
const BASE = process.env.BASE || 'http://127.0.0.1:8931', OUT = path.resolve(__dirname, '../../07_CAPTURAS_REALES/web');
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await pw.chromium.launch();
  for (const [suf, w, h, movil] of [['escritorio', 1440, 900, false], ['movil', 390, 844, true]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2, isMobile: movil, hasTouch: movil }), p = await ctx.newPage();
    const foto = async nombre => { await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(700); await p.screenshot({ path: `${OUT}/${nombre}-${suf}.png` }); };
    await p.goto(BASE + '/'); await foto('01-inicio');
    await p.locator('#tablero').evaluate(x => window.scrollTo({ top: x.offsetTop - (window.innerWidth < 700 ? 60 : 68), behavior: 'instant' }));
    await p.locator('#tablero .decide').waitFor({ state: 'visible', timeout: 20000 });
    if (movil) await p.locator('#tablero .lienzo').evaluate(x => window.scrollTo({ top: x.getBoundingClientRect().top + scrollY + 290, behavior: 'instant' }));
    await foto('02-inicio-flujo-espera-decision');
    for (const [nombre, url, ancla] of [['03-precios', '/precios/', '.precios'], ['04-catalogo', '/soluciones/', '#filtros'], ['05-herramienta-ahorro', '/herramientas/calculadora-ahorro/', movil ? '#res' : '.tool'], ['06-formulario-contacto', '/contacto/', '.f-envio'], ['07-quien-esta-al-frente', '/nosotros/', '.persona'], ['08-casos-cuando-compensa', '/casos/', '.veredictos']]) {
      await p.goto(BASE + url);
      await p.locator(ancla).first().evaluate(x => window.scrollTo({ top: x.getBoundingClientRect().top + scrollY - 92, behavior: 'instant' }));
      await foto(nombre);
    }
    await ctx.close();
  }
  await b.close();
  console.log(fs.readdirSync(OUT).join('\n'));
})();
