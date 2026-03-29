# svelte-timezone-selector

A high-precision monochrome vector world map timezone selector component for Svelte 5.

## Features

- Timezone selection based on simple longitudinal dividers (UTC offsets) rather than political boundaries.
- Uses an Equirectangular projected borderless world map.
- Clickable and visually distinct UTC offsets.
- Highly configurable styling (background, landmass, foreground bands, selected, hover).
- Optional and configurable timezone dividing lines.
- Override colors for specific timezones.
- Svelte 5 compatible.

## Installation

```bash
npm install svelte-timezone-selector d3-geo topojson-client geojson
```

*(Note: Requires peer dependency `svelte@^5.0.0`)*

## Usage

```svelte
<script>
  import { TimezoneMap } from 'svelte-timezone-selector';

  let selectedTimezone = $state('UTC+0');

  // Optional: override colors for specific timezones
  let customColors = {
    'UTC-5': 'rgba(255, 0, 0, 0.2)',
    'UTC+9': 'rgba(0, 255, 0, 0.2)'
  };
</script>

<div style="height: 500px; width: 100%;">
  <TimezoneMap
    bind:timezone={selectedTimezone}

    // Theme options
    backgroundColor="#f0f0f0"
    landColor="#cccccc"
    foregroundColor="transparent"
    selectedColor="rgba(102, 102, 102, 0.4)"
    hoverColor="rgba(153, 153, 153, 0.4)"

    // Line options
    showLines={true}
    lineColor="#ffffff"
    lineWidth={0.5}

    // Custom overrides
    timezoneColors={customColors}
  />
</div>

<p>Selected: {selectedTimezone}</p>
```

## Props

| Prop | Type | Default | Description |
|------|------|---------|-------------|
| `timezone` | `string \| null` | `null` | Bindable property for the currently selected timezone (e.g. `'UTC-8'`, `'UTC+0'`, `'UTC+9'`) |
| `backgroundColor` | `string` | `'#f0f0f0'` | Color for the map container background |
| `landColor` | `string` | `'#dcdcdc'` | Color for the map landmass |
| `foregroundColor` | `string` | `'transparent'` | Default color for unselected timezone bands |
| `selectedColor` | `string` | `'rgba(102, 102, 102, 0.4)'` | Color for the currently selected timezone band |
| `hoverColor` | `string` | `'rgba(153, 153, 153, 0.4)'` | Color when hovering over a timezone band |
| `showLines` | `boolean` | `true` | Whether to show the timezone dividing lines |
| `lineColor` | `string` | `'#ffffff'` | Color of the dividing lines |
| `lineWidth` | `number` | `0.5` | Width of the dividing lines |
| `timezoneColors` | `Record<string, string>` | `{}` | Object mapping timezone IDs (like `'UTC-8'`) to specific CSS colors |
