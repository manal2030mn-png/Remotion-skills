// Frame-accurate recorder for the VELLUNE site: fake clock + seek-driven video playback.
const {chromium}=require('playwright');
const [W,H,OUT,MODE]=[+process.argv[2],+process.argv[3],process.argv[4],process.argv[5]||'tour'];
const fs=require('fs');fs.mkdirSync(OUT,{recursive:true});
(async()=>{
const b=await chromium.launch();
const mob=W<800;
const ctx=await b.newContext({viewport:{width:W,height:H},deviceScaleFactor:mob?2:1,isMobile:mob,hasTouch:mob});
await ctx.addInitScript(()=>{
  const P=HTMLMediaElement.prototype;
  const op=P.pause;
  P.play=function(){this.__t0=window.__f||0;this.__on=true;op.call(this);setTimeout(()=>this.dispatchEvent(new Event('playing')),0);return Promise.resolve()};
  P.pause=function(){this.__on=false;op.call(this)};
  window.__sync=async()=>{window.__f=(window.__f||0)+1;const ps=[];document.querySelectorAll('video').forEach(v=>{if(!v.__on)return;const d=v.duration||5;let t=((window.__f||0)-v.__t0)/30;if(t>=d-.04){t=d-.04;v.__on=false;setTimeout(()=>v.dispatchEvent(new Event('ended')),0)}
    if(Math.abs(v.currentTime-t)>.001)ps.push(new Promise(r=>{v.addEventListener('seeked',r,{once:true});v.currentTime=t;}))});await Promise.all(ps)};
});
const p=await ctx.newPage();
await p.goto('file:///home/user/Remotion-skills/vellune/index.html',{waitUntil:'networkidle'});
await p.evaluate(()=>{document.documentElement.style.scrollBehavior='auto';document.documentElement.style.scrollSnapType='none';document.querySelectorAll('.track').forEach(t=>{t.style.scrollBehavior='auto';t.style.scrollSnapType='none'})});
await p.waitForTimeout(1500);
await p.clock.install();
await p.evaluate(()=>scrollTo(0,0));
// restart first video under the fake clock
await p.evaluate(()=>{const v=document.getElementById('v0');v.currentTime=0;v.play()});
let i=0;
const shot=async()=>{await p.clock.runFor(33);await p.evaluate(()=>window.__sync());await p.screenshot({path:`${OUT}/${String(i++).padStart(4,'0')}.jpg`,type:'jpeg',quality:90})};
const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const top=id=>p.evaluate(i=>{const e=document.getElementById(i);return e.getBoundingClientRect().top+scrollY-(innerWidth<600?0:72)},id);
async function glide(to,n){const from=await p.evaluate(()=>scrollY);for(let k=0;k<n;k++){const t=ease((k+1)/n);await p.evaluate(y=>scrollTo(0,y),Math.round(from+(to-from)*t));await shot()}}
async function hold(n){for(let k=0;k<n;k++)await shot()}
async function slideGrid(n){const max=await p.evaluate(()=>{const g=document.getElementById('grid');return g.scrollWidth-g.clientWidth});for(let k=0;k<n;k++){const t=ease((k+1)/n);await p.evaluate(x=>{document.getElementById('grid').scrollLeft=x},Math.round(max*t));await shot()}}
await hold(150);                       // chocolate pour
await glide(await top('sundae'),30);await hold(130);   // sundae clip
await glide(await top('flavours'),30);await hold(45);await slideGrid(28);await hold(40);
await glide(await top('croissant'),30);await hold(260); // canvas pour + cut clip
await glide(await top('visit'),30);await hold(20);
await glide(await p.evaluate(()=>document.documentElement.scrollHeight-innerHeight),24);await hold(20);
console.log('frames',i);await b.close()})();
