import * as d3 from 'd3-geo';
import * as topojson from 'topojson-client';
import fs from 'fs';

const landData = JSON.parse(fs.readFileSync('src/lib/assets/land.json', 'utf-8'));
const landFeature = topojson.feature(landData, landData.objects.land);

const projection = d3.geoEquirectangular()
    .scale(1)
    .translate([0, 0]);

const pathGenerator = d3.geoPath().projection(projection);
console.log('Land bounds:', pathGenerator.bounds(landFeature));
