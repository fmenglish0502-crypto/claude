// [정보] 5편용 유럽~중동 지도 (중심 경도 38도). 사용법: node map_eu.mjs <out.json>  (tools 폴더에서 실행)
import fs from 'fs';
import {geoEquirectangular, geoPath} from 'd3-geo';
import {feature} from 'topojson-client';
const topo = JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-10m.json'));
const all = feature(topo, topo.objects.countries);
const W=3400,H=1900,K=1300*Math.PI/180;
const proj = geoEquirectangular().rotate([-38,0]).scale(1300).translate([W/2, 72*K]);
const path = geoPath(proj);
const pick = {UA:'804', RU:'643', AE:'784'};
let land='', hl={};
for (const f of all.features){ const d=path(f); if(!d) continue; if(path.area(f)>W*H*0.5){console.log('skip',f.id);continue;}
  const k=Object.keys(pick).find(k=>pick[k]===f.id); if(k) hl[k]=d; else land+=d; }
const P=(a)=>proj(a).map(v=>Math.round(v*10)/10);
const line=(arr)=>'M'+arr.map(a=>P(a).join(',')).join(' L');
const pts={KYIV:P([30.52,50.45]),MOS:P([37.62,55.75]),ABU:P([54.37,24.45]),BRU:P([4.35,50.85]),UA:P([31,49]),RU:P([44,55]),
  E1:P([36.25,50.0]),E2:P([24.17,50.72]),E3:P([33.2,51.24]),E4:P([30.52,50.45]),E5:P([30.73,46.48]),E6:P([35.05,48.46]),
  R1:P([47.5,53.2]),R2:P([39.0,52.6]),R3:P([45.0,49.0])};
// 대략적인 전선(헤르손~하르키우 북쪽)
const routes={front:line([[32.6,46.6],[33.4,46.75],[35.0,47.45],[36.5,47.7],[37.5,48.1],[37.95,48.6],[38.0,49.1],[37.85,49.6],[37.3,50.15],[36.4,50.4]])};
fs.writeFileSync(process.argv[2], JSON.stringify({W,H,land,hl,pts,routes}));
console.log(pts, land.length);
