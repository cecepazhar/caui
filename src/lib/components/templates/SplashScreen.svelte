<script lang="ts">
  /**
   * SplashScreen — kartu splash umum untuk semua aplikasi CA.
   *
   * Dipakai di dua cara:
   *  - `variant="card"` (bawaan): kartu bersudut bulat, ukuran tetap (maks 560×340).
   *    Cocok untuk jendela splash desktop yang transparan, atau overlay di atas
   *    aplikasi (Android / web).
   *  - `variant="fill"`: memenuhi wadahnya (misal di dalam Modal atau halaman).
   *
   * Progres bisa dikendalikan dari luar (`progress` + `step`), atau berjalan sendiri
   * selama `duration` ms lalu memanggil `oncomplete` (perilaku lama, tetap didukung).
   * Warna mengikuti token CAUI: `--ca-brand` dari `[data-theme="<app>"]`.
   */
  import { onMount, type Snippet } from 'svelte';

  interface Quote {
    text: string;
    author?: string;
  }

  interface Props {
    appName?: string;
    version?: string;
    tagline?: string;
    /** URL gambar logo. Kosong = tanda CA bawaan. */
    logoSrc?: string;
    /** Logo kustom (menggantikan logoSrc). */
    logo?: Snippet;
    /** 0–100. Bila diisi, progres dikendalikan dari luar. */
    progress?: number;
    /** Teks langkah saat ini, misal "Memuat katalog…". */
    step?: string;
    /** Label kecil di kiri atas. Kosong = disembunyikan. */
    status?: string;
    showProgress?: boolean;
    /** Progres otomatis bila `progress` tidak diisi (ms). 0 = maju pelan sampai 90%. */
    duration?: number;
    oncomplete?: () => void;
    /** Baris kredit, misal "oleh Cecep Azhar · Fathforce". */
    by?: string;
    /** Teks kecil di kanan bawah. */
    footer?: string;
    /** Kutipan acak (opsional). */
    quotes?: Quote[];
    variant?: 'card' | 'fill';
    class?: string;
  }

  let {
    appName = 'App',
    version = '',
    tagline = '',
    logoSrc = '',
    logo,
    progress,
    step = '',
    status = '',
    showProgress = true,
    duration = 2400,
    oncomplete,
    by = '',
    footer = '',
    quotes = [],
    variant = 'card',
    class: customClass = '',
  }: Props = $props();

  let auto = $state(0);
  let quote = $state<Quote | null>(null);
  const pct = $derived(Math.max(0, Math.min(100, progress ?? auto)));

  onMount(() => {
    if (quotes.length) quote = quotes[Math.floor(Math.random() * quotes.length)];
    if (progress !== undefined || !showProgress) return;
    const tick = 40;
    const timer = setInterval(() => {
      if (duration > 0) {
        auto += 100 / (duration / tick);
        if (auto >= 100) {
          auto = 100;
          clearInterval(timer);
          setTimeout(() => oncomplete?.(), 250);
        }
      } else if (auto < 90) {
        auto += Math.max(0.4, (90 - auto) * 0.04);
      }
    }, tick);
    return () => clearInterval(timer);
  });

  const shell = $derived(
    variant === 'card'
      ? 'w-full max-w-[560px] h-[340px] rounded-[20px] shadow-[0_24px_60px_-12px_rgba(0,0,0,0.55)]'
      : 'w-full h-full min-h-[340px] rounded-2xl'
  );
</script>

<div
  class="caui-splash relative flex flex-col overflow-hidden border border-[var(--ca-border)] bg-[var(--ca-surface)] text-[var(--ca-text-primary)] font-sans select-none {shell} {customClass}"
  role="status"
  aria-live="polite"
  aria-label={`${appName} ${step}`.trim()}
