// node export_maps.js scenes.json outdir  → PNG 3840x2160 de cada mapa (estado final) y de las escenas marcadas
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{
  const scenes=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch({args:['--allow-file-access-from-files']});
  const ctx=await b.newContext({viewport:{width:1920,height:1080},deviceScaleFactor:2});const p=await ctx.newPage();
  await p.goto('file://'+path.resolve(__dirname,'stage.html'));await p.evaluate(()=>document.fonts.ready);
  let n=0;
  for(const [i,S] of scenes.entries()){
    const isMap=S.items.some(it=>it.type=='map');
    if(!isMap)continue;
    await p.evaluate(S=>{window._S=null;window.renderState(S,9999,1,false)},S);
    await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
    const name=`mapa_${String(++n).padStart(2,'0')}_${S.title.replace(/[^A-Za-z0-9áéíóúñÁÉÍÓÚ]+/g,'_')}.png`;
    await p.screenshot({path:path.join(out,name)});
  }
  await b.close();console.log('mapas',n);
})();
