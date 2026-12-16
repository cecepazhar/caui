<script lang="ts">
  import Icon, { type IconName } from './Icon.svelte';

  interface Props {
    /** Metric name, e.g. "Revenue". */
    label: string;
    /** Pre-formatted value, e.g. "Rp 12,4 jt" or "1.429". */
    value: string;
    icon?: IconName;
    /** Change versus the previous period, e.g. "+12,4%". */
    delta?: string;
    /** Colours the delta: up = success, down = danger, neutral = muted. */
    trend?: 'up' | 'down' | 'neutral';
    /** Small helper text under the value, e.g. "vs last month". */
    hint?: string;
    /** Makes the whole card a link. */
    href?: string;
    class?: string;
  }

  let {
    label,
    value,
    icon,
    delta,
    trend = 'neutral',
    hint,
    href,
    class: customClass = ''
  }: Props = $props();

  const TREND = {
    up: { cls: 'text-[var(--ca-success)]', icon: 'trending-up' },
    down: { cls: 'text-[var(--ca-danger)]', icon: 'trending-down' },
    neutral: { cls: 'text-[var(--ca-text-muted)]', icon: null }
  } as const;

  const t = $derived(TREND[trend]);
  const base =
    'block rounded-[var(--ca-radius-lg)] border border-[var(--ca-border)] bg-[var(--ca-surface)] p-5 transition-colors';
</script>

<svelte:element
  this={href ? 'a' : 'div'}
  {href}
  class="{base} {href ? 'hover:border-[var(--ca-border-hover)] focus-visible:outline-2 focus-visible:outline-[var(--ca-brand)]' : ''} {customClass}"
  data-trend={trend}
>
  <div class="flex items-start justify-between gap-3">
    <p class="text-xs font-medium text-[var(--ca-text-muted)]">{label}</p>
    {#if icon}
      <span
        class="inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-[var(--ca-radius-md)] bg-[var(--ca-brand)]/10 text-[var(--ca-brand)]"
        data-testid="stat-icon"
      >
        <Icon name={icon} size={18} />
      </span>
    {/if}
  </div>
  <p class="mt-1 text-2xl font-semibold tracking-tight text-[var(--ca-text-primary)] tabular-nums">{value}</p>
  {#if delta || hint}
    <p class="mt-2 flex items-center gap-1.5 text-xs">
      {#if delta}
        <span class="inline-flex items-center gap-1 font-medium {t.cls}" data-testid="stat-delta">
          {#if t.icon}<Icon name={t.icon} size={14} />{/if}
          {delta}
        </span>
      {/if}
      {#if hint}<span class="text-[var(--ca-text-muted)]">{hint}</span>{/if}
    </p>
  {/if}
</svelte:element>
