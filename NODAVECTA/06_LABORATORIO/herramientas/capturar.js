// Capturas y vídeos REALES del banco de pruebas (app.py debe estar en marcha).
// Uso: node herramientas/capturar.js http://127.0.0.1:8765 [--solo-capturas|--solo-videos] [NN-slug ...]
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node22/lib/node_modules/playwright'); }
const BASE = process.argv[2] || 'http://127.0.0.1:8765', modo = process.argv[3] || '', SOLO = process.argv.slice(4);
const OUT = path.resolve(__dirname, '../../07_CAPTURAS_REALES/laboratorio');
const DEMOS = fs.readdirSync(path.resolve(__dirname, '..')).filter(d => /^\d\d-/.test(d) && (!SOLO.length || SOLO.includes(d))).sort();
const ajustar = p => p.evaluate(() => document.querySelectorAll('textarea').forEach(t => { t.style.height = 'auto'; t.style.height = (t.scrollHeight + 4) + 'px'; }));
const restablecer = async (p, s) => { await p.goto(`${BASE}/demo/${s}`); await p.click('text=Restablecer datos de ejemplo'); await p.waitForLoadState(); };
const ejecutar = async p => { await Promise.all([p.waitForURL(/#resultado/), p.click('button.principal')]); };
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const navegador = await pw.chromium.launch({ args: ['--lang=es-ES'], env: { ...process.env, LANG: 'es_ES.UTF-8', LANGUAGE: 'es_ES' } });
  if (modo !== '--solo-videos') {
    const ctx = await navegador.newContext({ viewport: { width: 1240, height: 860 }, deviceScaleFactor: 2, locale: 'es-ES' });
    const p = await ctx.newPage();
    await p.goto(BASE + '/'); await p.evaluate(() => document.fonts.ready);
    if (!SOLO.length) await p.screenshot({ path: `${OUT}/00-portada.png`, fullPage: true });
    for (const s of DEMOS) {
      await restablecer(p, s); await ajustar(p);
      await p.locator('#entrada').screenshot({ path: `${OUT}/${s}_1-entrada.png` });
      await ejecutar(p); await p.evaluate(() => document.fonts.ready);
      const cortado = await p.evaluate(() => [...document.querySelectorAll('.tabla, .caja')].filter(e => e.scrollWidth > e.clientWidth + 2).map(e => e.id || e.textContent.slice(0, 50)));
      if (cortado.length) console.log('DESBORDE', s, cortado);
      for (const [id, n] of [['resultado', '2-resultado'], ['excepciones', '3-excepciones'], ['registro', '4-registro']])
        await p.locator('#' + id).screenshot({ path: `${OUT}/${s}_${n}.png` });
      console.log('capturada', s);
    }
    await ctx.close();
  }
  if (modo !== '--solo-capturas') {
    const guion = {
      '01-facturas': ['fra_descuadre_90.pdf'],
      '14-aprobaciones': ['S-002', 'S-003'],
      '15-agente': [null, null],
    };
    for (const [s, decisiones] of Object.entries(guion)) {
      const tmp = fs.mkdtempSync('/tmp/nv-video-');
      const ctx = await navegador.newContext({ locale: 'es-ES', viewport: { width: 1280, height: 720 }, recordVideo: { dir: tmp, size: { width: 1280, height: 720 } } });
      const p = await ctx.newPage(), pausa = ms => p.waitForTimeout(ms);
      const ver = async id => { await p.evaluate(i => document.getElementById(i).scrollIntoView({ behavior: 'smooth' }), id); await pausa(2600); };
      await restablecer(p, s); await pausa(2000); await ver('entrada');
      await p.locator('button.principal').scrollIntoViewIfNeeded(); await pausa(1200);
      await ejecutar(p); await pausa(2200); await ver('resultado');
      await p.mouse.wheel(0, 500); await pausa(2200); await ver('excepciones');
      for (let id of decisiones) {
        const fila = id ? p.locator('.cola li', { has: p.locator(`code:text-is("${id}")`) }) : p.locator('.cola li', { has: p.locator('button.aprobar') }).first();
        await fila.scrollIntoViewIfNeeded(); await pausa(900);
        await fila.locator('input[name=nota]').pressSequentially('Comprobado', { delay: 60 }); await pausa(500);
        await Promise.all([p.waitForNavigation(), fila.locator('button.aprobar').click()]);
        await pausa(900); await ver('excepciones');
      }
      await ver('resultado'); await p.mouse.wheel(0, 500); await pausa(2000); await ver('registro');
      const video = p.video(); await ctx.close();
      execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', await video.path(), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '26', '-movflags', '+faststart', `${OUT}/${s}.mp4`]);
      fs.rmSync(tmp, { recursive: true, force: true });
      console.log('vídeo', s);
    }
  }
  await navegador.close();
})().catch(e => { console.error(e); process.exit(1); });
