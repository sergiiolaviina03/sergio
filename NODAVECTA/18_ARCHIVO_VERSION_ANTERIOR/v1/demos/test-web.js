// Test local JavaScript logic with minimal DOM stubs. Not a browser/end-to-end test.
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const src=fs.readFileSync(path.join(__dirname,'../web/assets/app.js'),'utf8');
const values={volume:300,minutes:6,share:70,rate:25,setup:1250,monthly:79};const callbacks={};
const f={elements:Object.fromEntries(Object.entries(values).map(([k,v])=>[k,{value:String(v)}])),checkValidity:()=>true,addEventListener:(k,fn)=>callbacks[k]=fn};
const nodes=Object.fromEntries(['hours','net','payback','year','demo','run-demo','download-demo','demo-body','demo-log','form-status'].map(k=>['#'+k,{}]));
let onready,formCallback; const form={addEventListener:(k,fn)=>formCallback=fn};
const ctx={Intl,Set,Math,Number,Blob,URL,setTimeout,location:{protocol:'file:',hostname:''},document:{addEventListener:(k,fn)=>onready=fn,querySelector:k=>k==='#roi'?f:k==='form[data-netlify]'?form:nodes[k]}};
vm.runInNewContext(src,ctx);onready();assert(nodes['#hours'].textContent.includes('21'));assert(nodes['#net'].textContent.includes('446'));assert(nodes['#payback'].textContent.includes('2,8'));assert(nodes['#year'].textContent.replace(/\D/g,'')==='4102');
f.elements.monthly.value='900';callbacks.input();assert(nodes['#payback'].textContent==='No recuperable');nodes['#run-demo'].onclick();assert(nodes['#demo-log'].textContent.includes('2 excepciones'));assert(nodes['#demo-body'].innerHTML.includes('Duplicado'));assert(nodes['#demo-body'].innerHTML.includes('Total no cuadra'));assert(nodes['#download-demo'].disabled===false);
let prevented=false;formCallback({preventDefault:()=>prevented=true});assert(prevented&&nodes['#form-status'].textContent.includes('no se ha enviado'));
console.log('10 comprobaciones JS correctas: ROI inicial y negativo, demo y formulario local.');
