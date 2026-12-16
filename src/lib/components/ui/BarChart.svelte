<script module lang="ts">
  export interface BarDatum {
    label: string;
    value: number;
  }
</script>

<script lang="ts">
  interface Props {
    data: BarDatum[];
    /** Accessible name; also the caption of the screen-reader table. */
    label: string;
    /** Chart height in px. */
    height?: number;
    /** Formats values for tooltips and the screen-reader table. */
    format?: (value: number) => string;
    /** Index of the bar to emphasise (e.g. the current month). Defaults to the last bar. */
    highlight?: number;
    class?: string;
  }

  let {
    data,
    label,
    height = 180,
    format = (v: number) => String(v),
    highlight,
    class: customClass = ''
  }: Props = $props();

  const max = $derived(Math.max(1, ...data.map((d) => d.value)));
  const active = $derived(highlight ?? data.length - 1);
</script>

<figure class="w-full {customClass}">
  <div class="flex items-end gap-1.5 sm:gap-2" style="height: {height}px" role="img" aria-label={label}>
    {#each data as d, i (d.label)}
      <div class="group relative flex h-full flex-1 flex-col justify-end" title="{d.label}: {format(d.value)}">
        <div
          class="w-full rounded-t-[var(--ca-radius-sm)] transition-colors {i === active
            ? 'bg-[var(--ca-brand)] '
            : 'bg-[var(--ca-brand)]/25 group-hover:bg-[var(--ca-brand)]/45'}"
          style="height: {Math.max(2, (d.value / max) * 100)}%"
          data-testid="bar"
        ></div>
      </div>
    {/each}
  </div>
  <div class="mt-2 flex gap-1.5 sm:gap-2" aria-hidden="true">
    {#each data as d (d.label)}
      <span class="flex-1 truncate text-center text-[10px] text-[var(--ca-text-muted)]">{d.label}</span>
    {/each}
  </div>
  <table class="sr-only">
    <caption>{label}</caption>
    <tbody>
      {#each data as d (d.label)}
        <tr><th scope="row">{d.label}</th><td>{format(d.value)}</td></tr>
      {/each}
    </tbody>
  </table>
</figure>
