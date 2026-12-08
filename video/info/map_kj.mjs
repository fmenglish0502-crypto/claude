// [정보] 7편용 한국 남해~규슈 지도(부산·대마도·후쿠오카). 사용법: node map_kj.mjs <out.json>  (tools 폴더에서 실행)
import fs from 'fs';
import {geoEquirectangular, geoPath} from 'd3-geo';
import {feature} from 'topojson-client';
const topo = JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-10m.json'));
const all = feature(topo, topo.objects.countries);
const W=3400,H=1900,S=9000,K=S*Math.PI/180;
const proj = geoEquirectangular().rotate([-129.5,0]).scale(S).translate([W/2, 40.5*K]).clipExtent([[-50,-50],[W+50,H+50]]);
const path = geoPath(proj);
const pick = {KR:'410', JP:'392'};
let land='', hl={};
for (const f of all.features){ const d=path(f); if(!d) continue;
  const k=Object.keys(pick).find(k=>pick[k]===f.id); if(k) hl[k]=d; else land+=d; }
const P=(a)=>proj(a).map(v=>Math.round(v*10)/10);
const pts={BUSAN:P([129.04,35.1]),HITA:P([129.48,34.65]),IZU:P([129.29,34.2]),FUK:P([130.4,33.59]),NAGA:P([129.87,32.75]),SEOUL:P([126.98,37.57]),TOKYO:P([139.7,35.7])};
fs.writeFileSync(process.argv[2], JSON.stringify({W,H,land,hl,pts,routes:{}}));
console.log(pts, land.length, hl.KR.length, hl.JP.length);
