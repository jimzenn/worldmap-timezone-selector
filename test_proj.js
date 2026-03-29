import * as d3 from 'd3-geo';

const projection = d3.geoEquirectangular().fitSize([800, 400], { type: 'Sphere' });

console.log('Sphere bounds:', d3.geoPath(projection).bounds({ type: 'Sphere' }));
console.log('0, 0:', projection([0, 0]));
console.log('-180, 90:', projection([-180, 90]));
console.log('180, -90:', projection([180, -90]));
