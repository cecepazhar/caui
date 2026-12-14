import { render, screen } from '@testing-library/svelte';
import { describe, it, expect, vi } from 'vitest';
import SplashScreen from './SplashScreen.svelte';

describe('SplashScreen', () => {
  it('bawaan netral: tanpa nama aplikasi tertentu', () => {
    render(SplashScreen, { props: { duration: 0 } });
    expect(screen.getByText('App')).toBeInTheDocument();
    expect(document.body.textContent).not.toMatch(/CATerm/);
  });

  it('menampilkan nama, tagline, versi, dan kredit', () => {
    render(SplashScreen, {
      props: { appName: 'CAForge', version: 'v0.1.0', tagline: 'Asset Forge', by: 'oleh Cecep Azhar', progress: 0 },
    });
    expect(screen.getByText('CAForge')).toBeInTheDocument();
    expect(screen.getByText('Asset Forge')).toBeInTheDocument();
    expect(screen.getByText('v0.1.0')).toBeInTheDocument();
    expect(screen.getByText('oleh Cecep Azhar')).toBeInTheDocument();
  });

  it('progres dari luar dipakai apa adanya (dibatasi 0-100)', () => {
    render(SplashScreen, { props: { progress: 140, step: 'Memuat katalog…' } });
    expect(screen.getByText('100%')).toBeInTheDocument();
    expect(screen.getByText('Memuat katalog…')).toBeInTheDocument();
  });

  it('mode otomatis memanggil oncomplete setelah duration', async () => {
    vi.useFakeTimers();
    const oncomplete = vi.fn();
    render(SplashScreen, { props: { duration: 400, oncomplete } });
    await vi.advanceTimersByTimeAsync(800);
    expect(oncomplete).toHaveBeenCalledOnce();
    vi.useRealTimers();
  });
});
