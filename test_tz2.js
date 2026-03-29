import * as d3 from 'd3-geo';
import * as topojson from 'topojson-client';
import fs from 'fs';

const landData = JSON.parse(fs.readFileSync('src/lib/assets/land.json', 'utf-8'));
const landFeature = topojson.feature(landData, landData.objects.land);

const projection = d3.geoEquirectangular().fitSize([800, 400], { type: 'Sphere' });

const pathGenerator = d3.geoPath().projection(projection);
console.log('Land bounds:', pathGenerator.bounds(landFeature));

for (let offset = -12; offset <= 12; offset++) {
    const centerLon = offset * 15;
    const startLon = centerLon - 7.5;
    const endLon = centerLon + 7.5;

    const poly = {
        type: 'Polygon',
        coordinates: [[
            [startLon, 90],
            [endLon, 90],
            [endLon, -90],
            [startLon, -90],
            [startLon, 90]
        ]]
    };

    const bounds = pathGenerator.bounds(poly);
    // console.log(`UTC${offset > 0 ? '+' : ''}${offset}: lon ${startLon} to ${endLon}`, bounds);
}
