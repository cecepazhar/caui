<script module lang="ts">
  export type CaIconWeight = 'thin' | 'light' | 'regular' | 'bold' | 'solid' | 'duotone' | 'sharp';

  export interface CaIconProps {
    /** Nama ikon CAIcon (kebab-case), mis. "arrow-down" / "access-badge-check". */
    name: string;
    /** Ukuran sisi dalam px. Default 20. */
    size?: number | string;
    /** Warna stroke/fill. Default memakai token CAUI --ca-text-primary. */
    color?: string;
    /** Berat goresan CAIcon. Default 'regular'. */
    weight?: CaIconWeight;
    /** Override tebal goresan (px). */
    strokeWidth?: number;
    /** Bila diisi, ikon jadi role="img" dengan <title> (aksesibilitas). */
    label?: string;
    class?: string;
  }
</script>

<script lang="ts">
  // Jembatan aditif CAUI -> CAIcon. Sumber komponen: paket publik @caicon/svelte (tema garis).
  // Tidak mengubah Icon.svelte (lucide) — dua-duanya hidup berdampingan.
  import * as Garis from '@caicon/svelte/garis';

  let {
    name,
    size = 20,
    color = 'var(--ca-text-primary)',
    weight = 'regular',
    strokeWidth,
    label,
    class: className = '',
    ...rest
  }: CaIconProps = $props();

  type AnyIcon = import('svelte').Component<Record<string, unknown>>;

  // Peta nama kebab-case -> komponen PascalCase yang diekspor @caicon/svelte/garis
  // (generator caicon: arrow-down -> ArrowDown, grid-2 -> Grid2).
  const MAP = Garis as unknown as Record<string, AnyIcon>;

  function toPascal(value: string): string {
    return value
      .split('-')
      .filter(Boolean)
      .map((part) => part[0].toUpperCase() + part.slice(1))
      .join('');
  }

  const Component = $derived(MAP[toPascal(name ?? '')]);
</script>

{#if Component}
  <Component
    {size}
    {color}
    {weight}
    {strokeWidth}
    {label}
    class="shrink-0 inline-block {className}"
    {...rest}
  />
{/if}
