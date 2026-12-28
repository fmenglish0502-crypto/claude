// [정보] 31편용 쿠바~플로리다 지도(아바나·마이애미·워싱턴). 사용법: node map_cu.mjs <out.json>  (tools 폴더에서 실행)
import fs from 'fs';
import {geoEquirectangular, geoPath} from 'd3-geo';
import {feature} from 'topojson-client';
const topo = JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-10m.json'));
const all = feature(topo, topo.objects.countries);
const W=3400,H=1900,S=4000,K=S*Math.PI/180;
const proj = geoEquirectangular().rotate([80,0]).scale(S).translate([W/2, H/2+27*K]).clipExtent([[-50,-50],[W+50,H+50]]);
const path = geoPath(proj);
const pick = {CU:'192', US:'840'};
let land='', hl={};
for (const f of all.features){ const d=path(f); if(!d) continue; if(path.area(f)>W*H*0.5){console.log('skip',f.id);continue;}
  const k=Object.keys(pick).find(k=>pick[k]===f.id); if(k) hl[k]=d; else land+=d; }
const P=(a)=>proj(a).map(v=>Math.round(v*10)/10);
const pts={HAV:P([-82.37,23.13]),MIA:P([-80.19,25.76]),KW:P([-81.78,24.55]),DC:P([-77.04,38.9]),CU:P([-79.5,21.8]),US:P([-84,33])};
fs.writeFileSync(process.argv[2], JSON.stringify({W,H,land,hl,pts,routes:{}}));
console.log(pts, land.length, hl.CU.length, hl.US.length);
