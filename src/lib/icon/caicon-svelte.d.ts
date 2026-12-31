// Deklarasi tipe minimal untuk paket @caicon/svelte (paket publik belum mengirim .d.ts).
// Aditif: hanya menutup impor dari CAUI, tidak mengubah paket caicon.
declare module '@caicon/svelte/garis' {
	import type { Component } from 'svelte';

	const icons: Record<string, Component<Record<string, unknown>>>;
	export default icons;
}

declare module '@caicon/svelte' {
	import type { Component } from 'svelte';

	const icons: Record<string, Component<Record<string, unknown>>>;
	export default icons;
}
