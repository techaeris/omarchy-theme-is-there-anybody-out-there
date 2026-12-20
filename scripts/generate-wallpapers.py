#!/usr/bin/env python3
"""Generate all 27 native 2880x1800 (16:10) framed WebP wallpapers for
"Is There Anybody Out There?" (`is-there-anybody-out-there`) Omarchy 4.6+ theme.

Architecture:
  - Strict aspect-ratio containment: zero cropping, zero stretching, and zero
    distortion of all 27 curated Pink Floyd wallpapers.
  - Background Canvas: Deep Charcoal (#111216) with subtle Heavy Slate (#1b1d24)
    matte vignette & fine tactile grain.
  - Alternating Corner Frames:
      * Odd plates (01, 03, ..., 27): Top-left jagged white *The Wall* bricks
        (#d8d8de / #8a8d96 mortar) & bottom-right Dark Side of the Moon prism
        rainbow beams (#ff3b5c -> #ffb830 -> #38d97c -> #00d2ff -> #6e56ff -> #e040fb).
      * Even plates (02, 04, ..., 26): Mirrored diagonal — top-right white
        *The Wall* bricks & bottom-left prism rainbow beams.
  - Smart Aspect Handling:
      * Standard Landscape / Widescreen: Centered inside a crisp dark-chrome &
        prism-gradient hairline frame with subtle lower plate title.
      * Ultrawide Panoramic (aspect > 2.2): Centered with minimalist top & bottom
        prism horizon rules and architectural ticks.
      * Portrait (h > w) & Compact / Near-Square (aspect <= 1.38): Centered inside
        a thin prism-gradient inner hairline bevel flanked symmetrically by:
          - Left Flank: Vertical tracklist / chronicle plate strip (XX / 27,
            plate title, subtitle, and IS THERE ANYBODY OUT THERE?)
          - Right Flank: Subtle low-contrast geometric line-art emblem
            (alternating Prism Triangle, White Wall Bricks, or Pulse Heartbeat).
  - Output: 2880x1800 WebP (-quality 82, stripped metadata) in `backgrounds/`
    plus 720x450 README gallery thumbnails in `assets/`.

License Notice:
  This script and its generated framing overlays are MIT-licensed. The MIT License
  does NOT apply to the 27 curated source artworks/wallpapers (see CREDITS.md).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import io
import math
import subprocess
import xml.sax.saxutils as sax
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

WIDTH = 2880
HEIGHT = 1800

# Palette Tokens
CHARCOAL_EDGE = (14, 15, 19)        # Outer vignette
CHARCOAL_BASE = (17, 18, 22)        # #111216 Deep Charcoal
SLATE_LIFT = (27, 29, 36)           # #1b1d24 Matte Slate Lift

BG_HEX = "#111216"
VOID_HEX = "#090a0d"
SLATE_HEX = "#1d2029"
CHROME_HEX = "#2c303e"
MORTAR_HEX = "#8a8d96"
MORTAR_DARK = "#595c66"
BRICK_LIGHT = "#dedee4"
BRICK_BASE = "#d8d8de"
BRICK_SHADE = "#c6c7d0"
OFF_WHITE = "#e2e4ec"
CHALK_WHITE = "#f5f6fa"
WATERMARK_HEX = "#c8ccd6"

PRISM_RED = "#ff3b5c"
PRISM_AMBER = "#ffb830"
PRISM_GREEN = "#38d97c"
PRISM_CYAN = "#00d2ff"
PRISM_INDIGO = "#6e56ff"
PRISM_PINK = "#e040fb"

PRISM_STOPS = [
    PRISM_RED,
    PRISM_AMBER,
    PRISM_GREEN,
    PRISM_CYAN,
    PRISM_INDIGO,
    PRISM_PINK,
]


@dataclass(frozen=True)
class PlateSpec:
    num: int
    source_file: str
    slug: str
    title: str
    subtitle: str
    motif: str  # "prism" | "wall" | "pulse"


PLATES: list[PlateSpec] = [
    PlateSpec(1,  "QrHGu2Z-pink-floyd-wallpapers.jpg",                       "01-stardust-prism-monolith",     "STARDUST PRISM MONOLITH",     "REFRACTED COSMOS",                   "prism"),
    PlateSpec(2,  "wp2879924-pink-floyd-wallpapers.jpg",                     "02-the-wall-white-bricks",       "ANOTHER BRICK IN THE WALL",   "THE WALL  •  GERALD SCARFE",         "wall"),
    PlateSpec(3,  "wp2879888-pink-floyd-wallpapers.jpg",                     "03-dark-side-prism-refraction",  "DARK SIDE REFRACTION",        "THE DARK SIDE OF THE MOON",          "prism"),
    PlateSpec(4,  "wp2879928-pink-floyd-wallpapers.jpg",                     "04-comfortably-numb-scream",     "COMFORTABLY NUMB",            "THE WALL  •  LYRIC MANUSCRIPT",      "wall"),
    PlateSpec(5,  "wp2879899-pink-floyd-wallpapers.jpg",                     "05-wish-you-were-here",          "WISH YOU WERE HERE",          "THE BURNING HANDSHAKE",              "pulse"),
    PlateSpec(6,  "wp2879890-pink-floyd-wallpapers.jpg",                     "06-animals-battersea-station",   "BATTERSEA POWER STATION",     "ANIMALS  •  PIGS ON THE WING",       "wall"),
    PlateSpec(7,  "wp2879886-pink-floyd-wallpapers.jpg",                     "07-endless-river-prism",         "VOYAGE TO THE PRISM",         "THE ENDLESS RIVER",                  "prism"),
    PlateSpec(8,  "wp2879910-pink-floyd-wallpapers.jpg",                     "08-marching-hammers",            "THE MARCHING HAMMERS",        "ALL JUST BRICKS IN THE WALL",        "wall"),
    PlateSpec(9,  "pink-floyd-4k-pulse-album-art-5dn2maqwx6i36ui8.webp",     "09-pulse-cosmic-eye",            "P·U·L·S·E COSMIC EYE",        "LIVE IN EARLS COURT",                "pulse"),
    PlateSpec(10, "wp2879898-pink-floyd-wallpapers.jpg",                     "10-eclipse-twin-moons",          "ECLIPSE OF TWIN MOONS",       "ASTRONOMY DOMINE",                   "prism"),
    PlateSpec(11, "427553.png",                                              "11-shine-on-crazy-diamond",      "SHINE ON YOU CRAZY DIAMOND",  "TRIBUTE TO SYD BARRETT",             "pulse"),
    PlateSpec(12, "478516.jpg",                                              "12-the-schoolmaster",            "THE SCHOOLMASTER",            "THE WALL  •  ANIMATION PLATE",       "wall"),
    PlateSpec(13, "wp2879918-pink-floyd-wallpapers.jpg",                     "13-the-screaming-wall",          "IS THERE ANYBODY OUT THERE?", "THE WALL  •  TEAR DOWN THE WALL",    "wall"),
    PlateSpec(14, "636634.jpg",                                              "14-welcome-to-the-machine",      "WELCOME TO THE MACHINE",      "MECHANICAL HANDSHAKE EMBLEM",        "pulse"),
    PlateSpec(15, "wp2416788-pink-floyd-wallpapers.jpg",                     "15-live-at-pompeii-gong",        "ECHOES AT POMPEII",           "LIVE AT POMPEII  •  1972",           "pulse"),
    PlateSpec(16, "wp2879903-pink-floyd-wallpapers.jpg",                     "16-discography-triptych",        "THE ANTHOLOGY PANELS",        "A CHRONICLE OF SOUND",               "prism"),
    PlateSpec(17, "wp2879937-pink-floyd-wallpapers.jpg",                     "17-psychedelic-spectrum-bloom",  "SPECTRUM IN BLOOM",           "DARK SIDE  •  PSYCHEDELIC RIBBONS",  "prism"),
    PlateSpec(18, "wp2879922-pink-floyd-wallpapers.jpg",                     "18-wish-you-were-here-spectrum", "SPECTRUM HORIZON",            "WISH YOU WERE HERE",                 "prism"),
    PlateSpec(19, "wp2879939-pink-floyd-wallpapers.jpg",                     "19-delicate-sound-of-thunder",   "DELICATE SOUND OF THUNDER",   "THE LIGHTBULB MAN",                  "pulse"),
    PlateSpec(20, "wp2416780-pink-floyd-wallpapers.jpg",                     "20-etched-dark-side-prism",      "ETCHED MONOLITH PRISM",       "MONOCHROME REFRACTION",              "prism"),
    PlateSpec(21, "524893.jpg",                                              "21-hays-mews-london",            "HAY'S MEWS, LONDON",          "CLASSIC LINEUP PORTRAIT",            "wall"),
    PlateSpec(22, "wp2879933-pink-floyd-wallpapers.jpg",                     "22-endless-river-clouds",        "THE ENDLESS RIVER",           "ABOVE THE CLOUD SEA",                "pulse"),
    PlateSpec(23, "wp2879931-pink-floyd-wallpapers.jpg",                     "23-surreal-odyssey-collage",     "SURREAL ODYSSEY",             "ANIMALS  •  PULSE  •  DARK SIDE",    "prism"),
    PlateSpec(24, "521448.jpg",                                              "24-painted-quartet",             "THE QUARTET IN LIGHT",        "WATERS  •  GILMOUR  •  MASON  •  WRIGHT", "pulse"),
    PlateSpec(25, "wp2879989-pink-floyd-wallpapers.jpg",                     "25-nebula-prism-splatter",       "NEBULA PRISM",                "ANY COLOUR YOU LIKE",                "prism"),
    PlateSpec(26, "wp2879966-pink-floyd-wallpapers.jpg",                     "26-panoramic-legends",           "PANORAMIC ECHOES",            "PRISM  •  PULSE  •  LEGENDS",        "pulse"),
    PlateSpec(27, "Wrsk8fi-pink-floyd-wallpapers.jpg",                       "27-great-gig-in-the-sky",        "THE GREAT GIG IN THE SKY",    "PLANETARY SPECTRUM",                 "prism"),
]


def build_charcoal_canvas() -> Image.Image:
    """Create the 2880x1800 Deep Charcoal (#111216) canvas with subtle #1b1d24
    matte center lift, gentle vignette, and fine tactile matte grain."""
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH].astype(np.float32)
    nx = (xx - WIDTH * 0.5) / (WIDTH * 0.5)
    ny = (yy - HEIGHT * 0.5) / (HEIGHT * 0.5)

    dist = np.sqrt((nx * 0.94) ** 2 + (ny * 1.04) ** 2)
    t = np.clip(dist / 1.18, 0.0, 1.0)
    t_smooth = t * t * (3.0 - 2.0 * t)

    halo = np.exp(-((nx * 1.08) ** 2 + (ny * 1.12) ** 2) * 1.45)

    base = np.zeros((HEIGHT, WIDTH, 3), dtype=np.float32)
    for c in range(3):
        mid = CHARCOAL_BASE[c] * (1.0 - t_smooth) + CHARCOAL_EDGE[c] * t_smooth
        lifted = mid + (SLATE_LIFT[c] - CHARCOAL_BASE[c]) * halo * 0.95
        base[:, :, c] = lifted

    rng = np.random.default_rng(1979)
    grain = rng.normal(0.0, 1.35, (HEIGHT, WIDTH, 1)).astype(np.float32)
    # Faint matte architectural micro-texture
    texture = (np.sin(xx * 0.09) * np.cos(yy * 0.09) * 0.45)[:, :, None]

    rgb = np.clip(base + grain + texture, 0, 255).astype(np.uint8)
    return Image.fromarray(rgb, mode="RGB").convert("RGBA")


def wall_bricks_corner_svg(flip_x: bool) -> str:
    """Jagged white *The Wall* brick corner cluster (#d8d8de / #8a8d96 mortar).
    When flip_x=False -> top-left corner; when flip_x=True -> top-right corner."""
    # Running-bond rows stepping diagonally inward with broken jagged outer bricks
    # Coordinates designed in top-left corner space (0..780 x 0..500)
    bw = 104
    bh = 44
    mortar = 5

    # Row specs: (row_idx, offset_x, list of (col_idx, width_scale, chipped_right, shade))
    rows_spec = [
        (0,  0,   [(0, 1.0, False, 0), (1, 1.0, False, 1), (2, 1.0, False, 0), (3, 1.0, False, 2), (4, 1.0, False, 0), (5, 0.88, True, 1), (6, 0.56, True, 2)]),
        (1, -50,  [(0, 1.0, False, 1), (1, 1.0, False, 0), (2, 1.0, False, 2), (3, 1.0, False, 1), (4, 0.92, True, 0), (5, 0.52, True, 2)]),
        (2,  0,   [(0, 1.0, False, 2), (1, 1.0, False, 0), (2, 1.0, False, 1), (3, 0.78, True, 0)]),
        (3, -50,  [(0, 1.0, False, 0), (1, 1.0, False, 2), (2, 0.88, True, 1)]),
        (4,  0,   [(0, 1.0, False, 1), (1, 0.72, True, 0)]),
        (5, -50,  [(0, 1.0, False, 0), (1, 0.62, True, 2)]),
        (6,  0,   [(0, 0.86, True, 1)]),
        (7, -50,  [(0, 0.84, True, 2)]),
        (8,  0,   [(0, 0.54, True, 0)]),
    ]

    shades = [BRICK_LIGHT, BRICK_BASE, BRICK_SHADE]
    elems: list[str] = []

    # Subtle mortar shadow backing polygon following the stepped diagonal contour
    backing_pts = "0,0 715,0 695,48 598,54 576,96 420,104 398,148 310,152 292,198 188,204 176,248 118,254 96,348 64,398 0,418"
    elems.append(f'    <polygon points="{backing_pts}" fill="{VOID_HEX}" fill-opacity="0.72" transform="translate(8,10)"/>')
    elems.append(f'    <polygon points="{backing_pts}" fill="{MORTAR_DARK}" fill-opacity="0.90"/>')

    for r_idx, ox, bricks in rows_spec:
        y = r_idx * (bh + mortar) + 6
        for c_idx, w_scale, chipped, shade_i in bricks:
            x = ox + c_idx * (bw + mortar) + 6
            w = bw * w_scale
            h = bh
            fill = shades[shade_i]
            if x + w <= 0:
                continue
            if chipped:
                # Authentic broken/jagged masonry right edge
                x2 = x + w
                j1 = x2 - 7 if (r_idx + c_idx) % 2 == 0 else x2 - 3
                j2 = x2 - 2 if (r_idx + c_idx) % 2 == 0 else x2 - 11
                j3 = x2 - 9 if (r_idx + c_idx) % 2 == 0 else x2 - 4
                pts = (
                    f"{x:.1f},{y:.1f} {x2:.1f},{y:.1f} "
                    f"{j1:.1f},{y + h*0.30:.1f} {j2:.1f},{y + h*0.62:.1f} "
                    f"{j3:.1f},{y + h:.1f} {x:.1f},{y + h:.1f}"
                )
                elems.append(
                    f'    <polygon points="{pts}" fill="{fill}" stroke="{MORTAR_HEX}" stroke-width="1.3"/>'
                )
            else:
                elems.append(
                    f'    <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="1.5" '
                    f'fill="{fill}" stroke="{MORTAR_HEX}" stroke-width="1.3"/>'
                )
            # Crisp top highlight bevel & bottom mortar lip on each brick
            vis_x0 = max(6.0, x + 2)
            vis_x1 = max(vis_x0, x + w - (10 if chipped else 2))
            if vis_x1 > vis_x0 + 6:
                elems.append(
                    f'    <line x1="{vis_x0:.1f}" y1="{y + 2.2:.1f}" x2="{vis_x1:.1f}" y2="{y + 2.2:.1f}" '
                    f'stroke="{CHALK_WHITE}" stroke-opacity="0.72" stroke-width="1.4"/>'
                )
                elems.append(
                    f'    <line x1="{vis_x0:.1f}" y1="{y + h - 2.0:.1f}" x2="{vis_x1:.1f}" y2="{y + h - 2.0:.1f}" '
                    f'stroke="{MORTAR_DARK}" stroke-opacity="0.45" stroke-width="1.4"/>'
                )

    # Subtle hand-drawn jagged crack line accents across two bricks (Gerald Scarfe nod)
    elems.append(
        f'    <path d="M 136,55 L 146,72 L 141,85 L 150,98" fill="none" stroke="{MORTAR_DARK}" stroke-width="1.5" stroke-opacity="0.55"/>'
    )
    elems.append(
        f'    <path d="M 272,8 L 265,24 L 274,36 L 269,49" fill="none" stroke="{MORTAR_DARK}" stroke-width="1.4" stroke-opacity="0.48"/>'
    )

    tf = f' transform="translate({WIDTH},0) scale(-1,1)"' if flip_x else ""
    return f'  <g{tf}>\n' + "\n".join(elems) + "\n  </g>"


def prism_rainbow_corner_svg(flip_x: bool) -> str:
    """Dark Side of the Moon prism rainbow beams framing the bottom corner.
    When flip_x=False -> bottom-right corner; when flip_x=True -> bottom-left corner."""
    # Designed in bottom-right space (x near WIDTH, y near HEIGHT)
    # A clean incoming white light ray enters a refined glass prism near (2565, 1625)
    # and refracts into 6 vibrant spectrum beams sweeping cleanly to the right & bottom borders!
    px, py = 2595.0, 1618.0
    # Equilateral prism vertices around (px, py)
    r_p = 76.0
    v_top = (px, py - r_p)
    v_bl = (px - r_p * 0.88, py + r_p * 0.62)
    v_br = (px + r_p * 0.88, py + r_p * 0.62)

    elems: list[str] = []

    # Subtle atmospheric dark-side glow behind the prism
    elems.append(
        f'    <circle cx="{px:.1f}" cy="{py:.1f}" r="145" fill="url(#prismAura)" opacity="0.55"/>'
    )

    # Incoming crisp white beam from lower-left-ish along the bottom outer margin
    elems.append(
        f'    <polygon points="2140,1748 2556,1614 2562,1623 2140,1756" fill="url(#incomingWhite)" opacity="0.92"/>'
    )
    elems.append(
        f'    <line x1="2140" y1="1752" x2="2559" y2="1618.5" stroke="{CHALK_WHITE}" stroke-width="2.2" stroke-opacity="0.88"/>'
    )

    # 6 Refracted Rainbow Spectrum Beams fanning cleanly out to the right edge (x=WIDTH)
    # and wrapping along the lower-right corner edge without touching artwork area!
    n = len(PRISM_STOPS)
    exit_top_x, exit_top_y = px + 14.0, py - 24.0
    exit_bot_x, exit_bot_y = px + 44.0, py + 24.0

    # Far-edge fan targets along the right margin (x = WIDTH)
    fan_y_start = 1428.0
    fan_y_end = 1796.0
    band_h = (fan_y_end - fan_y_start) / n

    for idx, col in enumerate(PRISM_STOPS):
        t0 = idx / n
        t1 = (idx + 1) / n
        sx0 = exit_top_x + (exit_bot_x - exit_top_x) * t0
        sy0 = exit_top_y + (exit_bot_y - exit_top_y) * t0
        sx1 = exit_top_x + (exit_bot_x - exit_top_x) * t1
        sy1 = exit_top_y + (exit_bot_y - exit_top_y) * t1

        ey0 = fan_y_start + idx * band_h
        ey1 = fan_y_start + (idx + 1) * band_h

        pts = f"{sx0:.1f},{sy0:.1f} {WIDTH},{ey0:.1f} {WIDTH},{ey1:.1f} {sx1:.1f},{sy1:.1f}"
        elems.append(f'    <polygon points="{pts}" fill="{col}" fill-opacity="0.92"/>')

    # Second subtle diagonal rainbow ribbon along the very outer right & bottom frame edge
    # (gives an unmistakable crisp corner bracket of pure spectrum!)
    for idx, col in enumerate(PRISM_STOPS):
        y_line = 1235.0 + idx * 34.0
        x_end = WIDTH - 14.0 - idx * 4.0
        elems.append(
            f'    <line x1="{x_end:.1f}" y1="{y_line:.1f}" x2="{x_end:.1f}" y2="{fan_y_start + idx * band_h:.1f}" '
            f'stroke="{col}" stroke-width="2.4" stroke-opacity="0.62" stroke-linecap="round"/>'
        )
        # Matching fine spectrum trails along the very bottom outer edge
        bx0 = 2050.0 + idx * 78.0
        by = HEIGHT - 16.0 - idx * 3.8
        elems.append(
            f'    <line x1="{bx0:.1f}" y1="{by:.1f}" x2="{px - 60 + idx * 24:.1f}" y2="{by:.1f}" '
            f'stroke="{col}" stroke-width="2.0" stroke-opacity="0.52" stroke-linecap="round"/>'
        )

    # Internal white refraction dispersion wedge inside the prism glass
    elems.append(
        f'    <polygon points="2556,1614 {exit_top_x:.1f},{exit_top_y:.1f} {exit_bot_x:.1f},{exit_bot_y:.1f} 2562,1623" '
        f'fill="{CHALK_WHITE}" fill-opacity="0.34"/>'
    )

    # Crisp Dark Side Prism Triangle
    p_pts = f"{v_top[0]:.1f},{v_top[1]:.1f} {v_bl[0]:.1f},{v_bl[1]:.1f} {v_br[0]:.1f},{v_br[1]:.1f}"
    elems.append(
        f'    <polygon points="{p_pts}" fill="{VOID_HEX}" fill-opacity="0.88" stroke="{CHALK_WHITE}" stroke-width="3.2" stroke-linejoin="miter"/>'
    )
    # Inner faint cyan/magenta glass edge highlight
    r_in = r_p * 0.80
    vi_top = (px, py - r_in)
    vi_bl = (px - r_in * 0.88, py + r_in * 0.62)
    vi_br = (px + r_in * 0.88, py + r_in * 0.62)
    pi_pts = f"{vi_top[0]:.1f},{vi_top[1]:.1f} {vi_bl[0]:.1f},{vi_bl[1]:.1f} {vi_br[0]:.1f},{vi_br[1]:.1f}"
    elems.append(
        f'    <polygon points="{pi_pts}" fill="none" stroke="url(#prismDiag)" stroke-width="1.35" stroke-opacity="0.72"/>'
    )

    tf = f' transform="translate({WIDTH},0) scale(-1,1)"' if flip_x else ""
    return f'  <g{tf}>\n' + "\n".join(elems) + "\n  </g>"


def right_flank_emblem_svg(cx: float, cy: float, motif: str) -> str:
    """Subtle low-contrast geometric line-art emblem for Portrait / Compact Right Flank."""
    if motif == "prism":
        # Minimalist Prism Triangle with fine refracted spectrum hairlines
        r = 128.0
        vt = (cx, cy - r)
        vl = (cx - r * 0.88, cy + r * 0.64)
        vr = (cx + r * 0.88, cy + r * 0.64)
        beams = []
        for i, col in enumerate(PRISM_STOPS):
            dy = -34 + i * 13.5
            beams.append(
                f'    <line x1="{cx + 42:.1f}" y1="{cy - 4 + i*3.2:.1f}" x2="{cx + 188:.1f}" y2="{cy + dy:.1f}" '
                f'stroke="{col}" stroke-width="2.0" stroke-opacity="0.46"/>'
            )
        return (
            "  <g>\n"
            f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="168" fill="none" stroke="{OFF_WHITE}" stroke-opacity="0.11" stroke-width="1.2"/>\n'
            f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="144" fill="none" stroke="{MORTAR_HEX}" stroke-opacity="0.14" stroke-width="1.0" stroke-dasharray="6 8"/>\n'
            f'    <line x1="{cx - 188:.1f}" y1="{cy + 22:.1f}" x2="{cx - 48:.1f}" y2="{cy + 4:.1f}" stroke="{OFF_WHITE}" stroke-opacity="0.42" stroke-width="2.0"/>\n'
            + "\n".join(beams) + "\n"
            f'    <polygon points="{vt[0]:.1f},{vt[1]:.1f} {vl[0]:.1f},{vl[1]:.1f} {vr[0]:.1f},{vr[1]:.1f}" '
            f'fill="{VOID_HEX}" fill-opacity="0.55" stroke="{OFF_WHITE}" stroke-opacity="0.38" stroke-width="2.2"/>\n'
            f'    <polygon points="{cx:.1f},{cy - r*0.70:.1f} {cx - r*0.62:.1f},{cy + r*0.45:.1f} {cx + r*0.62:.1f},{cy + r*0.45:.1f}" '
            f'fill="none" stroke="url(#prismDiag)" stroke-opacity="0.32" stroke-width="1.2"/>\n'
            "  </g>"
        )

    if motif == "wall":
        # Faint minimalist white-wall architectural brick grid inside circular frame
        bricks = []
        bw, bh = 66, 30
        start_y = cy - 110
        for row in range(7):
            y = start_y + row * (bh + 4)
            ox = -33 if row % 2 else 0
            for col in range(5):
                x = cx - 150 + ox + col * (bw + 4)
                # Keep inside soft circular aperture
                if math.hypot((x + bw * 0.5) - cx, (y + bh * 0.5) - cy) < 138:
                    op = 0.22 if (row + col) % 3 != 0 else 0.12
                    bricks.append(
                        f'    <rect x="{x:.1f}" y="{y:.1f}" width="{bw}" height="{bh}" rx="1" '
                        f'fill="{OFF_WHITE}" fill-opacity="{op * 0.28:.2f}" stroke="{OFF_WHITE}" stroke-opacity="{op:.2f}" stroke-width="1.3"/>'
                    )
        return (
            "  <g>\n"
            f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="168" fill="none" stroke="{OFF_WHITE}" stroke-opacity="0.12" stroke-width="1.2"/>\n'
            f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="154" fill="none" stroke="url(#prismDiag)" stroke-opacity="0.22" stroke-width="1.0"/>\n'
            + "\n".join(bricks) + "\n"
            "  </g>"
        )

    # "pulse": Circular Dark Side / P·U·L·S·E waveform & heartbeat ECG line
    rings = []
    for rad, op in [(168, 0.12), (138, 0.18), (104, 0.14), (66, 0.10)]:
        rings.append(
            f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rad}" fill="none" stroke="{OFF_WHITE}" stroke-opacity="{op}" stroke-width="1.2"/>'
        )
    # ECG heartbeat waveform passing across the circle
    ecg = (
        f"M {cx - 178:.1f},{cy:.1f} L {cx - 96:.1f},{cy:.1f} "
        f"L {cx - 78:.1f},{cy - 18:.1f} L {cx - 64:.1f},{cy + 10:.1f} "
        f"L {cx - 46:.1f},{cy:.1f} L {cx - 26:.1f},{cy:.1f} "
        f"L {cx - 14:.1f},{cy + 28:.1f} L {cx + 2:.1f},{cy - 92:.1f} "
        f"L {cx + 18:.1f},{cy + 58:.1f} L {cx + 32:.1f},{cy - 14:.1f} "
        f"L {cx + 46:.1f},{cy:.1f} L {cx + 76:.1f},{cy:.1f} "
        f"L {cx + 94:.1f},{cy - 22:.1f} L {cx + 112:.1f},{cy:.1f} "
        f"L {cx + 178:.1f},{cy:.1f}"
    )
    return (
        "  <g>\n"
        + "\n".join(rings) + "\n"
        f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="152" fill="none" stroke="url(#prismDiag)" stroke-opacity="0.26" stroke-width="1.4" stroke-dasharray="18 10"/>\n'
        f'    <path d="{ecg}" fill="none" stroke="url(#prismHoriz)" stroke-opacity="0.62" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>\n'
        f'    <circle cx="{cx + 2:.1f}" cy="{cy - 92:.1f}" r="3.5" fill="{PRISM_CYAN}" fill-opacity="0.72"/>\n'
        "  </g>"
    )


def build_overlay_svg(
    plate: PlateSpec,
    art_x: int,
    art_y: int,
    art_w: int,
    art_h: int,
    layout_mode: str,
    watermark: str,
) -> str:
    """Build crisp 2880x1800 SVG overlay for a single plate."""
    is_even = (plate.num % 2 == 0)
    plate_num_str = f"{plate.num:02d}"
    title_esc = sax.escape(plate.title)
    subtitle_esc = sax.escape(plate.subtitle)
    wm_esc = sax.escape(watermark)

    # Outer subtle dark-chrome architectural margin frame
    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">',
        "  <defs>",
        '    <linearGradient id="prismHoriz" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{PRISM_RED}"/>',
        f'      <stop offset="20%" stop-color="{PRISM_AMBER}"/>',
        f'      <stop offset="40%" stop-color="{PRISM_GREEN}"/>',
        f'      <stop offset="60%" stop-color="{PRISM_CYAN}"/>',
        f'      <stop offset="80%" stop-color="{PRISM_INDIGO}"/>',
        f'      <stop offset="100%" stop-color="{PRISM_PINK}"/>',
        "    </linearGradient>",
        '    <linearGradient id="prismDiag" x1="0%" y1="0%" x2="100%" y2="100%">',
        f'      <stop offset="0%" stop-color="{PRISM_PINK}"/>',
        f'      <stop offset="20%" stop-color="{PRISM_INDIGO}"/>',
        f'      <stop offset="40%" stop-color="{PRISM_CYAN}"/>',
        f'      <stop offset="60%" stop-color="{PRISM_GREEN}"/>',
        f'      <stop offset="80%" stop-color="{PRISM_AMBER}"/>',
        f'      <stop offset="100%" stop-color="{PRISM_RED}"/>',
        "    </linearGradient>",
        '    <linearGradient id="incomingWhite" x1="0%" y1="100%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{OFF_WHITE}" stop-opacity="0.18"/>',
        f'      <stop offset="55%" stop-color="{CHALK_WHITE}" stop-opacity="0.82"/>',
        f'      <stop offset="100%" stop-color="{CHALK_WHITE}" stop-opacity="1.0"/>',
        "    </linearGradient>",
        '    <radialGradient id="prismAura" cx="50%" cy="50%" r="50%">',
        f'      <stop offset="0%" stop-color="{PRISM_CYAN}" stop-opacity="0.24"/>',
        f'      <stop offset="50%" stop-color="{PRISM_PINK}" stop-opacity="0.12"/>',
        f'      <stop offset="100%" stop-color="{BG_HEX}" stop-opacity="0.0"/>',
        "    </radialGradient>",
        "  </defs>",
    ]

    # Subtle outer charcoal-chrome perimeter border
    parts.append(
        f'  <rect x="28" y="28" width="{WIDTH - 56}" height="{HEIGHT - 56}" fill="none" stroke="{CHROME_HEX}" stroke-width="1.4" stroke-opacity="0.72"/>'
    )

    # Flanked gallery architecture for portrait or compact/near-square plates
    if layout_mode == "flanked":
        left_cx = art_x * 0.5
        right_cx = art_x + art_w + (WIDTH - (art_x + art_w)) * 0.5
        strip_w = min(370, max(250, int(art_x - 140)))
        sx0 = left_cx - strip_w * 0.5
        sy0 = art_y + 120
        sy1 = art_y + art_h - 120

        # Left Flank: Minimalist Vertical Tracklist / Chronicle Plate Strip
        parts.append(
            f'  <rect x="{sx0:.1f}" y="{sy0:.1f}" width="{strip_w:.1f}" height="{sy1 - sy0:.1f}" rx="4" '
            f'fill="{VOID_HEX}" fill-opacity="0.58" stroke="{CHROME_HEX}" stroke-width="1.2"/>'
        )
        # Subtle top & bottom prism accent bars on left strip
        parts.append(
            f'  <rect x="{sx0 + 28:.1f}" y="{sy0:.1f}" width="{strip_w - 56:.1f}" height="2.5" fill="url(#prismHoriz)" opacity="0.78"/>'
        )
        parts.append(
            f'  <rect x="{sx0 + 28:.1f}" y="{sy1 - 2.5:.1f}" width="{strip_w - 56:.1f}" height="2.5" fill="url(#prismHoriz)" opacity="0.45"/>'
        )

        # Plate counter (XX / 27)
        parts.append(
            f'  <text x="{left_cx:.1f}" y="{sy0 + 96:.1f}" text-anchor="middle" '
            f'font-family="JetBrainsMono Nerd Font, monospace" font-size="17" letter-spacing="5" fill="{MORTAR_HEX}">PLATE INDEX</text>'
        )
        parts.append(
            f'  <text x="{left_cx:.1f}" y="{sy0 + 178:.1f}" text-anchor="middle" '
            f'font-family="Commissioner, sans-serif" font-weight="300" font-size="68" letter-spacing="4" fill="{CHALK_WHITE}">{plate_num_str}</text>'
        )
        parts.append(
            f'  <text x="{left_cx:.1f}" y="{sy0 + 216:.1f}" text-anchor="middle" '
            f'font-family="JetBrainsMono Nerd Font, monospace" font-size="18" letter-spacing="6" fill="{MORTAR_HEX}">OF  27</text>'
        )

        # 6 Prism Spectrum Pips
        pip_total = 6 * 22 + 5 * 8
        pip_x0 = left_cx - pip_total * 0.5
        for i, col in enumerate(PRISM_STOPS):
            px_i = pip_x0 + i * 30
            parts.append(
                f'  <rect x="{px_i:.1f}" y="{sy0 + 256:.1f}" width="22" height="4" rx="2" fill="{col}" fill-opacity="0.88"/>'
            )

        # Wrap plate title cleanly into 1–3 lines inside the left flank
        words = plate.title.split()
        lines: list[str] = []
        cur = ""
        for w in words:
            cand = (cur + " " + w).strip()
            if len(cand) <= 16 or not cur:
                cur = cand
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)

        mid_y = (sy0 + sy1) * 0.5 + 10
        start_ty = mid_y - (len(lines) - 1) * 20
        for li, line in enumerate(lines):
            parts.append(
                f'  <text x="{left_cx:.1f}" y="{start_ty + li * 38:.1f}" text-anchor="middle" '
                f'font-family="Commissioner, sans-serif" font-weight="600" font-size="23" letter-spacing="3.2" fill="{OFF_WHITE}">{sax.escape(line)}</text>'
            )

        parts.append(
            f'  <line x1="{left_cx - 48:.1f}" y1="{start_ty + len(lines)*38 + 14:.1f}" '
            f'x2="{left_cx + 48:.1f}" y2="{start_ty + len(lines)*38 + 14:.1f}" stroke="{CHROME_HEX}" stroke-width="1.4"/>'
        )
        parts.append(
            f'  <text x="{left_cx:.1f}" y="{start_ty + len(lines)*38 + 48:.1f}" text-anchor="middle" '
            f'font-family="JetBrainsMono Nerd Font, monospace" font-size="13" letter-spacing="2.2" fill="{MORTAR_HEX}">{subtitle_esc}</text>'
        )

        # Theme title anchor at lower section of left flank
        parts.append(
            f'  <text x="{left_cx:.1f}" y="{sy1 - 88:.1f}" text-anchor="middle" '
            f'font-family="JetBrainsMono Nerd Font, monospace" font-size="13" letter-spacing="3.5" fill="{OFF_WHITE}" fill-opacity="0.68">IS THERE ANYBODY</text>'
        )
        parts.append(
            f'  <text x="{left_cx:.1f}" y="{sy1 - 62:.1f}" text-anchor="middle" '
            f'font-family="JetBrainsMono Nerd Font, monospace" font-size="13" letter-spacing="4.2" fill="{OFF_WHITE}" fill-opacity="0.68">OUT THERE?</text>'
        )

        # Right Flank: Subtle Low-Contrast Geometric Line-Art Emblem
        emblem_cy = art_y + art_h * 0.5 - 12
        parts.append(right_flank_emblem_svg(right_cx, emblem_cy, plate.motif))
        motif_label = {
            "prism": "REFRACTION  •  SPECTRUM",
            "wall": "THE WALL  •  MASONRY",
            "pulse": "HEARTBEAT  •  PULSE",
        }[plate.motif]
        parts.append(
            f'  <text x="{right_cx:.1f}" y="{emblem_cy + 216:.1f}" text-anchor="middle" '
            f'font-family="JetBrainsMono Nerd Font, monospace" font-size="13" letter-spacing="4.0" fill="{MORTAR_HEX}" fill-opacity="0.74">{motif_label}</text>'
        )

    elif layout_mode == "panoramic":
        # Subtle architectural horizon rules above and below ultrawide panoramic artwork
        top_y = art_y - 68
        bot_y = art_y + art_h + 68
        parts.append(
            f'  <line x1="{art_x + 120}" y1="{top_y}" x2="{art_x + art_w - 120}" y2="{top_y}" stroke="{CHROME_HEX}" stroke-width="1.2"/>'
        )
        parts.append(
            f'  <line x1="{WIDTH*0.5 - 240:.1f}" y1="{top_y}" x2="{WIDTH*0.5 + 240:.1f}" y2="{top_y}" stroke="url(#prismHoriz)" stroke-width="2.2" stroke-opacity="0.72"/>'
        )
        parts.append(
            f'  <text x="{WIDTH*0.5:.1f}" y="{top_y - 24}" text-anchor="middle" '
            f'font-family="JetBrainsMono Nerd Font, monospace" font-size="15" letter-spacing="6.5" fill="{MORTAR_HEX}" fill-opacity="0.82">IS THERE ANYBODY OUT THERE?  //  PANORAMIC ARCHIVE</text>'
        )
        parts.append(
            f'  <line x1="{art_x + 120}" y1="{bot_y}" x2="{art_x + art_w - 120}" y2="{bot_y}" stroke="{CHROME_HEX}" stroke-width="1.2"/>'
        )
        parts.append(
            f'  <line x1="{WIDTH*0.5 - 180:.1f}" y1="{bot_y}" x2="{WIDTH*0.5 + 180:.1f}" y2="{bot_y}" stroke="url(#prismHoriz)" stroke-width="1.8" stroke-opacity="0.58"/>'
        )

    # Crisp dark-chrome + prism hairline frame around the artwork (drawn ON TOP of art edge cleanly)
    # Outer dark-chrome bezel
    parts.append(
        f'  <rect x="{art_x - 10}" y="{art_y - 10}" width="{art_w + 20}" height="{art_h + 20}" rx="2" '
        f'fill="none" stroke="{CHROME_HEX}" stroke-width="1.6" stroke-opacity="0.92"/>'
    )
    # Inner prism-gradient hairline bevel
    parts.append(
        f'  <rect x="{art_x - 2}" y="{art_y - 2}" width="{art_w + 4}" height="{art_h + 4}" rx="1" '
        f'fill="none" stroke="url(#prismDiag)" stroke-width="2.2" stroke-opacity="0.88"/>'
    )
    # Crisp corner calibration ticks outside the artwork bevel
    tick = 18
    for cx_t, cy_t, dx, dy in [
        (art_x - 10, art_y - 10, 1, 1),
        (art_x + art_w + 10, art_y - 10, -1, 1),
        (art_x - 10, art_y + art_h + 10, 1, -1),
        (art_x + art_w + 10, art_y + art_h + 10, -1, -1),
    ]:
        parts.append(
            f'  <path d="M {cx_t + dx*tick},{cy_t} L {cx_t},{cy_t} L {cx_t},{cy_t + dy*tick}" '
            f'fill="none" stroke="{OFF_WHITE}" stroke-width="1.8" stroke-opacity="0.62"/>'
        )

    # Alternating Corner Frames (drawn over outer canvas margins)
    # Odd plates (01, 03, ..., 27): Top-Left White Bricks + Bottom-Right Prism Rainbow Beams
    # Even plates (02, 04, ..., 26): Top-Right White Bricks + Bottom-Left Prism Rainbow Beams
    parts.append(wall_bricks_corner_svg(flip_x=is_even))
    parts.append(prism_rainbow_corner_svg(flip_x=is_even))

    # Subtle Plate Title along lower center margin: PLATE XX — <NAME>
    footer_y = HEIGHT - 54
    parts.append(
        f'  <text x="{WIDTH * 0.5:.1f}" y="{footer_y}" text-anchor="middle" '
        f'font-family="JetBrainsMono Nerd Font, monospace" font-size="16" letter-spacing="4.2" '
        f'fill="{OFF_WHITE}" fill-opacity="0.72">PLATE {plate_num_str}  —  {title_esc}</text>'
    )
    # Tiny subtle prism accent dot flanking the lower plate title
    parts.append(
        f'  <text x="{WIDTH * 0.5:.1f}" y="{footer_y + 24}" text-anchor="middle" '
        f'font-family="JetBrainsMono Nerd Font, monospace" font-size="11.5" letter-spacing="3.4" '
        f'fill="{MORTAR_HEX}" fill-opacity="0.68">{subtitle_esc}  •  {plate_num_str} / 27</text>'
    )

    # Subtle wide-tracked BUILT BY TECHAERIS watermark (~48% opacity in #c8ccd6),
    # placed cleanly opposite the prism beam corner so it is never crowded!
    if is_even:
        # Even plate: prism is bottom-left -> watermark in bottom-right
        parts.append(
            f'  <text x="{WIDTH - 64}" y="{HEIGHT - 54}" text-anchor="end" '
            f'font-family="JetBrainsMono Nerd Font, monospace" font-size="14" letter-spacing="5.2" '
            f'fill="{WATERMARK_HEX}" fill-opacity="0.48">{wm_esc}</text>'
        )
    else:
        # Odd plate: prism is bottom-right -> watermark in bottom-left
        parts.append(
            f'  <text x="64" y="{HEIGHT - 54}" text-anchor="start" '
            f'font-family="JetBrainsMono Nerd Font, monospace" font-size="14" letter-spacing="5.2" '
            f'fill="{WATERMARK_HEX}" fill-opacity="0.48">{wm_esc}</text>'
        )

    parts.append("</svg>\n")
    return "\n".join(parts)


def render_svg_overlay(svg_text: str) -> Image.Image:
    proc = subprocess.run(
        ["rsvg-convert", "-w", str(WIDTH), "-h", str(HEIGHT), "-f", "png"],
        input=svg_text.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    with Image.open(io.BytesIO(proc.stdout)) as im:
        return im.convert("RGBA")


def compute_art_placement(src_w: int, src_h: int) -> tuple[int, int, int, int, str]:
    """Compute exact uncropped, unstretched placement rectangle + layout mode."""
    aspect = src_w / src_h
    if aspect <= 1.38:
        # Portrait or compact/near-square -> symmetrical flanked gallery layout
        layout_mode = "flanked"
        if src_h > src_w:
            max_w, max_h = 1260, 1460
        else:
            # Compact (e.g. 900x790, 1280x1024, 1024x768) -> leave >= 560px flanks
            max_w, max_h = 1660, 1340
        center_y = 876
    elif aspect > 2.2:
        # Ultrawide panoramic -> wide horizontal showcase
        layout_mode = "panoramic"
        max_w, max_h = 2420, 1200
        center_y = 885
    else:
        # Standard landscape / widescreen (16:9, 16:10, 3:2)
        layout_mode = "landscape"
        max_w, max_h = 2260, 1390
        center_y = 882

    scale = min(max_w / src_w, max_h / src_h)
    art_w = int(round(src_w * scale))
    art_h = int(round(src_h * scale))
    art_x = (WIDTH - art_w) // 2
    art_y = center_y - art_h // 2
    return art_x, art_y, art_w, art_h, layout_mode


def process_plate(
    plate: PlateSpec,
    source_dir: Path,
    output_dir: Path,
    assets_dir: Path | None,
    watermark: str,
    base_canvas_bytes: bytes,
) -> tuple[int, str, str, int, int, str, int]:
    src_path = source_dir / plate.source_file
    if not src_path.is_file():
        raise FileNotFoundError(f"Missing source wallpaper: {src_path}")

    with Image.open(src_path) as raw:
        im = ImageOps.exif_transpose(raw).convert("RGB")
        src_w, src_h = im.size
        art_x, art_y, art_w, art_h, layout_mode = compute_art_placement(src_w, src_h)
        resized = im.resize((art_w, art_h), Image.Resampling.LANCZOS).convert("RGBA")

    canvas = Image.frombytes("RGBA", (WIDTH, HEIGHT), base_canvas_bytes)

    # Soft charcoal drop shadow behind the artwork plate
    shadow_layer = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(shadow_layer)
    sdraw.rectangle(
        [art_x - 6, art_y + 10, art_x + art_w + 6, art_y + art_h + 24],
        fill=(4, 5, 8, 175),
    )
    shadow_layer = shadow_layer.filter(ImageFilter.GaussianBlur(radius=22))
    canvas.alpha_composite(shadow_layer)

    # Paste uncropped, unstretched artwork
    canvas.paste(resized, (art_x, art_y))

    # Composite crisp SVG overlay (inner bevel, flanks, alternating corners, title & watermark)
    svg_text = build_overlay_svg(plate, art_x, art_y, art_w, art_h, layout_mode, watermark)
    overlay = render_svg_overlay(svg_text)
    canvas.alpha_composite(overlay)

    out_rgb = canvas.convert("RGB")
    out_path = output_dir / f"{plate.slug}.webp"
    # Save stripped WebP (-quality 82, zero EXIF/ICC/XMP metadata)
    out_rgb.save(out_path, format="WEBP", quality=82, method=6)

    if assets_dir is not None:
        thumb = out_rgb.resize((720, 450), Image.Resampling.LANCZOS)
        thumb_path = assets_dir / f"preview-{plate.slug}.webp"
        thumb.save(thumb_path, format="WEBP", quality=80, method=6)

    return plate.num, plate.slug, layout_mode, src_w, src_h, f"{art_w}x{art_h}", out_path.stat().st_size


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate 27 framed 2880x1800 WebP wallpapers.")
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--assets-dir", type=Path, default=None)
    parser.add_argument("--watermark", type=str, default="BUILT BY TECHAERIS")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    if args.assets_dir is not None:
        args.assets_dir.mkdir(parents=True, exist_ok=True)

    # Sanity check: verify all 27 source files exist
    missing = [p.source_file for p in PLATES if not (args.source_dir / p.source_file).is_file()]
    if missing:
        raise SystemExit(f"Missing {len(missing)} source file(s): {missing}")

    base_canvas = build_charcoal_canvas()
    base_bytes = base_canvas.tobytes()

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        futs = [
            pool.submit(
                process_plate,
                plate,
                args.source_dir,
                args.output_dir,
                args.assets_dir,
                args.watermark,
                base_bytes,
            )
            for plate in PLATES
        ]
        for fut in concurrent.futures.as_completed(futs):
            results.append(fut.result())

    results.sort(key=lambda r: r[0])
    total_bytes = sum(r[6] for r in results)
    counts = {"landscape": 0, "flanked": 0, "panoramic": 0}
    for num, slug, mode, sw, sh, art_dim, sz in results:
        counts[mode] += 1
        diag = "TR-Wall / BL-Prism" if num % 2 == 0 else "TL-Wall / BR-Prism"
        print(f"  [{num:02d}/27] {slug:36s} {sw:4d}x{sh:<4d} -> {art_dim:9s} ({mode:9s} | {diag}) {sz // 1024:4d} KiB")

    print(
        f"Done: {len(results)} plates written ({total_bytes / (1024*1024):.2f} MiB total) — "
        f"landscape={counts['landscape']}, flanked(compact/portrait)={counts['flanked']}, panoramic={counts['panoramic']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
