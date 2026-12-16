import { render } from '@testing-library/svelte';
import { describe, it, expect } from 'vitest';
import PageContainer from './PageContainer.svelte';

describe('PageContainer', () => {
  it('paints its own canvas by default (backwards compatible)', () => {
    const { container } = render(PageContainer);
    const el = container.firstElementChild as HTMLElement;
    expect(el.className).toContain('bg-[var(--ca-canvas)]');
    expect(el.className).toContain('min-h-screen');
  });

  it('surface="none" paints no background and no forced height', () => {
    const { container } = render(PageContainer, { props: { surface: 'none' } });
    const el = container.firstElementChild as HTMLElement;
    expect(el.className).not.toContain('bg-[');
    expect(el.className).not.toContain('min-h-screen');
  });

  it('width limits and centres the content', () => {
    const { container } = render(PageContainer, { props: { surface: 'none', width: 'wide' } });
    const el = container.firstElementChild as HTMLElement;
    expect(el.className).toContain('max-w-7xl');
    expect(el.className).toContain('mx-auto');
  });
});
