<script lang="ts">
  import type { Snippet } from 'svelte';

  interface Props {
    children?: Snippet;
    class?: string;
    /**
     * `canvas` (default) paints its own full-height canvas: use it when the page is the whole window.
     * `none` paints nothing: use it inside an app shell that already owns the background, so a page
     * never shows as a darker block inside the shell.
     */
    surface?: 'canvas' | 'none';
    /** Content width. `full` keeps the old behaviour (no limit). */
    width?: 'full' | 'wide' | 'normal' | 'narrow';
  }

  let { children, class: customClass = '', surface = 'canvas', width = 'full' }: Props = $props();

  const SURFACE = {
    canvas: 'min-h-screen bg-[var(--ca-canvas)]',
    none: ''
  } as const;

  const WIDTH = {
    full: '',
    wide: 'w-full max-w-7xl mx-auto',
    normal: 'w-full max-w-5xl mx-auto',
    narrow: 'w-full max-w-3xl mx-auto'
  } as const;
</script>

<div role="main" class="{SURFACE[surface]} {WIDTH[width]} {customClass}">
  {@render children?.()}
</div>
