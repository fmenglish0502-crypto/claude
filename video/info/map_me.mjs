// [정보] 3편용 중동~한국 지도 (중심 경도 90도). 사용법: node map_me.mjs <out.json>  (tools 폴더에서 실행)
import fs from 'fs';
import {geoEquirectangular, geoPath, geoContains} from 'd3-geo';
import {feature} from 'topojson-client';
const topo = JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-10m.json'));
const all = feature(topo, topo.objects.countries);
const W=3400,H=1900,K=1300*Math.PI/180;
const proj = geoEquirectangular().rotate([-90,0]).scale(1300).translate([W/2, 58*K]);
const path = geoPath(proj);
const pick = {IR:'364', OM:'512', AE:'784', SA:'682', KR:'410', IL:'376'};
let land='', hl={};
for (const f of all.features){ const d=path(f); if(!d) continue; if(path.area(f)>W*H*0.5){console.log('skip',f.id,f.properties.name);continue;}
  const k=Object.keys(pick).find(k=>pick[k]===f.id); if(k) hl[k]=d; else land+=d; }
const P=(a)=>proj(a).map(v=>Math.round(v*10)/10);
const line=(arr)=>'M'+arr.map(a=>P(a).join(',')).join(' L');
const pts={HORMUZ:P([56.4,26.55]),FUJ:P([56.6,25.1]),RAS:P([50.2,26.7]),YANBU:P([38.06,24.09]),ABQ:P([49.7,25.9]),
  KR:P([127.8,36.3]),IR:P([54,32.5]),SA:P([45,24]),OM:P([57,21]),AE:P([54.3,23.8]),PK:P([69,29]),
  F1:P([56.75,26.05]),F2:P([56.95,25.85]),F3:P([57.15,26.15]),F4:P([57.3,25.7]),F5:P([57.05,25.55])};
const routes={
  laneIn:line([[55.6,26.75],[56.2,26.72],[56.55,26.55],[56.8,26.2],[57.1,25.8]]),
  laneOut:line([[55.6,26.55],[56.15,26.58],[56.45,26.42],[56.65,26.1],[56.95,25.7]]),
  oman:line([[55.4,25.9],[56.05,26.1],[56.3,26.0],[56.45,25.6],[56.55,25.0],[56.9,24.5]]),
  pipe:line([[49.7,25.9],[46.7,24.7],[43,24.5],[38.06,24.09]]),
  gulf:line([[50.2,26.7],[53,26.4],[56.4,26.55],[58,24],[62,20],[72,10],[80,5]]),
  sea:line([[80,5],[95,6],[103,1.5],[110,10],[120,22],[126,32],[129.3,35.4]]),
  red:line([[38.06,24.09],[40.5,19],[43.4,12.6],[51,11.5],[65,8],[80,5]])};
// 이란 안의 고른 점들(시위·파업 표시용)
const irF=all.features.find(f=>f.id==='364'); const irDots=[];
for(let la=38.5;la>26;la-=1.6) for(let lo=45.5;lo<62;lo+=1.7){ if(geoContains(irF,[lo,la])) irDots.push(P([lo,la])); }
pts.TEH=P([51.4,35.7]); pts.BND=P([56.27,27.18]); pts.MSH=P([59.6,36.3]); pts.ISL=P([56.0,26.75]); pts.IL=P([35,31.5]);
fs.writeFileSync(process.argv[2], JSON.stringify({W,H,land,hl,pts,routes,irDots}));
console.log('irDots', irDots.length);
console.log(pts, land.length);
