// Renders comp.html frame by frame: node render.js out [f1,f2,...]
const {chromium}=require('playwright');const fs=require('fs');const OUT=process.argv[2];fs.mkdirSync(OUT,{recursive:true});
const only=process.argv[3]?process.argv[3].split(',').map(Number):null;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/comp.html',{waitUntil:'networkidle'});await p.evaluate(()=>window.ready);await p.waitForTimeout(500);
const fr=only||[...Array(800).keys()];
for(const f of fr){await p.evaluate(f=>window.setF(f),f);await p.screenshot({path:`${OUT}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:92})}
await b.close()})();
