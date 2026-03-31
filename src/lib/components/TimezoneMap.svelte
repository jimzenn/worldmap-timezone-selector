<script lang="ts">
  import { onMount } from 'svelte';
  import { geoEquirectangular, geoPath } from 'd3-geo';
  import * as topojson from 'topojson-client';
  import world from 'world-atlas/countries-50m.json';

  // Props
  export let value: number | null = null;
  export let width = 800;
  export let height = 400;
  export let backgroundColor = 'transparent';
  export let foregroundColor = '#cccccc';
  export let hoverColor = '#999999';
  export let selectedColor = '#444444';
  export let showLines = true;
  export let lineColor = '#ffffff';
  export let lineWidth = 1;
  export let overrideColors: Record<number, string> = {};

  // Internal state
  let pathData = '';
  let hoveredZone: number | null = null;

  // The 24 timezones (-12 to +11, or -11 to +12)
  // Let's divide into 24 standard slices.
  // Earth is 360 degrees. 24 zones -> 15 degrees per zone.
  // Equirectangular projection maps linearly: x = longitude, y = latitude.
  // Default bounds: longitude [-180, 180] -> x [0, width].
  // Timezone lines are normally at multiples of 15 shifted by 7.5.
  // Specifically: UTC 0 is from -7.5 to +7.5.
  // UTC -1 is -22.5 to -7.5.
  // ...
  // UTC -11 is -172.5 to -157.5.
  // UTC -12 is -180 to -172.5 AND UTC +12 is +172.5 to +180.
  // If we rotate the map by -7.5 degrees, the map is shifted.
  // The left edge will correspond to -172.5 degrees.
  // This perfectly aligns the slices!
  // Slice 0 (x=0 to w/24) -> UTC -11 (-172.5 to -157.5)
  // Slice 1 (x=w/24 to 2w/24) -> UTC -10 (-157.5 to -142.5)
  // ...
  // Slice 11 -> UTC 0 (-7.5 to +7.5)
  // ...
  // Slice 22 -> UTC +11 (+157.5 to +172.5)
  // Slice 23 -> UTC +12 (+172.5 to +187.5) -> Wraps to -187.5 which is -172.5.

  // Actually, wait, the problem asks for 24 timezones, usually ranging from UTC-11 to UTC+12, or UTC-12 to UTC+11.
  // The standard represents UTC-11 to UTC+12. Let's map slice index i (0 to 23) to UTC offset i - 11.
  // Slice 0 = UTC-11. Slice 11 = UTC 0. Slice 23 = UTC+12.

  const projection = geoEquirectangular()
    .scale(width / (2 * Math.PI))
    .translate([width / 2, height / 2])
    .rotate([-7.5, 0, 0]);

  const pathGenerator = geoPath(projection);

  onMount(() => {
    // Extract land feature
    // world-atlas has a single land feature that covers all landmasses.
    // Cast to any to bypass TS error as topojson types expect generic TopoJSON.Topology
    const land = topojson.feature(world as any, (world as any).objects.land);

    // Generate SVG path string
    pathData = pathGenerator(land) || '';
  });

  const sliceWidth = width / 24;

  function getUtcOffset(index: number) {
    return index - 11;
  }

  function handleKeydown(event: KeyboardEvent, index: number) {
    if (event.key === 'Enter' || event.key === ' ') {
      event.preventDefault();
      value = getUtcOffset(index);
    }
  }

  $: slices = Array.from({ length: 24 }).map((_, i) => {
    const utcOffset = getUtcOffset(i);
    const isSelected = value === utcOffset;
    const isHovered = hoveredZone === utcOffset;
    const overrideColor = overrideColors[utcOffset];

    let fillColor = foregroundColor;
    if (isSelected) {
      fillColor = selectedColor;
    } else if (isHovered) {
      fillColor = hoverColor;
    } else if (overrideColor) {
      fillColor = overrideColor;
    }

    return {
      index: i,
      utcOffset,
      fillColor
    };
  });
</script>

<svg
  {width}
  {height}
  viewBox="0 0 {width} {height}"
  style="background-color: {backgroundColor}; display: block; max-width: 100%; height: auto;"
>
  <defs>
    <!-- Define the world map path so we can clip it -->
    {#if pathData}
      <path id="world-map-path" d={pathData} />
    {/if}

    <!-- Define a clipPath for each timezone slice -->
    {#each Array.from({ length: 24 }) as _, i}
      <clipPath id="slice-{i}">
        <rect x={i * sliceWidth} y="0" width={sliceWidth} height={height} />
      </clipPath>
    {/each}
  </defs>

  {#if pathData}
    <!-- Render each timezone slice as a separate group to allow clicking the entire column -->
    {#each slices as slice}
      <g
        on:mouseenter={() => hoveredZone = slice.utcOffset}
        on:mouseleave={() => hoveredZone = null}
        on:click={() => value = slice.utcOffset}
        on:keydown={(e) => handleKeydown(e, slice.index)}
        role="button"
        tabindex="0"
        aria-label="Select timezone UTC{slice.utcOffset > 0 ? '+' : ''}{slice.utcOffset || ''}"
        style="cursor: pointer;"
      >
        <!-- A transparent rect spanning the whole slice allows clicking the ocean -->
        <rect
          x={slice.index * sliceWidth}
          y="0"
          width={sliceWidth}
          height={height}
          fill="transparent"
        />

        <!-- The map for this slice -->
        <use
          href="#world-map-path"
          clip-path="url(#slice-{slice.index})"
          fill={slice.fillColor}
          style="transition: fill 0.2s; pointer-events: none;"
        />
      </g>

      <!-- Render timezone dividing line -->
      {#if showLines && slice.index > 0}
        <line
          x1={slice.index * sliceWidth}
          y1="0"
          x2={slice.index * sliceWidth}
          y2={height}
          stroke={lineColor}
          stroke-width={lineWidth}
          pointer-events="none"
        />
      {/if}
    {/each}
  {/if}
</svg>
