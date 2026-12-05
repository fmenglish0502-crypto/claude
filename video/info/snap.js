const {chromium}=require('playwright');
(async()=>{const [,,html,out,...ts]=process.argv;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('console',m=>console.log('console',m.text()));p.on('pageerror',e=>console.log('err',e.message));
console.time('goto');await p.goto('file://'+html,{waitUntil:'load'});console.timeEnd('goto');await p.waitForTimeout(500);
for(const t of ts){console.time(t);await p.evaluate(t=>{window.__timelines.main.seek(+t,false)},t);
await p.screenshot({path:`${out}_${t}.png`,timeout:120000});console.timeEnd(t);}
await b.close();})();
