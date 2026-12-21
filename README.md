<div align="center">

<img src="assets/hero.webp" alt="Is There Anybody Out There? Theme for Omarchy 4.6+ Hero Banner" width="100%" />

# Is There Anybody Out There? for Omarchy

**A Pink Floyd *The Wall* & *Dark Side of the Moon* dark desktop theme featuring 27 custom-framed plates, vibrant 6-stop prism spectrum borders, and the custom `PrismWall` cursor pack for Omarchy 4.6+, Arch Linux & Hyprland**

[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-00b8e6?style=for-the-badge&labelColor=111216)](https://omarchy.org/)
[![Mode: Dark](https://img.shields.io/badge/Mode-Dark-f5f6fa?style=for-the-badge&labelColor=111216)](#color-palette--prism-contrast-matrix)
[![Hyprland](https://img.shields.io/badge/Hyprland-6--Stop%20Prism%2045%C2%B0-d938c7?style=for-the-badge&labelColor=111216)](https://hyprland.org/)
[![Cursors](https://img.shields.io/badge/Cursors-PrismWall-38d97c?style=for-the-badge&labelColor=111216)](#custom-cursor-pack--prismwall)
[![License: MIT](https://img.shields.io/badge/License-MIT-f0a830?style=for-the-badge&labelColor=111216)](LICENSE)
[![More Themes](https://img.shields.io/badge/Techaeris-Omarchy%20Themes-6e56ff?style=for-the-badge&labelColor=111216)](https://techaeris.com/omarchy-themes-github/)

<br />

### Quick One-Line Install (Omarchy 4.6+)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-is-there-anybody-out-there
```

</div>

---

## Overview

**Is There Anybody Out There?** (`is-there-anybody-out-there`) unites the stark white-brick geometry of ***The Wall*** with the vibrant refracted spectrum of ***The Dark Side of the Moon*** for **Omarchy 4.6+**. Anchored on **Deep Charcoal** (`#111216`), **Dark Side Void** (`#090a0d`), and **Heavy Slate Gray** (`#1d2029`) surfaces with **Off-White Wall Brick** (`#e2e4ec`) and **Bright Chalk White** (`#f5f6fa`) typography, the palette pairs **Deep Indigo Shadow** (`#2c2740`) selection highlights with a full 6-stop **Prism Spectrum** (Red, Amber, Green, Cyan, Blue/Indigo, Pink/Purple)—validated via `omarchy agent look theme` (`problems: none`).

> **27 Curated Plates & License Exclusion:** Every wallpaper in [`backgrounds/`](backgrounds/) frames curated Pink Floyd artwork at native `2880x1800` (16:10) WebP (`-quality 82`, stripped metadata) with strict aspect-ratio containment (zero cropping or stretching), alternating jagged white *The Wall* brick corners & *Dark Side* prism rainbow beams, symmetric gallery flanks for compact/portrait plates, clean plate titling, and a subtle `BUILT BY TECHAERIS` watermark. **The MIT License in [`LICENSE`](LICENSE) covers all theme configs, scripts, CSS, QML, cursor builders/packs, and framing overlays, and does NOT apply to the curated source artwork/wallpapers** (see [`CREDITS.md`](CREDITS.md)).

Built natively on Omarchy 4.6's `colors.toml` template engine—shipping **zero `.lua` or terminal config overrides**—so both `omarchy-theme-install` and `./install.sh` apply cleanly without dropped files.

### What Is Themed

- **Omarchy 4.6 Native Palette ([`colors.toml`](colors.toml)):** Drives Hyprland `45deg` 6-stop prism rainbow active window borders (`#e040fb` → `#6e56ff` → `#00d2ff` → `#38d97c` → `#ffb830` → `#ff3b5c`), Heavy Slate inactive borders (`#1d2029`), **Foot**, **Ghostty**, **Alacritty**, **Kitty**, **Neovim**, **Helix**, **VS Code**, **Qt**, **Obsidian**, **fcitx5**, and RGB keyboard lighting directly via Omarchy's template engine.
- **Omarchy 4.6 Shell & Waybar ([`shell.toml`](shell.toml), [`waybar.css`](waybar.css)):** Skins the bar, launcher, Omarchy menu, notifications, OSD, polkit prompts, background picker, and lockscreen with Deep Charcoal, Dark Side Void, Deep Indigo Shadow selection (`#2c2740`), and Prism Cyan / Pink accents.
- **System Monitors, Browsers & Icons ([`btop.theme`](btop.theme), [`chromium.theme`](chromium.theme), [`icons.theme`](icons.theme)):** Full prism spectrum telemetry graphs for `btop`, matching Chromium/Helium chrome (`17,18,22`), and `Yaru-blue` icon tinting.
- **GTK 3 & GTK 4 ([`gtk.css`](gtk.css) + [`hooks/60-gtk-css-sync`](hooks/60-gtk-css-sync)):** Cohesive `#111216` views, `#090a0d` sidebars & headerbars, `#2c2740` selection highlights, and vibrant Prism accents across GTK 3 & GTK 4 apps.
- **File Managers (Strata & Flea):** Live Omarchy sync plus a standalone [`strata.toml`](strata.toml) custom palette for Strata's theme library.
- **27 Framed `2880x1800` WebP Wallpapers ([`backgrounds/`](backgrounds/)):** All 27 curated plates preserved with strict aspect containment (23 landscape, 3 flanked compact/square, 1 ultrawide panoramic), alternating white-wall brick & prism-beam corners, cleanly regenerable via [`scripts/adapt-wallpapers.sh`](scripts/adapt-wallpapers.sh).
- **Custom Cursor Pack ([`cursors/PrismWall/`](cursors/PrismWall/)):** Dual multi-size XCursor (`24`, `32`, `48` px, 94 entries & symlinks) + native SVG Hyprcursor (`24` `.hlc` archives) featuring a Deep Charcoal / White-Wall Edge / Magenta-to-Cyan Prism Delta pointer and an **8-frame rotating 6-stop prism-spectrum ring spinner**, backed by pre-flight visibility verification and safe `Adwaita` fallback in [`install.sh`](install.sh).
- **2 Lockscreen Explorer QML Presets ([`lock-designs/PrismCenter.qml`](lock-designs/PrismCenter.qml) & [`lock-designs/WallCorner.qml`](lock-designs/WallCorner.qml)):** Centered clean clock framed by a thin multi-stop prism ring (`PrismCenter.qml`) and asymmetric bottom-left HUD with subtle white-wall brick & prism corner accents (`WallCorner.qml`).
- **Fastfetch Telemetry Layout ([`fastfetch/`](fastfetch/)):** Minimalist prism triangle & refracted rainbow beam ASCII art ([`fastfetch/prism-wall.txt`](fastfetch/prism-wall.txt)) paired with vibrant prism-accented system telemetry ([`fastfetch/config.jsonc`](fastfetch/config.jsonc)).
- **Custom ASCII Screensaver ([`screensaver/anybody-out-there.txt`](screensaver/anybody-out-there.txt)):** Zero-wrap `68×20` UTF-8 block-art prism-and-beam emblem with tracked-out `IS THERE ANYBODY OUT THERE?` wordmark for `omarchy-screensaver` / `tte`.
- **Self-Contained Discord / Vencord Theme ([`vencord.theme.css`](vencord.theme.css)):** Deep charcoal & heavy-slate surfaces with vibrant prism accents for Vencord, Vesktop, and BetterDiscord (zero external `@import` dependencies).

---

## Desktop Showcase

<div align="center">
  <img src="preview.png" alt="Is There Anybody Out There? Desktop Showcase" width="100%" />
  <br />
  <em>Omarchy 4.6 desktop featuring Hero Plate 01 (<code>01-stardust-prism-monolith.webp</code>), 45° 6-stop prism rainbow active window border, themed shell bar, Prism &amp; Wall Fastfetch telemetry, and ANSI palette swatches</em>
</div>

---

## Color Palette — Prism Contrast Matrix

All foreground and semantic accent colors are validated against **Deep Charcoal** (`#111216`) via `omarchy agent look theme` (`problems: none`). Body typography achieves **14.74:1 / 17.33:1 (WCAG AAA)**.

| Role | Name | Hex | Contrast on `#111216` |
| :--- | :--- | :---: | :---: |
| Background (`color0`) | Deep Charcoal | `#111216` | — |
| Dark / Secondary Surface | Dark Side Void | `#090a0d` | — |
| Raised Surface (`color8`) | Heavy Slate Gray | `#1d2029` | — |
| Selection Background | Deep Indigo Shadow | `#2c2740` | `13.22:1` (`#f5f6fa` on sel) |
| Foreground (`color7`) | Off-White Wall Brick | `#e2e4ec` | `14.74:1` (AAA) |
| Bright Foreground (`color15`) | Bright Chalk White | `#f5f6fa` | `17.33:1` (AAA) |
| Muted / Dark Foreground | Mortar Gray | `#7d8291` | `4.88:1` (AA) |
| Red / Coral (`color1` / `color9`) | Prism Red | `#e63956` / `#ff5c77` | `4.53:1` / `6.28:1` (AA) |
| Green (`color2` / `color10`) | Prism Green | `#2ec474` / `#4ce090` | `8.26:1` / `11.03:1` (AAA) |
| Yellow / Amber (`color3` / `color11`) | Prism Amber | `#f0a830` / `#ffc252` | `9.22:1` / `11.67:1` (AAA) |
| Blue (`color4` / `color12`) | Prism Blue | `#2b95ff` / `#5cb0ff` | `6.10:1` (AA) / `8.12:1` (AAA) |
| Magenta / Pink (`color5` / `color13`) | Prism Pink / Purple | `#d938c7` / `#f062e0` | `4.76:1` / `6.71:1` (AA) |
| Cyan (`color6` / `color14`) | Prism Cyan *(Primary Accent)* | `#00b8e6` / `#3ad4ff` | `8.02:1` / `10.73:1` (AAA) |
| Hyprland Active Border | 6-Stop Prism Rainbow (`45deg`) | `#e040fb` → `#6e56ff` → `#00d2ff` → `#38d97c` → `#ffb830` → `#ff3b5c` | — |

---

## 27-Plate Archive Gallery (`2880x1800` WebP)

All **27 curated plates** are preserved with strict aspect containment (zero cropping or stretching) inside [`backgrounds/`](backgrounds/)—highlighting **landscape**, **flanked compact/portrait** (`Plates 09, 13, 17`), and **ultrawide panoramic** (`Plate 26`) layouts with alternating *The Wall* brick & prism-beam corner frames. Click any thumbnail to view the full `2880x1800` WebP master.

<div align="center">

#### Hero Plate `01 / 27` — *Stardust Prism Monolith* (*Refracted Cosmos • TL Bricks / BR Prism*)

[![Plate 01 Stardust Prism Monolith](assets/preview-01-stardust-prism-monolith.webp)](backgrounds/01-stardust-prism-monolith.webp)

</div>

| `PLATE 02 / 27`<br/>*Another Brick in the Wall* | `PLATE 03 / 27`<br/>*Dark Side Refraction* | `PLATE 04 / 27`<br/>*Comfortably Numb* |
| :---: | :---: | :---: |
| [![Plate 02](assets/preview-02-the-wall-white-bricks.webp)](backgrounds/02-the-wall-white-bricks.webp) | [![Plate 03](assets/preview-03-dark-side-prism-refraction.webp)](backgrounds/03-dark-side-prism-refraction.webp) | [![Plate 04](assets/preview-04-comfortably-numb-scream.webp)](backgrounds/04-comfortably-numb-scream.webp) |

| `PLATE 05 / 27`<br/>*Wish You Were Here* | `PLATE 06 / 27`<br/>*Battersea Power Station* | `PLATE 07 / 27`<br/>*Voyage to the Prism* |
| :---: | :---: | :---: |
| [![Plate 05](assets/preview-05-wish-you-were-here.webp)](backgrounds/05-wish-you-were-here.webp) | [![Plate 06](assets/preview-06-animals-battersea-station.webp)](backgrounds/06-animals-battersea-station.webp) | [![Plate 07](assets/preview-07-endless-river-prism.webp)](backgrounds/07-endless-river-prism.webp) |

| `PLATE 08 / 27`<br/>*The Marching Hammers* | `PLATE 09 / 27` *(Flanked • Pulse)*<br/>*P·U·L·S·E Cosmic Eye* | `PLATE 10 / 27`<br/>*Eclipse of Twin Moons* |
| :---: | :---: | :---: |
| [![Plate 08](assets/preview-08-marching-hammers.webp)](backgrounds/08-marching-hammers.webp) | [![Plate 09](assets/preview-09-pulse-cosmic-eye.webp)](backgrounds/09-pulse-cosmic-eye.webp) | [![Plate 10](assets/preview-10-eclipse-twin-moons.webp)](backgrounds/10-eclipse-twin-moons.webp) |

| `PLATE 11 / 27`<br/>*Shine On You Crazy Diamond* | `PLATE 12 / 27`<br/>*The Schoolmaster* | `PLATE 13 / 27` *(Flanked • Wall)*<br/>*Is There Anybody Out There?* |
| :---: | :---: | :---: |
| [![Plate 11](assets/preview-11-shine-on-crazy-diamond.webp)](backgrounds/11-shine-on-crazy-diamond.webp) | [![Plate 12](assets/preview-12-the-schoolmaster.webp)](backgrounds/12-the-schoolmaster.webp) | [![Plate 13](assets/preview-13-the-screaming-wall.webp)](backgrounds/13-the-screaming-wall.webp) |

| `PLATE 14 / 27`<br/>*Welcome to the Machine* | `PLATE 15 / 27`<br/>*Echoes at Pompeii* | `PLATE 16 / 27`<br/>*The Anthology Panels* |
| :---: | :---: | :---: |
| [![Plate 14](assets/preview-14-welcome-to-the-machine.webp)](backgrounds/14-welcome-to-the-machine.webp) | [![Plate 15](assets/preview-15-live-at-pompeii-gong.webp)](backgrounds/15-live-at-pompeii-gong.webp) | [![Plate 16](assets/preview-16-discography-triptych.webp)](backgrounds/16-discography-triptych.webp) |

| `PLATE 17 / 27` *(Flanked • Prism)*<br/>*Spectrum in Bloom* | `PLATE 18 / 27`<br/>*Spectrum Horizon* | `PLATE 19 / 27`<br/>*Delicate Sound of Thunder* |
| :---: | :---: | :---: |
| [![Plate 17](assets/preview-17-psychedelic-spectrum-bloom.webp)](backgrounds/17-psychedelic-spectrum-bloom.webp) | [![Plate 18](assets/preview-18-wish-you-were-here-spectrum.webp)](backgrounds/18-wish-you-were-here-spectrum.webp) | [![Plate 19](assets/preview-19-delicate-sound-of-thunder.webp)](backgrounds/19-delicate-sound-of-thunder.webp) |

| `PLATE 20 / 27`<br/>*Etched Monolith Prism* | `PLATE 21 / 27`<br/>*Hay's Mews, London* | `PLATE 22 / 27`<br/>*The Endless River* |
| :---: | :---: | :---: |
| [![Plate 20](assets/preview-20-etched-dark-side-prism.webp)](backgrounds/20-etched-dark-side-prism.webp) | [![Plate 21](assets/preview-21-hays-mews-london.webp)](backgrounds/21-hays-mews-london.webp) | [![Plate 22](assets/preview-22-endless-river-clouds.webp)](backgrounds/22-endless-river-clouds.webp) |

| `PLATE 23 / 27`<br/>*Surreal Odyssey* | `PLATE 24 / 27`<br/>*The Quartet in Light* | `PLATE 25 / 27`<br/>*Nebula Prism* |
| :---: | :---: | :---: |
| [![Plate 23](assets/preview-23-surreal-odyssey-collage.webp)](backgrounds/23-surreal-odyssey-collage.webp) | [![Plate 24](assets/preview-24-painted-quartet.webp)](backgrounds/24-painted-quartet.webp) | [![Plate 25](assets/preview-25-nebula-prism-splatter.webp)](backgrounds/25-nebula-prism-splatter.webp) |

<div align="center">

| `PLATE 26 / 27` *(Panoramic)*<br/>*Panoramic Echoes* | `PLATE 27 / 27`<br/>*The Great Gig in the Sky* |
| :---: | :---: |
| [![Plate 26](assets/preview-26-panoramic-legends.webp)](backgrounds/26-panoramic-legends.webp) | [![Plate 27](assets/preview-27-great-gig-in-the-sky.webp)](backgrounds/27-great-gig-in-the-sky.webp) |

</div>

See [`CREDITS.md`](CREDITS.md) for the complete 27-plate index and artwork attribution details.

---

## Custom Cursor Pack — `PrismWall`

<div align="center">
  <img src="assets/cursor-preview.webp" alt="PrismWall Custom Cursor Pack Preview" width="100%" />
</div>

The bundled **`PrismWall`** cursor pack ships both **multi-size XCursor** (`24`, `32`, `48` px, 94 entries & symlinks including `default`, `left_ptr`, `pointer`, `text`, `wait`, `progress`, `arrow`, `crosshair`, `help`, `move`, `not-allowed`, `grab`, `grabbing`, `hand1`, `hand2`, `col-resize`, `row-resize`) and **native SVG Hyprcursor** (`24` `.hlc` archives) with validated `index.theme` and `manifest.hl` metadata (`755` directories, `644` files):

- **Pointer (`default` / `left_ptr`):** Clean geometric prism/delta pointer with Deep Charcoal fill (`#111216`), crisp White-Wall edge (`#e8e8ee`), and subtle magenta-to-cyan inner prism refraction (`#e040fb` → `#00d2ff`).
- **Animated Wait Spinner (`wait` / `progress`):** 8-frame rotating 6-segment prism-spectrum ring cycling through Prism Red (`#ff3b5c`), Amber (`#ffb830`), Green (`#38d97c`), Cyan (`#00d2ff`), Indigo (`#6e56ff`), and Pink (`#e040fb`).
- **Pre-Flight Visibility Safety:** [`install.sh`](install.sh) installs `PrismWall` into both `~/.icons/PrismWall/` and `~/.local/share/icons/PrismWall/`, validates every XCursor binary and `.hlc` archive via `file` and size checks, applies via `hyprctl setcursor PrismWall 24` and `gsettings`, and automatically falls back safely to `Adwaita` with a loud warning if any asset ever fails validation.

```bash
mkdir -p ~/.icons ~/.local/share/icons
cp -a cursors/PrismWall ~/.icons/PrismWall
cp -a cursors/PrismWall ~/.local/share/icons/PrismWall
hyprctl setcursor PrismWall 24
gsettings set org.gnome.desktop.interface cursor-theme "PrismWall"
```

---

## Lockscreen Explorer QML Presets

Two custom QML lockscreen presets are included in [`lock-designs/`](lock-designs/) for **Omarchy Lockscreen Explorer**:

| `PrismCenter.qml` — Centered Prism Ring | `WallCorner.qml` — Brick & Prism Corner HUD |
| :---: | :---: |
| ![PrismCenter Lockscreen Preview](assets/lockscreen-prism-center.webp) | ![WallCorner Lockscreen Preview](assets/lockscreen-wall-corner.webp) |
| Centered Off-White Wall Brick (`#e2e4ec` / `#f5f6fa`) clock framed by a thin 6-stop multi-color Dark Side prism ring over Deep Charcoal (`#111216`), subtle prism triangle geometry, live weather readout, and centered passcode input. | Asymmetric bottom-left minimalist HUD anchored by a vertical 6-stop prism spectrum spine, subtle stepped white *The Wall* corner masonry (top-right), minimalist prism corner rays (bottom-right), and passcode field. |

```bash
mkdir -p ~/.config/omarchy/lock-designs
cp lock-designs/PrismCenter.qml lock-designs/WallCorner.qml ~/.config/omarchy/lock-designs/
omarchy-shell lock rescanDesigns
```

---

## Fastfetch Telemetry Layout

<div align="center">
  <img src="assets/fastfetch-preview.webp" alt="Is There Anybody Out There? Fastfetch Preview" width="90%" />
</div>

[`fastfetch/prism-wall.txt`](fastfetch/prism-wall.txt) and [`fastfetch/config.jsonc`](fastfetch/config.jsonc) pair a minimalist **prism triangle, refracted 6-stop rainbow beam & white-wall masonry** ASCII emblem with vibrant true-color spectrum telemetry over Deep Charcoal.

```bash
mkdir -p ~/.config/fastfetch
cp fastfetch/config.jsonc fastfetch/prism-wall.txt ~/.config/fastfetch/
fastfetch
```

---

## Custom ASCII Screensaver

<div align="center">
  <img src="assets/screensaver-preview.webp" alt="Is There Anybody Out There? Custom ASCII Screensaver Preview" width="88%" />
</div>

[`screensaver/anybody-out-there.txt`](screensaver/anybody-out-there.txt) renders a zero-wrap `68×20` UTF-8 block-art **prism & refracted beam** emblem paired with a tracked-out `IS THERE ANYBODY OUT THERE?` wordmark engineered for `omarchy-screensaver` / `tte`.

```bash
cp ~/.config/omarchy/branding/screensaver.txt ~/.config/omarchy/branding/screensaver.txt.bak.$(date +%Y%m%d-%H%M%S)
cp screensaver/anybody-out-there.txt ~/.config/omarchy/branding/screensaver.txt
```

---

## Discord / Vencord Theme

A self-contained [`vencord.theme.css`](vencord.theme.css) theme file (compatible with **Vencord**, **Vesktop**, and **BetterDiscord**, with zero external `@import` dependencies) maps Discord surfaces, active channel rails, mentions, code blocks, and buttons strictly to the **Is There Anybody Out There?** Deep Charcoal & Prism palette.

1. Copy [`vencord.theme.css`](vencord.theme.css) into your Discord client's `themes/` directory:
   ```bash
   # Vesktop
   mkdir -p ~/.config/vesktop/themes
   cp vencord.theme.css ~/.config/vesktop/themes/is-there-anybody-out-there.theme.css

   # Vencord (standalone)
   mkdir -p ~/.config/Vencord/themes
   cp vencord.theme.css ~/.config/Vencord/themes/is-there-anybody-out-there.theme.css

   # BetterDiscord
   mkdir -p ~/.config/BetterDiscord/themes
   cp vencord.theme.css ~/.config/BetterDiscord/themes/is-there-anybody-out-there.theme.css
   ```
2. Open Discord / Vesktop → **Settings → Themes** (or **Vencord → Themes**) and toggle **Is There Anybody Out There?** on.

---

## Installation

### Option 1: Omarchy CLI (Recommended)

```bash
omarchy-theme-install https://github.com/techaeris/omarchy-theme-is-there-anybody-out-there
```

### Option 2: Full Local Install (Includes `PrismWall` Cursors + Visibility Verification, GTK Sync Hook, Lockscreen QML Presets & Strata Palette)

```bash
git clone https://github.com/techaeris/omarchy-theme-is-there-anybody-out-there.git
cd omarchy-theme-is-there-anybody-out-there
./install.sh
omarchy-theme-set is-there-anybody-out-there
```

### Using Tern?

This theme works automatically with **[Omarchy for Tern](https://github.com/acrogenesis/tern-omarchy)** by [@acrogenesis](https://github.com/acrogenesis). Install the plugin once inside Tern and it will sync your tabs, sidebar, cursor, selection, and all 16 ANSI colors live whenever you switch Omarchy themes:

```bash
tern plugin install github.com/acrogenesis/tern-omarchy
```

---

## License & Original Artwork Attribution

- **Theme Code & Original Overlays ([`LICENSE`](LICENSE)):** Released under the **MIT License**. Covers all theme configurations (`colors.toml`, `shell.toml`, `waybar.css`, `gtk.css`, `btop.theme`, `chromium.theme`, `icons.theme`, `strata.toml`, `vencord.theme.css`), scripts (`install.sh`, `scripts/adapt-wallpapers.sh`, `scripts/generate-wallpapers.py`), hooks (`hooks/60-gtk-css-sync`), the `PrismWall` dual XCursor/Hyprcursor builder and cursor pack (`cursors/`), Lockscreen Explorer QML presets (`lock-designs/`), Fastfetch layout (`fastfetch/`), custom ASCII screensaver (`screensaver/`), and all original *The Wall* brick & prism-beam framing overlays.
- **Curated Source Artwork / Wallpapers ([`CREDITS.md`](CREDITS.md)):** **The MIT License does NOT apply to the 27 curated Pink Floyd source artworks and wallpapers** contained inside [`backgrounds/`](backgrounds/). All rights to the original album art, illustrations, photography, and trademarks remain solely with their respective copyright holders.

---

<div align="center">

Explore more custom Omarchy themes at **[techaeris.com/omarchy-themes-github](https://techaeris.com/omarchy-themes-github/)**

</div>
