import fs from 'fs';
import {geoEquirectangular, geoPath} from 'd3-geo';
import {feature} from 'topojson-client';
const topo = JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-50m.json'));
const all = feature(topo, topo.objects.countries);
const W=3200,H=1500;
const proj = geoEquirectangular().rotate([-190,0]).scale(705).translate([W/2, 75*705*Math.PI/180]);
const path = geoPath(proj);
const pick = {KR:'410', US:'840', CN:'156', JP:'392', CA:'124', IR:'364', UA:'804', RU:'643'};
let land='', hl={};
for (const f of all.features){ const d=path(f); if(!d) continue;
  const k=Object.keys(pick).find(k=>pick[k]===f.id); if(k) hl[k]=d; else land+=d; }
const pts={CA:proj([-100,58]),IR:proj([53,32]),KR:proj([127.8,36.3]),US:proj([-98,39]),CN:proj([104,34]),JP:proj([138,36]),SEOUL:proj([127,37.5])};
fs.writeFileSync(process.argv[2], JSON.stringify({W,H,land,hl,pts}));
console.log(pts, land.length);
