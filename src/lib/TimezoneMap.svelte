<script lang="ts">
	import * as d3 from 'd3-geo';
	import * as GeoJSON from 'geojson';
	import * as topojson from 'topojson-client';
	import type { Topology } from 'topojson-specification';

	import landTopoJson from './assets/land.json';

	interface Props {
		timezone?: string | null;
		backgroundColor?: string;
		landColor?: string;
		foregroundColor?: string; // unselected band color (typically transparent or very light)
		selectedColor?: string;
		hoverColor?: string;
		showLines?: boolean;
		lineColor?: string;
		lineWidth?: number;
		timezoneColors?: Record<string, string>;
	}

	let {
		timezone = $bindable(null),
		backgroundColor = '#f0f0f0',
		landColor = '#dcdcdc',
		foregroundColor = 'transparent',
		selectedColor = 'rgba(102, 102, 102, 0.4)',
		hoverColor = 'rgba(153, 153, 153, 0.4)',
		showLines = true,
		lineColor = '#ffffff',
		lineWidth = 0.5,
		timezoneColors = {}
	}: Props = $props();

	function createLandPath(pathGen: d3.GeoPath) {
		const landData = landTopoJson as unknown as Topology;
		const landFeature = topojson.feature(landData, landData.objects.land);
		return pathGen(landFeature as GeoJSON.Feature) || '';
	}

	function generateTimezoneBands() {
		const bands = [];
		// Generate UTC-12 to UTC+12.
		// UTC 0 is -7.5 to 7.5 deg.
		// We have 24 bands total. -12 and +12 are effectively half-bands that meet at the antimeridian,
		// but typically we treat UTC-12 and UTC+12 as separate logical timezones depending on side of date line.
		// However, for simplicity of 24 slices, we can just do -11 to +12, or -12 to +11.
		// Standard offset map: UTC-11 to UTC+12.
		for (let offset = -11; offset <= 12; offset++) {
			const centerLon = offset * 15;
			const startLon = centerLon - 7.5;
			const endLon = centerLon + 7.5;

			// We build a simple geojson polygon
			const feature: GeoJSON.Feature<GeoJSON.Polygon> = {
				type: 'Feature',
				geometry: {
					type: 'Polygon',
					coordinates: [[
						[startLon, 90],
						[endLon, 90],
						[endLon, -90],
						[startLon, -90],
						[startLon, 90]
					]]
				},
				properties: {
					id: `UTC${offset >= 0 ? '+' : ''}${offset}`
				}
			};
			bands.push(feature);
		}
		return bands;
	}

	let hoveredTimezone = $state<string | null>(null);

	function onclick(e: MouseEvent) {
		if (!(e.target instanceof Element)) return;
		const id = e.target.getAttribute('data-tz-id');
		if (id) {
			timezone = id;
		}
	}

	function onkeydown(e: KeyboardEvent) {
		if (e.key !== 'Enter' && e.key !== ' ') return;
		if (!(e.target instanceof Element)) return;
		const id = e.target.getAttribute('data-tz-id');
		if (id) {
			timezone = id;
			e.preventDefault();
		}
	}

	function onmouseover(e: MouseEvent) {
		if (!(e.target instanceof Element)) return;
		const id = e.target.getAttribute('data-tz-id');
		if (id) {
			hoveredTimezone = id;
		}
	}

	function onmouseout() {
		hoveredTimezone = null;
	}

	function onfocus(e: FocusEvent) {
		if (!(e.target instanceof Element)) return;
		const id = e.target.getAttribute('data-tz-id');
		if (id) {
			hoveredTimezone = id;
		}
	}

	function onblur() {
		hoveredTimezone = null;
	}

	// Use Equirectangular to ensure bands are perfectly vertical rectangles
	const projection = d3.geoEquirectangular().fitSize([800, 400], { type: 'Sphere' });
	const pathGenerator = d3.geoPath().projection(projection);

	const landPathD = createLandPath(pathGenerator);

	const bands = generateTimezoneBands();
	const tzPaths = bands.map((d) => {
		const id = d.properties!.id as string;
		const generatedPath = pathGenerator(d);
		return { id, generatedPath: generatedPath || '' };
	});
</script>

<div class="map-container" style="background-color: {backgroundColor};">
	<svg viewBox="0 0 800 400" preserveAspectRatio="xMidYMid meet" class="map-svg">
		<g>
			<!-- Base Land Map -->
			<path d={landPathD} fill={landColor} stroke="none" />

			<!-- Timezone Bands Overlay -->
			{#each tzPaths as { id, generatedPath } (id)}
				{@const isSelected = id === timezone}
				{@const isHovered = id === hoveredTimezone}
				{@const customColor = timezoneColors[id]}

				{@const fill = isSelected
					? selectedColor
					: isHovered
						? hoverColor
						: (customColor || foregroundColor)}

				<path
					role="button"
					tabindex="0"
					data-tz-id={id}
					d={generatedPath}
					{fill}
					stroke={showLines ? lineColor : 'transparent'}
					stroke-width={lineWidth}
					{onclick}
					{onkeydown}
					{onmouseover}
					{onmouseout}
					{onfocus}
					{onblur}
					class="tz-band"
					aria-label="Timezone {id}"
					aria-pressed={isSelected}
				>
					<title>{id}</title>
				</path>
			{/each}
		</g>
	</svg>
</div>

<style>
	.map-container {
		width: 100%;
		height: 100%;
		overflow: hidden;
		position: relative;
	}

	.map-svg {
		width: 100%;
		height: auto;
		display: block;
	}

	.tz-band {
		cursor: pointer;
		transition: fill 0.2s ease;
		outline: none;
	}

	.tz-band:focus-visible {
		outline: 2px solid currentColor;
		outline-offset: -2px;
	}
</style>
