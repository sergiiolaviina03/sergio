// Capturas REALES del sistema interno en modo demostración (app.py --demo debe estar en marcha).
// Uso: node capturar.js http://127.0.0.1:8765
const fs = require('fs'), path = require('path');
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const BASE = process.argv[2] || 'http://127.0.0.1:8765';
const OUT = path.resolve(__dirname, '../../07_CAPTURAS_REALES/sistema');
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const navegador = await pw.chromium.launch({ args: ['--lang=es-ES'], env: { ...process.env, LANG: 'es_ES.UTF-8', LANGUAGE: 'es_ES' } });
  const p = await (await navegador.newContext({ viewport: { width: 1360, height: 900 }, locale: 'es-ES' })).newPage();
  const foto = async (nombre, url) => {
    if (url) { const r = await p.goto(BASE + url); if (!r.ok()) throw new Error(`${url}: ${r.status()}`); }
    await p.screenshot({ path: `${OUT}/${nombre}.png`, fullPage: true });
  };
  await foto('01-inicio-avisos', '/');
  await foto('02-clientes', '/e/clientes');
  await foto('03-oportunidades-noda', '/e/oportunidades');
  await p.click('text=Recordatorios de citas');
  await foto('04-ficha-oportunidad');
  await foto('05-proyectos', '/e/proyectos');
  await p.goto(BASE + '/presupuestos');
  await p.locator('tr', { hasText: 'borrador' }).locator('a').first().click();
  await foto('06-presupuesto-borrador');
  await foto('07-rentabilidad', '/rentabilidad');
  await foto('08-informe-mensual', '/informe');
  await foto('09-copias', '/datos');
  await foto('10-versiones', '/e/versiones');
  await navegador.close();
})().catch(e => { console.error(e); process.exit(1); });
