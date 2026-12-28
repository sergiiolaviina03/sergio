/* axe-core (WCAG 2.1 A y AA + buenas prácticas) en todas las páginas, escritorio y móvil.
   AXE=/ruta/node_modules/axe-core/axe.min.js BASE=http://127.0.0.1:8931 node 03_WEB/tests/axe.js */
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const fs = require('fs'), path = require('path');
const BASE = process.env.BASE || 'http://127.0.0.1:8931', PUB = path.resolve(__dirname, '../publicar');
const src = fs.readFileSync(process.env.AXE || require.resolve('axe-core/axe.min.js'), 'utf8');
const urls = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(x => x.isDirectory() ? (x.name === 'assets' ? [] : urls(path.join(d, x.name))) : x.name === 'index.html' ? [(d === PUB ? '/' : '/' + path.relative(PUB, d) + '/')] : []);
(async () => {
  const b = await pw.chromium.launch(), total = {}; let n = 0;
  const lista = urls(PUB).concat('/404.html');
  for (const [w, h] of [[1440, 900], [390, 844]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, bypassCSP: true, reducedMotion: 'reduce' }), p = await ctx.newPage();
    for (const u of lista) {
      await p.goto(BASE + u); await p.addScriptTag({ content: src });
      const r = await p.evaluate(() => axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'best-practice'] })); n++;
      for (const v of r.violations) { const k = v.id + ' (' + v.impact + ')'; total[k] = total[k] || { n: 0, ej: new Set() }; total[k].n += v.nodes.length; if (total[k].ej.size < 4) total[k].ej.add(u + ' ' + v.nodes[0].target.join(' ')); }
    }
    await ctx.close();
  }
  await b.close();
  console.log(`axe: ${n} análisis (${lista.length} páginas × 2 anchos), ${Object.keys(total).length} reglas incumplidas`);
  for (const [k, v] of Object.entries(total)) console.log(' ', k, v.n, [...v.ej]);
  process.exit(Object.keys(total).length ? 1 : 0);
})();
