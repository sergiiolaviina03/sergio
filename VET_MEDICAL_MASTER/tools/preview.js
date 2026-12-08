// Uso: node tools/preview.js <ID> [outDir]
// Renderiza content/chapters/<ID>.html con el CSS del proyecto, guarda captura de página completa
// y una captura por figura en outDir (por defecto /tmp/vmm_preview/<ID>). Informa de SVG con texto fuera del viewBox.
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
(async () => {
  const id = process.argv[2]; const root = path.resolve(__dirname, '..');
  const out = process.argv[3] || `/tmp/vmm_preview/${id}`; fs.mkdirSync(out, { recursive: true });
  const css = fs.readFileSync(path.join(root, 'content/design/vmm.css'), 'utf8');
  const body = fs.readFileSync(path.join(root, `content/chapters/${id}.html`), 'utf8');
  const html = `<!doctype html><html lang="es"><head><meta charset="utf-8"><style>${css}</style></head><body>${body}</body></html>`;
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 1200 } });
  await p.setContent(html, { waitUntil: 'load' });
  const figs = await p.$$('figure.fig');
  let i = 0;
  for (const f of figs) { i++; await f.screenshot({ path: `${out}/fig${String(i).padStart(2, '0')}.png` }); }
  const issues = await p.evaluate(() => {
    const res = [];
    document.querySelectorAll('figure.fig svg').forEach((svg, k) => {
      const vb = svg.viewBox.baseVal; if (!vb) return;
      svg.querySelectorAll('text').forEach(t => {
        try { const bb = t.getBBox();
          if (bb.x < vb.x - 1 || bb.y < vb.y - 1 || bb.x + bb.width > vb.x + vb.width + 1 || bb.y + bb.height > vb.y + vb.height + 1)
            res.push(`fig${k + 1}: texto fuera del viewBox: "${t.textContent.slice(0, 40)}"`);
        } catch (e) {}
      });
    });
    return res;
  });
  const words = await p.evaluate(() => document.body.innerText.split(/\s+/).length);
  console.log(JSON.stringify({ figures: figs.length, words, issues }, null, 1));
  await b.close();
})();
