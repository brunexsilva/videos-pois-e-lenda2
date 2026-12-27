import fs from 'fs';import * as tj from 'topojson-client';import {geoEquirectangular,geoPath} from 'd3-geo';
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/land-110m.json'));const f=tj.feature(w,w.objects.land);
const p=geoEquirectangular().translate([1024,512]).scale(2048/(2*Math.PI));fs.writeFileSync('terra.js','export const TERRA='+JSON.stringify(geoPath(p)(f))+';');
