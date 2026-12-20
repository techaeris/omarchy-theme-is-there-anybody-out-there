<div align="center">

<!-- HERO BANNER PLACEHOLDER: Render assets/hero.webp featuring the jagged white *The Wall* hand-lettered PINK FLOYD font paired with "IS THERE ANYBODY OUT THERE?" -->
<img src="assets/hero.webp" alt="Is There Anybody Out There? Theme for Omarchy 4.6+ Hero Banner — Jagged White The Wall Hand-Lettered Pink Floyd Typography" width="100%" />

# Is There Anybody Out There? for Omarchy

**A Pink Floyd *The Wall* & *Dark Side of the Moon* dark desktop theme featuring 27 custom-framed plates, vibrant 6-stop prism spectrum borders, and the custom `PrismWall` cursor pack for Omarchy 4.6+, Arch Linux & Hyprland**

[![Omarchy 4.6+](https://img.shields.io/badge/Omarchy-4.6%2B-00b8e6?style=for-the-badge&labelColor=111216)](https://omarchy.org/)
[![Mode: Dark](https://img.shields.io/badge/Mode-Dark-f5f6fa?style=for-the-badge&labelColor=111216)](#color-palette--prism-contrast-matrix)
[![Hyprland](https://img.shields.io/badge/Hyprland-6--Stop%20Prism%2045%C2%B0-d938c7?style=for-the-badge&labelColor=111216)](https://hyprland.org/)
[![Cursors](https://img.shields.io/badge/Cursors-PrismWall-38d97c?style=for-the-badge&labelColor=111216)](#custom-cursor-pack--prismwall)
[![License: MIT](https://img.shields.io/badge/License-MIT-f0a830?style=for-the-badge&labelColor=111216)](LICENSE)

<br />

### Local Install (Omarchy 4.6+)

```bash
./install.sh
omarchy theme set "Is There Anybody Out There"
```

</div>

---

## Overview

**Is There Anybody Out There?** (`is-there-anybody-out-there`) unites the austere white-brick geometry of ***The Wall*** with the vibrant refracted spectrum of ***The Dark Side of the Moon*** for **Omarchy 4.6+**. Anchored on **Deep Charcoal** (`#111216`), **Dark Side Void** (`#090a0d`), and **Heavy Slate Gray** (`#1d2029`) surfaces with **Off-White Wall Brick** (`#e2e4ec`) and **Bright Chalk White** (`#f5f6fa`) typography, the palette pairs **Deep Indigo Shadow** (`#2c2740`) selection washes with a full 6-stop **Prism Spectrum** (Red, Amber, Green, Cyan, Blue/Indigo, Pink/Purple)—validated via `omarchy agent look theme` (`problems: none`).

> **Attribution & License Exclusion:** All theme configs, scripts, CSS, QML lockscreens, the `PrismWall` cursor builder/pack, fastfetch, screensaver, and framing overlays are licensed under the **MIT License** ([`LICENSE`](LICENSE)). **The MIT License does NOT apply to the 27 curated source artworks/wallpapers** contained inside [`backgrounds/`](backgrounds/) (see [`CREDITS.md`](CREDITS.md)).

Built natively on Omarchy 4.6's `colors.toml` template engine—shipping **zero `.lua` or terminal config overrides**—so both `omarchy-theme-install` and `./install.sh` apply cleanly without dropped files.

### What Is Themed

- **Omarchy 4.6 Native Palette ([`colors.toml`](colors.toml)):** Drives Hyprland `45deg` 6-stop prism rainbow active window borders (`#e040fb` → `#6e56ff` → `#00d2ff` → `#38d97c` → `#ffb830` → `#ff3b5c`), Heavy Slate inactive borders (`#1d2029`), **Foot**, **Ghostty**, **Alacritty**, **Kitty**, **Neovim**, **Helix**, **VS Code**, **Qt**, **Obsidian**, **fcitx5**, and keyboard lighting directly via Omarchy's template engine.
- **Omarchy 4.6 Shell & Waybar ([`shell.toml`](shell.toml), [`waybar.css`](waybar.css)):** Skins the bar, launcher, Omarchy menu, notifications, OSD, polkit prompts, background picker, and lockscreen with Deep Charcoal, Dark Side Void, Deep Indigo Shadow selection (`#2c2740`), and Prism Cyan / Pink accents.
- **System Monitors, Browsers & Icons ([`btop.theme`](btop.theme), [`chromium.theme`](chromium.theme), [`icons.theme`](icons.theme)):** Full prism spectrum telemetry graphs for `btop`, matching Chromium/Helium chrome (`17,18,22`), and `Yaru-blue` icon tinting.
- **GTK 3 & GTK 4 ([`gtk.css`](gtk.css) + [`hooks/60-gtk-css-sync`](hooks/60-gtk-css-sync)):** Cohesive `#111216` views, `#090a0d` sidebars & headerbars, `#2c2740` selection highlights, and vibrant Prism accents across GTK 3 & GTK 4 apps.
- **File Managers (Strata & Flea):** Live Omarchy sync plus a standalone [`strata.toml`](strata.toml) custom palette for Strata's theme library.
- **27 Framed `2880x1800` WebP Wallpapers ([`backgrounds/`](backgrounds/)):** All 27 curated plates preserved with strict aspect containment (zero crop, zero stretch), alternating jagged white *The Wall* brick corners & Dark Side prism rainbow beams, symmetric flanks for compact/portrait plates, and cleanly regenerable via [`scripts/adapt-wallpapers.sh`](scripts/adapt-wallpapers.sh).
- **Custom Cursor Pack ([`cursors/PrismWall/`](cursors/PrismWall/)):** Dual multi-size XCursor (`24`, `32`, `48` px, 94 entries & symlinks) + native SVG Hyprcursor (`24` `.hlc` archives) featuring a Deep Charcoal / White-Wall Edge / Magenta-to-Cyan Prism Delta pointer and an **8-frame rotating 6-stop prism-spectrum ring spinner**, backed by pre-flight visibility verification and safe `Adwaita` fallback in [`install.sh`](install.sh).
- **2 Lockscreen Explorer QML Presets ([`lock-designs/PrismCenter.qml`](lock-designs/PrismCenter.qml) & [`lock-designs/WallCorner.qml`](lock-designs/WallCorner.qml)):** Centered clean clock framed by a thin multi-stop prism ring (`PrismCenter.qml`) and asymmetric bottom-left HUD with subtle white-wall brick & prism corner accents (`WallCorner.qml`).
- **Fastfetch Telemetry Layout ([`fastfetch/`](fastfetch/)):** Minimalist prism triangle & refracted rainbow beam ASCII art ([`fastfetch/prism-wall.txt`](fastfetch/prism-wall.txt)) paired with vibrant prism-accented system telemetry ([`fastfetch/config.jsonc`](fastfetch/config.jsonc)).
- **Custom ASCII Screensaver ([`screensaver/anybody-out-there.txt`](screensaver/anybody-out-there.txt)):** Zero-wrap `68×20` UTF-8 block-art prism-and-beam emblem with tracked-out `IS THERE ANYBODY OUT THERE?` wordmark for `omarchy-screensaver` / `tte`.
- **Self-Contained Discord / Vencord Theme ([`vencord.theme.css`](vencord.theme.css)):** Deep charcoal & heavy-slate surfaces with vibrant prism accents for Vencord, Vesktop, and BetterDiscord (zero external `@import`).

---

## Desktop Showcase

<div align="center">
  <!-- DESKTOP PREVIEW PLACEHOLDER: Capture live Omarchy 4.6 desktop screenshot as preview.png -->
  <img src="preview.png" alt="Is There Anybody Out There? Desktop Showcase" width="100%" />
  <br />
  <em>Omarchy 4.6 desktop featuring Hero Plate 01 (<code>01-stardust-prism-monolith.webp</code>), 45° 6-stop prism rainbow active window border, themed shell bar, Fastfetch telemetry, and Prism ANSI swatches</em>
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

All **27 curated plates** are preserved with zero cropping or stretching inside [`backgrounds/`](backgrounds/). Odd plates frame **top-left *The Wall* bricks / bottom-right prism beams**; even plates mirror the diagonal (**top-right bricks / bottom-left prism beams**). Click any thumbnail to inspect the full `2880x1800` WebP master.

| `PLATE 01 / 27`<br/>*Stardust Prism Monolith* | `PLATE 02 / 27`<br/>*Another Brick in the Wall* | `PLATE 03 / 27`<br/>*Dark Side Refraction* |
| :---: | :---: | :---: |
| [![Plate 01](assets/preview-01-stardust-prism-monolith.webp)](backgrounds/01-stardust-prism-monolith.webp) | [![Plate 02](assets/preview-02-the-wall-white-bricks.webp)](backgrounds/02-the-wall-white-bricks.webp) | [![Plate 03](assets/preview-03-dark-side-prism-refraction.webp)](backgrounds/03-dark-side-prism-refraction.webp) |

| `PLATE 04 / 27`<br/>*Comfortably Numb* | `PLATE 05 / 27`<br/>*Wish You Were Here* | `PLATE 06 / 27`<br/>*Battersea Power Station* |
| :---: | :---: | :---: |
| [![Plate 04](assets/preview-04-comfortably-numb-scream.webp)](backgrounds/04-comfortably-numb-scream.webp) | [![Plate 05](assets/preview-05-wish-you-were-here.webp)](backgrounds/05-wish-you-were-here.webp) | [![Plate 06](assets/preview-06-animals-battersea-station.webp)](backgrounds/06-animals-battersea-station.webp) |

| `PLATE 07 / 27`<br/>*Voyage to the Prism* | `PLATE 08 / 27`<br/>*The Marching Hammers* | `PLATE 09 / 27`<br/>*P·U·L·S·E Cosmic Eye* |
| :---: | :---: | :---: |
| [![Plate 07](assets/preview-07-endless-river-prism.webp)](backgrounds/07-endless-river-prism.webp) | [![Plate 08](assets/preview-08-marching-hammers.webp)](backgrounds/08-marching-hammers.webp) | [![Plate 09](assets/preview-09-pulse-cosmic-eye.webp)](backgrounds/09-pulse-cosmic-eye.webp) |

| `PLATE 10 / 27`<br/>*Eclipse of Twin Moons* | `PLATE 11 / 27`<br/>*Shine On You Crazy Diamond* | `PLATE 12 / 27`<br/>*The Schoolmaster* |
| :---: | :---: | :---: |
| [![Plate 10](assets/preview-10-eclipse-twin-moons.webp)](backgrounds/10-eclipse-twin-moons.webp) | [![Plate 11](assets/preview-11-shine-on-crazy-diamond.webp)](backgrounds/11-shine-on-crazy-diamond.webp) | [![Plate 12](assets/preview-12-the-schoolmaster.webp)](backgrounds/12-the-schoolmaster.webp) |

| `PLATE 13 / 27`<br/>*Is There Anybody Out There?* | `PLATE 14 / 27`<br/>*Welcome to the Machine* | `PLATE 15 / 27`<br/>*Echoes at Pompeii* |
| :---: | :---: | :---: |
| [![Plate 13](assets/preview-13-the-screaming-wall.webp)](backgrounds/13-the-screaming-wall.webp) | [![Plate 14](assets/preview-14-welcome-to-the-machine.webp)](backgrounds/14-welcome-to-the-machine.webp) | [![Plate 15](assets/preview-15-live-at-pompeii-gong.webp)](backgrounds/15-live-at-pompeii-gong.webp) |

| `PLATE 16 / 27`<br/>*The Anthology Panels* | `PLATE 17 / 27`<br/>*Spectrum in Bloom* | `PLATE 18 / 27`<br/>*Spectrum Horizon* |
| :---: | :---: | :---: |
| [![Plate 16](assets/preview-16-discography-triptych.webp)](backgrounds/16-discography-triptych.webp) | [![Plate 17](assets/preview-17-psychedelic-spectrum-bloom.webp)](backgrounds/17-psychedelic-spectrum-bloom.webp) | [![Plate 18](assets/preview-18-wish-you-were-here-spectrum.webp)](backgrounds/18-wish-you-were-here-spectrum.webp) |

| `PLATE 19 / 27`<br/>*Delicate Sound of Thunder* | `PLATE 20 / 27`<br/>*Etched Monolith Prism* | `PLATE 21 / 27`<br/>*Hay's Mews, London* |
| :---: | :---: | :---: |
| [![Plate 19](assets/preview-19-delicate-sound-of-thunder.webp)](backgrounds/19-delicate-sound-of-thunder.webp) | [![Plate 20](assets/preview-20-etched-dark-side-prism.webp)](backgrounds/20-etched-dark-side-prism.webp) | [![Plate 21](assets/preview-21-hays-mews-london.webp)](backgrounds/21-hays-mews-london.webp) |

| `PLATE 22 / 27`<br/>*The Endless River* | `PLATE 23 / 27`<br/>*Surreal Odyssey* | `PLATE 24 / 27`<br/>*The Quartet in Light* |
| :---: | :---: | :---: |
| [![Plate 22](assets/preview-22-endless-river-clouds.webp)](backgrounds/22-endless-river-clouds.webp) | [![Plate 23](assets/preview-23-surreal-odyssey-collage.webp)](backgrounds/23-surreal-odyssey-collage.webp) | [![Plate 24](assets/preview-24-painted-quartet.webp)](backgrounds/24-painted-quartet.webp) |

| `PLATE 25 / 27`<br/>*Nebula Prism* | `PLATE 26 / 27`<br/>*Panoramic Echoes* | `PLATE 27 / 27`<br/>*The Great Gig in the Sky* |
| :---: | :---: | :---: |
| [![Plate 25](assets/preview-25-nebula-prism-splatter.webp)](backgrounds/25-nebula-prism-splatter.webp) | [![Plate 26](assets/preview-26-panoramic-legends.webp)](backgrounds/26-panoramic-legends.webp) | [![Plate 27](assets/preview-27-great-gig-in-the-sky.webp)](backgrounds/27-great-gig-in-the-sky.webp) |

See [`CREDITS.md`](CREDITS.md) for the complete 27-plate index and artwork attribution details.

---

## Custom Cursor Pack — `PrismWall`

<div align="center">
  <img src="assets/cursor-preview.webp" alt="PrismWall Custom Cursor Pack Preview" width="100%" />
</div>

The bundled **`PrismWall`** cursor pack ships both **multi-size XCursor** (`24`, `32`, `48` px, 94 entries & symlinks including `default`, `left_ptr`, `pointer`, `text`, `wait`, `progress`, `arrow`, `crosshair`, `help`, `move`, `not-allowed`, `grab`, `grabbing`, `hand1`, `hand2`, `col-resize`, `row-resize`) and **native SVG Hyprcursor** (`24` `.hlc` archives) with validated `index.theme` and `manifest.hl` manifests (`755` directories, `644` files):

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
| <!-- PLACEHOLDER: assets/lock-prism-center.webp --> *Preview pending capture (`assets/lock-prism-center.webp`)* | <!-- PLACEHOLDER: assets/lock-wall-corner.webp --> *Preview pending capture (`assets/lock-wall-corner.webp`)* |

```bash
mkdir -p ~/.config/omarchy/lock-designs
cp lock-designs/PrismCenter.qml lock-designs/WallCorner.qml ~/.config/omarchy/lock-designs/
omarchy-shell lock rescanDesigns
```

---

## Fastfetch & Custom ASCII Screensaver

| Fastfetch (`fastfetch/prism-wall.txt`) | ASCII Screensaver (`screensaver/anybody-out-there.txt`) |
| :---: | :---: |
| <!-- PLACEHOLDER: assets/fastfetch-preview.webp --> *Preview pending capture (`assets/fastfetch-preview.webp`)* | <!-- PLACEHOLDER: assets/screensaver-preview.webp --> *Preview pending capture (`assets/screensaver-preview.webp`)* |

```bash
# Fastfetch
mkdir -p ~/.config/fastfetch
cp fastfetch/config.jsonc fastfetch/prism-wall.txt ~/.config/fastfetch/

# Omarchy Screensaver (68x20 zero-wrap UTF-8 block art)
mkdir -p ~/.config/omarchy/branding
cp screensaver/anybody-out-there.txt ~/.config/omarchy/branding/screensaver.txt
```

---

## Discord / Vencord / Vesktop Theme

[`vencord.theme.css`](vencord.theme.css) is 100% self-contained (zero external `@import`) with Deep Charcoal / Heavy Slate surfaces and vibrant Dark Side prism accents:

```bash
mkdir -p ~/.config/vesktop/themes
cp vencord.theme.css ~/.config/vesktop/themes/is-there-anybody-out-there.theme.css
```

Enable **Is There Anybody Out There?** under **Settings → Vencord → Themes**.

---

## License & Attribution

- **Theme Code & Original Overlays:** Licensed under the **MIT License** — see [`LICENSE`](LICENSE).
- **Curated Source Artwork / Wallpapers:** The MIT License **does NOT apply** to the 27 curated Pink Floyd source artworks and wallpapers in [`backgrounds/`](backgrounds/). All rights remain with their respective copyright holders — see [`CREDITS.md`](CREDITS.md).
