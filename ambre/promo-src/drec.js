// Frame-accurate desktop capture of the AMBRÉ hero and croissant films.
const {chromium}=require('playwright');const fs=require('fs');const OUT=__dirname+'/d';fs.rmSync(OUT,{recursive:true,force:true});fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch();
const c=await b.newContext({viewport:{width:1440,height:810},deviceScaleFactor:1.34});
await c.addInitScript(()=>{const P=HTMLMediaElement.prototype,op=P.pause;
P.play=function(){this.__t0=window.__f||0;this.__on=true;op.call(this);return Promise.resolve()};P.pause=function(){this.__on=false;op.call(this)};
window.__sync=async()=>{window.__f=(window.__f||0)+1;const ps=[];document.querySelectorAll('video').forEach(v=>{if(!v.__on)return;const d=v.duration||5;let t=(((window.__f||0)-v.__t0)/30);if(!v.loop&&t>=d-.05){t=d-.05}else t=t%(d-.05);ps.push(new Promise(r=>{v.addEventListener('seeked',r,{once:true});v.currentTime=t}))});await Promise.all(ps)}});
const p=await c.newPage();await p.goto('file:///home/user/Remotion-skills/ambre/index.html',{waitUntil:'networkidle'});
await p.waitForTimeout(3500);await p.mouse.move(-10,-10);
await p.addStyleTag({content:'.rv{opacity:1!important;transform:none!important;transition:none!important}.cur{display:none!important}html{scroll-behavior:auto!important}'});
let i=0;const shot=async()=>{await p.evaluate(()=>window.__sync());await p.screenshot({path:`${OUT}/${String(i++).padStart(4,'0')}.jpg`,type:'jpeg',quality:90})};
await p.evaluate(()=>{const v=document.getElementById('vHero');v.currentTime=0;v.play()});
for(let k=0;k<200;k++)await shot();
await p.evaluate(()=>{const e=document.getElementById('croissant');scrollTo(0,e.offsetTop);dispatchEvent(new Event('scroll'));document.querySelectorAll('video').forEach(v=>v.pause())});
await p.waitForTimeout(800);await p.evaluate(()=>{const v=document.getElementById('vCro');v.dataset.auto=1;v.pause();v.currentTime=0});
for(let k=0;k<10;k++)await shot();
await p.evaluate(()=>document.getElementById('screen').click());
for(let k=0;k<170;k++)await shot();
console.log('frames',i);await b.close()})();
