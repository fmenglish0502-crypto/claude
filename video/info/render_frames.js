// HTML(GSAP 타임라인 'main')을 프레임마다 멈춰 찍기. 사용법: node render_frames.js <index.html> <출력폴더> <fps> <시작프레임> <끝프레임>
const {chromium}=require('playwright');
(async()=>{const [,,html,out,fps,a,b]=process.argv;
const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+html,{waitUntil:'load'});await p.waitForTimeout(500);
for(let f=+a;f<+b;f++){await p.evaluate(t=>{window.__timelines.main.seek(t,false)},f/(+fps));
await p.screenshot({path:`${out}/f_${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});}
await br.close();})();
