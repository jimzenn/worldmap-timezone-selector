<script lang="ts">
  import { TimezoneMap } from '$lib/index.js';

  let selectedTimezone = $state('UTC+0');
  let customColors = {
    'UTC-5': 'rgba(255, 0, 0, 0.2)',
    'UTC+9': 'rgba(0, 255, 0, 0.2)'
  };
</script>

<main>
  <h1>Svelte 5 Timezone Map Selector</h1>

  <div class="info">
    <p>Selected Timezone: <strong>{selectedTimezone || 'None'}</strong></p>
  </div>

  <div class="map-wrapper">
    <TimezoneMap
      bind:timezone={selectedTimezone}
      backgroundColor="#eef"
      landColor="#cccccc"
      foregroundColor="transparent"
      selectedColor="rgba(0, 123, 255, 0.4)"
      hoverColor="rgba(160, 207, 255, 0.4)"
      showLines={true}
      lineColor="#ffffff"
      lineWidth={0.5}
      timezoneColors={customColors}
    />
  </div>
</main>

<style>
  main {
    max-width: 1000px;
    margin: 0 auto;
    padding: 20px;
    font-family: sans-serif;
  }

  .map-wrapper {
    width: 100%;
    height: 600px;
    border: 1px solid #ccc;
    border-radius: 8px;
    overflow: hidden;
  }
</style>
