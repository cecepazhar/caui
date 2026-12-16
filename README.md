# CAUI — CA Design System

```text
 ╔═══════════════════════════════════════════════════════════════════════╗
 ║  ____ ____  ____ ____      CAUI v1.0 — Svelte 5 Design System         ║
 ║  \  //   /  \  //   /      Architected & Engineered by:               ║
 ║   \/___/     \/___/        Cecep Saeful Azhar Hidayat, ST             ║
 ║                            Fathforce Ecosystem · www.cecepazhar.com   ║
 ╚═══════════════════════════════════════════════════════════════════════╝
```

[![Author](https://img.shields.io/badge/Author-Cecep%20Saeful%20Azhar%20Hidayat%2C%20ST-white?style=flat-square)](https://www.cecepazhar.com)
[![Ecosystem](https://img.shields.io/badge/Ecosystem-Fathforce-blue?style=flat-square)](https://fathforce.com)
[![Package](https://img.shields.io/badge/Package-%40cecepazhar%2Fcaui-rose?style=flat-square)](https://github.com/cecepazhar/caui)
[![WhatsApp](https://img.shields.io/badge/WhatsApp-0852--2069--6117-emerald?style=flat-square)](https://wa.me/6285220696117)
[![Svelte 5](https://img.shields.io/badge/Svelte-5%20Runes-orange?style=flat-square)](https://svelte.dev)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

---

## 🌟 Overview
**`@cecepazhar/caui`** adalah design system resmi, pustaka komponen Svelte 5 modern, dan token desain monoline wireframe tech-brutalist yang menjadi fondasi seluruh 17 aplikasi di ekosistem **CA Family** (*CATerm, CAMark, CAStudio, CACash, CATama, FathStore, dll*).

## 🚀 Instalasi & Cara Pakai

Di proyek Anda, pasang paket `@cecepazhar/caui`:

```bash
# versi terkunci lewat tag git (disarankan untuk produk)
pnpm add github:cecepazhar/caui#v1.4.0
# atau, saat mengembangkan caui bersamaan, tautan lokal
pnpm add file:../../caui
```

### Gaya (wajib, satu kali di CSS utama aplikasi)
Komponen CAUI memakai kelas Tailwind 4. Import `caui.css` setelah Tailwind:

```css
@import "tailwindcss";
@import "@cecepazhar/caui/caui.css";
```

`caui.css` berisi token `--ca-*`, animasi, varian `dark:` berbasis kelas `.dark`, dan
`@source` yang menyuruh Tailwind aplikasi memindai komponen CAUI. Tanpa baris ini,
kelas di dalam komponen tidak ikut terbangun karena paketnya berada di `node_modules`.
Aplikasi tanpa Tailwind cukup memakai `@cecepazhar/caui/tokens.css`.

Warna brand mengikuti aplikasi: pasang `data-theme="<id>"` di `<html>`
(lihat `CA_APPS_THEMES`, misal `caforge`, `cacash`, `caterm`).

Aplikasi di luar keluarga CA (misalnya produk dari CAFramework) memakai aksen generik:
`data-accent="<warna>"` di `<html>` (lihat `CA_ACCENTS`: `indigo`, `sky`, `emerald`, …).
Jika keduanya dipasang, `data-theme` yang menang.

### Halaman di dalam shell aplikasi
`PageContainer` bawaan melukis kanvasnya sendiri. Di dalam shell yang sudah punya latar,
pakai `surface="none"` agar halaman tidak tampil sebagai blok gelap terpisah:
```svelte
<PageContainer surface="none" width="wide">…</PageContainer>
```

### Kartu metrik
```svelte
<StatCard label="Pendapatan" value="Rp 12,4 jt" icon="chart" delta="+12,4%" trend="up" hint="vs bulan lalu" />
```

### Grafik batang
```svelte
<BarChart label="Pendapatan per bulan" data={[{ label: 'Jan', value: 18 }, { label: 'Feb', value: 22 }]}
  format={(v) => `${v} jt`} />
```
Batang terakhir disorot dengan `--ca-brand` (ubah lewat `highlight`). Tabel tersembunyi untuk pembaca layar ikut dirender.

### Splash screen
```svelte
<SplashScreen appName="CAForge" version="0.1.0" tagline="Game & App Asset Forge"
  progress={pct} step="Memuat katalog…" by="oleh Cecep Azhar · Fathforce" />
```
`variant="card"` (bawaan) = kartu bulat maks 560×340, untuk jendela splash atau overlay;
`variant="fill"` = memenuhi wadah. Tanpa `progress`, ia berjalan sendiri selama `duration`.

### Ikon aplikasi CA (seragam, tanpa watermark)
Setiap `src/lib/assets/<slug>/icon*.svg` berisi **satu glyph aplikasi** di atas latar/glow miliknya.
Watermark/crest author **tidak** disisipkan di ikon aplikasi mana pun — ini berlaku seragam untuk
seluruh slug (termasuk `caterm`, `camark`, `catable`, `catama`, `cacalm`, `caforge`). Brandmark
author hanya dipakai sebagai chrome website, bukan sebagai ikon aplikasi atau logo sidebar/splash.
Untuk CAForge, glyph finalnya adalah **percikan forge** emas `#d8b26a` (kandidat D).

Regenerasi seluruh ikon (4 varian + PNG + ICO untuk semua slug):

```bash
cd /home/cecep/Products/caui
CAUI_ASSETS_DIR=$PWD/src/lib/assets python3 scripts/generate_assets.py
```

### Import Komponen:
```svelte
<script lang="ts">
  import { 
    Button, 
    Badge, 
    Card, 
    Input, 
    Table, 
    Modal, 
    Alert,
    Logo 
  } from '@cecepazhar/caui';
</script>

<Logo size={36} mode="brand" />
<Button variant="primary">Deploy Service</Button>
<Badge variant="success">ONLINE</Badge>
```

---

## 🏛️ Profil & Atribusi Author
* **Architect & Engineer:** Cecep Saeful Azhar Hidayat, ST
* **Website:** [www.cecepazhar.com](https://www.cecepazhar.com)
* **Email:** [hi@cecepazhar.com](mailto:hi@cecepazhar.com)
* **WhatsApp:** [+62 852-2069-6117](https://wa.me/6285220696117)
* **GitHub:** [cecepazhar](https://github.com/cecepazhar)
* **Organisasi:** [Fathforce](https://fathforce.com)
