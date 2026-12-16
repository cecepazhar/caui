import { render, screen } from '@testing-library/svelte';
import { describe, it, expect } from 'vitest';
import StatCard from './StatCard.svelte';

describe('StatCard', () => {
  it('renders label and value', () => {
    render(StatCard, { props: { label: 'Revenue', value: '1.429' } });
    expect(screen.getByText('Revenue')).toBeInTheDocument();
    expect(screen.getByText('1.429')).toBeInTheDocument();
  });

  it('renders the requested icon, not a placeholder glyph', () => {
    const { container } = render(StatCard, { props: { label: 'L', value: '1', icon: 'users' } });
    expect(screen.getByTestId('stat-icon').querySelector('svg')).not.toBeNull();
    expect(container.textContent).not.toContain('★');
  });

  it('renders no icon slot when no icon is given', () => {
    render(StatCard, { props: { label: 'L', value: '1' } });
    expect(screen.queryByTestId('stat-icon')).toBeNull();
  });

  it.each([
    ['up', 'var(--ca-success)'],
    ['down', 'var(--ca-danger)'],
    ['neutral', 'var(--ca-text-muted)']
  ] as const)('colours a %s delta with %s', (trend, token) => {
    render(StatCard, { props: { label: 'L', value: '1', delta: '+3', trend } });
    expect(screen.getByTestId('stat-delta').className).toContain(token);
  });

  it('becomes a link when href is set', () => {
    render(StatCard, { props: { label: 'Orders', value: '7', href: '/orders' } });
    expect(screen.getByRole('link')).toHaveAttribute('href', '/orders');
  });

  it('is not a link without href', () => {
    render(StatCard, { props: { label: 'Orders', value: '7' } });
    expect(screen.queryByRole('link')).toBeNull();
  });
});
