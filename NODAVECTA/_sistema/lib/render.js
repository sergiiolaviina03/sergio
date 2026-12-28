// Uso: node render.js trabajos.json  → [{svg|html|url, out, w, h, scale?, full?, mobile?}]
const fs=require('fs'),path=require('path');let pw;try{pw=require('playwright')}catch{pw=require('/opt/node22/lib/node_modules/playwright')}
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));const b=await pw.chromium.launch();
for(const j of jobs){const ctx=await b.newContext({viewport:{width:j.w,height:j.h},deviceScaleFactor:j.scale||1,isMobile:!!j.mobile,hasTouch:!!j.mobile});const p=await ctx.newPage();
 if(j.svg){let s=fs.readFileSync(j.svg,'utf8').replace(/width="\d+" height="\d+"/,`width="${j.w}" height="${j.h}"`);await p.setContent(`<body style="margin:0;background:transparent">${s}</body>`)}
 else await p.goto(j.url||'file://'+path.resolve(j.html),{waitUntil:'load'});
 await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:j.out,fullPage:!!j.full,omitBackground:!!j.svg});await ctx.close()}
await b.close()})();
