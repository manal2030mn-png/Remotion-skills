const {chromium}=require('playwright');
const [w,h,tag]=[+process.argv[2],+process.argv[3],process.argv[4]];
const fs=require('fs');const O=__dirname+'/raw';fs.mkdirSync(O,{recursive:true});
(async()=>{const b=await chromium.launch();const m=w<800;
const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:2,isMobile:m,hasTouch:m});const p=await c.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/Remotion-skills/vellune/index.html',{waitUntil:'networkidle'});
await p.evaluate(()=>{document.documentElement.style.scrollBehavior='auto';document.documentElement.style.scrollSnapType='none'});
const go=async(id,off=0)=>p.evaluate(([i,o])=>{const e=document.getElementById(i);scrollTo(0,e.getBoundingClientRect().top+scrollY-(innerWidth<600?0:72)+o)},[id,off]);
const seek=async(id,t)=>p.evaluate(async([i,t])=>{const v=document.getElementById(i);v.pause();await new Promise(r=>{v.addEventListener('seeked',r,{once:true});v.currentTime=t})},[id,t]);
const S=async n=>p.screenshot({path:`${O}/${tag}-${n}.jpg`,quality:90});
await p.waitForTimeout(1200);
for(const t of [1.2,2.6,4.2]){await seek('v0',t);await p.waitForTimeout(300);await S('pour'+t)}
await go('sundae');await p.waitForTimeout(1200);for(const t of [1.5,4.6]){await seek('v1',t);await p.waitForTimeout(300);await S('sundae'+t)}
await go('flavours');await p.waitForTimeout(1500);await S('flav0');
await p.evaluate(()=>{const g=document.getElementById('grid');g.style.scrollBehavior='auto';g.scrollLeft=g.scrollWidth});await p.waitForTimeout(900);await S('flav1');
await go('croissant');await p.waitForTimeout(1600);await S('cro0');await p.waitForTimeout(2600);await S('cro1');await p.waitForTimeout(5500);await S('cro2');
await go('visit');await p.waitForTimeout(1200);await S('visit');
await p.evaluate(()=>scrollTo(0,document.documentElement.scrollHeight));await p.waitForTimeout(800);await S('foot');
console.log(tag,'errors',errs);await b.close()})();
