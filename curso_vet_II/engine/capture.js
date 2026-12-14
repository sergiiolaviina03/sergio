// node capture.js scenes.json plan.json outdir [workers]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{
  const scenes=JSON.parse(fs.readFileSync(process.argv[2]));const byId={};scenes.forEach(s=>byId[s.id]=s);
  const plan=JSON.parse(fs.readFileSync(process.argv[3]));const out=process.argv[4];const W=+(process.argv[5]||3);
  fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch({args:['--allow-file-access-from-files','--font-render-hinting=none']});
  const url='file://'+path.resolve(__dirname,'stage.html');
  let idx=0,done=0;
  async function worker(){
    const ctx=await b.newContext({viewport:{width:1920,height:1080},deviceScaleFactor:1});
    const p=await ctx.newPage();await p.goto(url);await p.evaluate(()=>document.fonts.ready);
    while(true){
      const i=idx++;if(i>=plan.length)break;const j=plan[i];
      const f=path.join(out,j.out);
      if(fs.existsSync(f)){done++;continue}
      await p.evaluate(([S,beat,frac,pause])=>{window._S=null;window.renderState(S,beat,frac,pause)},[byId[j.scene],j.beat,j.frac,j.pause]);
      await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
      await p.screenshot({path:f,type:'jpeg',quality:94});
      if(++done%200==0)console.log('frames',done,'/',plan.length);
    }
    await ctx.close();
  }
  await Promise.all(Array.from({length:W},worker));await b.close();console.log('done',done);
})();