>
  <!-- Cahaya latar dari warna brand -->
  <div class="pointer-events-none absolute -top-24 -left-20 h-64 w-64 rounded-full bg-[var(--ca-brand)] opacity-[0.16] blur-3xl"></div>
  <div class="pointer-events-none absolute -bottom-28 -right-16 h-60 w-60 rounded-full bg-[var(--ca-brand)] opacity-[0.08] blur-3xl"></div>

  <!-- Atas: status + versi -->
  <div class="relative z-10 flex h-11 items-center justify-between px-5 pt-1">
    <div class="flex items-center gap-2 text-[11px] font-medium tracking-wide text-[var(--ca-text-muted)]">
      {#if status}
        <span class="h-1.5 w-1.5 rounded-full bg-[var(--ca-brand)] animate-pulse"></span>
        <span>{status}</span>
      {/if}
    </div>
    {#if version}
      <span class="rounded-md border border-[var(--ca-border)] bg-[var(--ca-surface-elevated)] px-2 py-0.5 font-mono text-[11px] text-[var(--ca-text-secondary)]">
        v{version.replace(/^v/, '')}
      </span>
    {/if}
  </div>

  <!-- Tengah: logo + nama -->
  <div class="relative z-10 flex flex-1 flex-col items-center justify-center gap-4 px-8 text-center">
    <div class="relative flex h-[76px] w-[76px] items-center justify-center">
      <span class="caui-splash-ring absolute inset-0 rounded-[24px] bg-[var(--ca-brand)]" aria-hidden="true"></span>
      {#if logo}
        {@render logo()}
      {:else if logoSrc}
        <img src={logoSrc} alt="" class="relative h-[76px] w-[76px] rounded-[22px] object-contain" />
      {:else}
        <div class="relative flex h-[76px] w-[76px] items-center justify-center rounded-[22px] border border-[var(--ca-border)] bg-[var(--ca-surface-elevated)]">
          <svg class="h-9 w-9 text-[var(--ca-brand)]" viewBox="0 0 32 32" fill="none" stroke="currentColor" aria-hidden="true">
            <path d="M6 10L16 4L26 10L26 22L16 28L6 22Z" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
            <path d="M11 13L16 10L21 13M16 10V22" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
        </div>
      {/if}
    </div>
    <div>
      <h1 class="text-[22px] font-semibold tracking-tight">{appName}</h1>
      {#if tagline}
        <p class="mt-0.5 text-xs text-[var(--ca-text-muted)]">{tagline}</p>
      {/if}
    </div>
    {#if quote}
      <p class="max-w-sm text-[11px] italic leading-relaxed text-[var(--ca-text-secondary)]">
        “{quote.text}”{#if quote.author}<span class="not-italic text-[var(--ca-brand)]"> — {quote.author}</span>{/if}
      </p>
    {/if}
  </div>

  <!-- Bawah: progres + kredit -->
  <div class="relative z-10 space-y-2 px-6 pb-4">
    {#if showProgress}
      <div class="mx-auto w-full max-w-[300px] space-y-1.5">
        <div class="h-1 w-full overflow-hidden rounded-full bg-[var(--ca-surface-subtle)]">
          <div
            class="h-full rounded-full bg-[var(--ca-brand)] transition-[width] duration-200 ease-out"
            style="width: {pct}%"
          ></div>
        </div>
        <div class="flex min-h-4 items-center justify-between text-[11px] text-[var(--ca-text-muted)]">
          <span class="truncate">{step}</span>
          <span class="font-mono tabular-nums">{Math.round(pct)}%</span>
        </div>
      </div>
    {/if}
    {#if by || footer}
      <div class="flex items-center justify-between pt-1 text-[10.5px] text-[var(--ca-text-muted)]">
        <span>{by}</span>
        <span>{footer}</span>
      </div>
    {/if}
  </div>
</div>

<style>
  .caui-splash-ring {
    animation: caui-splash-breathe 3.2s ease-in-out infinite;
  }
  @keyframes caui-splash-breathe {
    0%,
    100% {
      transform: scale(1);
      opacity: 0.32;
    }
    50% {
      transform: scale(1.28);
      opacity: 0.05;
    }
  }
  @media (prefers-reduced-motion: reduce) {
    .caui-splash-ring {
      animation: none;
      opacity: 0.15;
    }
  }
</style>
