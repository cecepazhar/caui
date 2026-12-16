import { render, screen } from '@testing-library/svelte';
import { describe, it, expect } from 'vitest';
import BarChart from './BarChart.svelte';

const data = [
  { label: 'Jan', value: 50 },
  { label: 'Feb', value: 100 },
  { label: 'Mar', value: 25 }
];

describe('BarChart', () => {
  it('draws one bar per datum, scaled to the largest value', () => {
    render(BarChart, { props: { data, label: 'Revenue' } });
    const bars = screen.getAllByTestId('bar');
    expect(bars).toHaveLength(3);
    expect(bars[0].style.height).toBe('50%');
    expect(bars[1].style.height).toBe('100%');
    expect(bars[2].style.height).toBe('25%');
  });

  it('exposes the values to screen readers in a table', () => {
    render(BarChart, { props: { data, label: 'Revenue', format: (v: number) => `USD ${v}` } });
    expect(screen.getByRole('img', { name: 'Revenue' })).toBeInTheDocument();
    expect(screen.getByRole('rowheader', { name: 'Feb' })).toBeInTheDocument();
    expect(screen.getByText('USD 100')).toBeInTheDocument();
  });

  it('highlights the last bar by default and a chosen bar on request', () => {
    const { unmount } = render(BarChart, { props: { data, label: 'R' } });
    expect(screen.getAllByTestId('bar')[2].className).toContain('bg-[var(--ca-brand)] ');
    unmount();
    render(BarChart, { props: { data, label: 'R', highlight: 0 } });
    expect(screen.getAllByTestId('bar')[0].className).toContain('bg-[var(--ca-brand)] ');
    expect(screen.getAllByTestId('bar')[2].className).toContain('/25');
  });

  it('does not divide by zero when every value is zero', () => {
    render(BarChart, { props: { data: [{ label: 'A', value: 0 }], label: 'Z' } });
    expect(screen.getByTestId('bar').style.height).toBe('2%');
  });
});
