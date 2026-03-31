<script lang="ts">
  import TimezoneMap from './lib/components/TimezoneMap.svelte';

  let selectedTimezone: number | null = null;
  let showLines = true;
  let overrideColors = {
    [-8]: '#ffaa00', // Pacific Time
    [0]: '#00aaff',  // GMT
    [8]: '#ff00aa',  // China Standard Time
  };
</script>

<main>
  <h1>Monochrome Timezone Selector</h1>

  <div class="controls">
    <label>
      <input type="checkbox" bind:checked={showLines} />
      Show Dividing Lines
    </label>

    <div>
      Selected Timezone:
      {#if selectedTimezone !== null}
        <strong>UTC{selectedTimezone > 0 ? '+' : ''}{selectedTimezone}</strong>
      {:else}
        <em>None</em>
      {/if}
    </div>
  </div>

  <div class="map-container">
    <TimezoneMap
      bind:value={selectedTimezone}
      {showLines}
      {overrideColors}
      backgroundColor="#1a1a1a"
      foregroundColor="#666666"
      hoverColor="#aaaaaa"
      selectedColor="#ffffff"
      lineColor="#333333"
      lineWidth={1}
    />
  </div>
</main>

<style>
  main {
    max-width: 900px;
    margin: 0 auto;
    padding: 2rem;
    font-family: system-ui, -apple-system, sans-serif;
  }

  .controls {
    margin-bottom: 2rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #f5f5f5;
    padding: 1rem;
    border-radius: 8px;
    color: #333;
  }

  .map-container {
    border-radius: 8px;
    overflow: hidden;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  }

  h1 {
    color: white;
  }

  :global(body) {
    background-color: #222;
    color: #eee;
  }
</style>
