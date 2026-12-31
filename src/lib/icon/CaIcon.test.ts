import { render } from '@testing-library/svelte';
import { describe, it, expect } from 'vitest';
import CaIcon from './CaIcon.svelte';

describe('CaIcon (CAIcon bridge)', () => {
	it('renders a CAIcon svg for a kebab-case name', () => {
		const { container } = render(CaIcon, { props: { name: 'arrow-down' } });
		const svg = container.querySelector('svg');
		expect(svg).toBeTruthy();
		expect(svg?.getAttribute('data-icon')).toBe('arrow-down');
	});

	it('renders a newly generated CAIcon (ikon baru dari 2050 master)', () => {
		const { container } = render(CaIcon, { props: { name: 'access-badge-check' } });
		const svg = container.querySelector('svg');
		expect(svg).toBeTruthy();
		expect(svg?.getAttribute('data-icon')).toBe('access-badge-check');
	});

	it('renders names with digits', () => {
		const { container } = render(CaIcon, { props: { name: 'grid-2' } });
		expect(container.querySelector('svg')?.getAttribute('data-icon')).toBe('grid-2');
	});

	it('uses default size and CAUI token color', () => {
		const { container } = render(CaIcon, { props: { name: 'check' } });
		const svg = container.querySelector('svg')!;
		expect(svg.getAttribute('width')).toBe('20');
		expect(svg.getAttribute('height')).toBe('20');
		expect(svg.getAttribute('stroke')).toBe('var(--ca-text-primary)');
		expect(svg.getAttribute('aria-hidden')).toBe('true');
	});

	it('forwards size, color, weight, strokeWidth and class', () => {
		const { container } = render(CaIcon, {
			props: {
				name: 'check',
				size: 32,
				color: 'var(--ca-brand)',
				weight: 'bold',
				strokeWidth: 3,
				class: 'my-icon'
			}
		});
		const svg = container.querySelector('svg')!;
		expect(svg.getAttribute('width')).toBe('32');
		expect(svg.getAttribute('stroke')).toBe('var(--ca-brand)');
		expect(svg.getAttribute('stroke-width')).toBe('3');
		expect(svg.getAttribute('class')).toContain('my-icon');
	});

	it('exposes label as accessible name', () => {
		const { container } = render(CaIcon, { props: { name: 'check', label: 'Centang' } });
		const svg = container.querySelector('svg')!;
		expect(svg.getAttribute('role')).toBe('img');
		expect(svg.getAttribute('aria-label')).toBe('Centang');
		expect(container.querySelector('title')?.textContent).toBe('Centang');
	});

	it('renders nothing for an unknown name', () => {
		const { container } = render(CaIcon, { props: { name: 'tidak-ada-ikon-ini' } });
		expect(container.querySelector('svg')).toBeNull();
	});
});
