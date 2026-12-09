const { chromium } = require('playwright');
(async () => { const [,, inp, out, title] = process.argv; const b = await chromium.launch(); const p = await b.newPage();
 await p.goto('file://' + inp, { waitUntil: 'load' });
 await p.pdf({ path: out, format: 'A4', printBackground: true, outline: true, tagged: true, displayHeaderFooter: true,
  headerTemplate: `<div style="font-size:7px;width:100%;padding:0 16mm;color:#8A94A3;font-family:Inter,sans-serif;display:flex;justify-content:space-between"><span>VET MEDICAL MASTER</span><span>${title}</span></div>`,
  footerTemplate: '<div style="font-size:7px;width:100%;text-align:center;color:#8A94A3;font-family:Inter,sans-serif"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
  margin: { top: '18mm', bottom: '16mm', left: '16mm', right: '16mm' } });
 await b.close(); })();