const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const m=JSON.parse(fs.readFileSync(process.argv[2]));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:m.W,height:m.H},deviceScaleFactor:+(process.argv[4]||1)});
await p.setContent(`<html><body style="margin:0;background:transparent"><svg width="${m.W}" height="${m.H}"><path d="${m.land}" fill="#1a2342" stroke="#2c3a66" stroke-width="1.5"/></svg></body></html>`);
await p.screenshot({path:process.argv[3],omitBackground:true,timeout:0});await b.close();console.log('ok')})();
