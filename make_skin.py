#!/usr/bin/env python3
"""Rumble v1.9.3 skin: Sub Guard recalibration (ABOUT version only).

v1.9.3: Sub Guard threshold/meter recalibration in DSP;
skin layout, Q-Links and meter binding (parameter 138) are
unchanged - only the ABOUT version text moves.

v1.9.2: full Q-Link audit. Screen Mode pages were already
complete (every visible operable control assigned once, no
meter/graph/logo assignments, rectangles tight) and are
unchanged. Program Mode is rebuilt live-first in four banks
of four: Level/CH1 Amount/CH1 Duck/Rumble Level; CH2
Amount/CH2 Duck/CH3 Amount/CH3 Duck; Punch/Clip Gain/Clip
Ceiling/Sub Guard; CH1/CH2/CH3 On + Generate All. The old
list left Q16 empty, put Style in without Generate All, and
spent slots on CH1-only sound design (Duck Shape/Tail/Tone/
Drive) while CH2/CH3 Duck and the chain switches were
missing. DSP and parameters unchanged.

v1.9.1: BLEND output-page cleanup. CH1 Duck and CH1 Duck Shape leave BLEND only (they

v1.9.1: CH1 Duck and CH1 Duck Shape leave BLEND only (they
remain on MAIN/CHAIN1; parameters, DSP and Duck Linked
migration are untouched). BLEND is rebalanced as a centred
3 x 2 output page: Punch / Rumble / Clip Gain over Clip
Ceiling / Sub Guard / non-operable SUB GR meter. BLEND Q-Links
follow the two rows (Q13-15, Q9-10); rectangles enclose the
knobs only, not the meter, graph, legend or logo.

v1.9.0: BLEND gains a Sub Guard knob plus a non-operable
SUB GR meter bound to appended display parameter 138, showing
Sub Guard gain reduction (square-root display scaling since
v1.9.3 so small reductions are visible). MAIN/logo untouched.

v1.8.5 skin: full-screen ABOUT.

v1.8.5: ABOUT fills the entire plugin visible area
(1280x628 at 0,0) like Spectrogram v3.24.3 - artwork
large at left, info column at right, no margin and no
background layer peeking around it.
DSP and parameters unchanged.

v1.8.4: MAIN chain ON/OFF is a wide pill toggle per chain
(LED dot + ON/OFF text, chain colour) instead of the
squashed circular indicator, fitting each performance
column; MAIN controls/plates also shift down 8 px into
the bottom margin for breathing room under the legend.
DSP and parameters unchanged.

v1.8.3: MAIN is one column per chain (CH1/CH2/CH3), each
ON/OFF + Amount + that chain Duck, for live use; Level sits
under the logo in the title column. Q-Link banks are the
three chain columns plus Level; no rectangle over the logo,
graph or legend. Duck Shape stays on CHAIN pages / legend.

v1.8.2: legend badges widened; each chain gains a Tail decay
trail (101-frame strip bound directly to that chain's Tail
parameter, chain colour) beside Duck Shape and Drive state.
MAIN/RANDOM/BLEND show all three chains, CHAIN its own.

v1.8.0: Duck amount + Duck Shape are per chain (chain 1 =
the original Duck/Duck Shape parameters 5/45, chains 2/3 =
appended 132/133 and 134/135). MAIN/BLEND/CHAIN1 labels read
CH1 DUCK / CH1 DUCK SHAPE so it is clear they are chain 1's,
not a master; CHAIN2/3 controls are renamed C2/C3 Duck +
Duck Shape with their handle remapping moved to the appended
parameters (rename_chain_duck, idempotent on old and new
TUI.json). The visual strip draws one duck curve per chain
on MAIN/RANDOM/BLEND, coloured like the bars (CH1 teal,
CH2 green, CH3 blue), each strip bound directly to that
chain's Duck % and gated by its Duck Shape via
IndexedEnabling; CHAIN pages show only their own chain's
curve. Bars/meters are post per-chain ducking (DSP), GR
meter = deepest ducking among chains that are on.
Drive Mode is colour-coded Soft teal / Hard red-orange /
Fold purple: segment on/off fills (radio3Drive definition),
segment label tints, and the DRIVE label + % value (three
gated copies each, following the mode parameter).
v1.8.1: the per-chain state badges (legend) no longer sit
inside the graph's active area: the tall strip is 216 px, a
32 px legend/badge row sits below the graph (MAIN/RANDOM/BLEND
all three chains, CHAIN its own chain), and controls move down
(MAIN/RANDOM/BLEND y332/492, CHAIN y241/368/495) with Q-Link
rectangles and the MAIN logo centring following.
MAIN strip also carries a state badge per chain along its
bottom edge: "CHn PUMP/SMOOTH/TIGHT" in the chain colour
(gated by that chain's Duck Shape), the Drive Mode word in
its mode colour (gated by Drive Mode), and a mini Drive
amount meter in the mode colour bound to the Drive
parameter - so every chain's duck shape and drive state
read on MAIN without opening the CHAIN pages. Radio name
labels (FILTER / DRIVE MODE / DUCK SHAPE) now draw over the
radio composite instead of under it, where they were hidden.

v1.7.14 skin: Pump/Tight duck curves differentiated.

v1.7.14: duck curve strips match the new DSP shapes - Pump
280 ms / depth^1.375 / max 0.95 (deep, long swell), Smooth
unchanged 340 ms S-curve / 0.85, Tight 45 ms / depth^1.75 /
0.98 (short sharp notch; its old sqrt depth stretched the
70 ms release to an effective ~140 ms, next to Pump's old
160 ms - why they sounded alike). The strip model now also
includes the DSP depth threshold ((env-0.08)*1.22 clamped).
Per-chain viz peaks in the DSP are max(|L|,|R|) post-chain.

v1.7.13: ABOUT panel centred, plate-free bg (below).

v1.7.13: ABOUT gets its own plate-free background
(bg_about.png, dimmed motif only). It previously reused
bg_tiedye_main.png, whose baked-in MAIN control plates
protruded below the ABOUT panel as button-like rounded
rectangles. The ABOUT panel (art/logo/text) moves down
16 px to y61, vertically centred on the 593 px background
(26 px margins top and bottom). DSP/parameters unchanged.

v1.7.12: RANDOM and BLEND now share MAIN's exact two-row
geometry - tall 240 px visualisation strip (y45-285),
controls at y324/484 - so the strip-to-plate gap is 33 px
on MAIN/RANDOM/BLEND and 28 px on CHAIN1-3 (compact strip),
instead of RANDOM/BLEND's old 60 px. Bottom plate margin
matches MAIN (~31 px). Q-Link rectangles follow; grouping
unchanged. DSP/parameters unchanged.

v1.7.11: controls on MAIN, CHAIN1-3, RANDOM and BLEND sit
lower, opening a clear gap under the visualisation strip
(MAIN/CHAIN +24 px, RANDOM/BLEND +56 px; bottom margins
rebalanced). Q-Link rectangles and the MAIN logo centring
follow the control rows. DSP/parameters unchanged.

v1.7.10: MAIN title-column logo lowered and vertically
centred in the space beside the two control rows (plate
span bg y259-538); ABOUT logo unchanged. DSP/parameters
unchanged.

v1.7.9: Shu supplied the finished logo (assets/rumble_logo.png,
transparent 'Rumble / 1 Beat 3 Chains' lettering) and background
(assets/rumble_background.jpg, sun/dandelions/daisies/waves),
replacing the v1.7.8 Grok-artwork crop/motif. The background is
cover-cropped, dimmed and desaturated on every page under the
dark control plates; the logo sits bright in the MAIN title
column (no Q-Link rectangle over it) and in ABOUT. Resident
visualisation, Q-Link grouping and the Duck-bound duck curve
are unchanged from v1.7.8; DSP/parameters unchanged.

v1.7.8: the 1-beat visual strip (layered bars, duck curve,
DRY/ALL/GR meters) is resident on RANDOM and BLEND too, not
just MAIN/CHAIN; their controls move down two rows and the
Q-Link rectangles follow (grouping unchanged). The duck curve
no longer depends on plugin-written display parameter 131
(303-frame strip, which did not move on hardware): three
101-frame strips (curve_pump/smooth/tight.png) are bound
directly to the Duck parameter itself, like the Atari value
strips, and IndexedEnabling on Duck Shape shows only the
current shape's curve - so knob/Q-Link/automation/RANDOM/
preset changes move it the same way the Duck % readout does.
Param 131 is still synced in the DSP for state compatibility.
Backgrounds use Shu's Grok artwork (assets/rumble_logo_art.jpg:
sun, dandelions, daisies, orange-pink-purple waves), dimmed
and desaturated under the dark control plates; the MAIN title
column shows the artwork's own 'Rumble / 1 Beat 3 Chains'
lettering crop at full brightness over a dandelion crop.

v1.7.7 skin: Q-Link row/pair grouping.

v1.7.7: Q-Link groups are rows, per Shu. MAIN group 1 is
Level/Duck/Duck Shape (top row), group 2 is Amount/Chain 2
Amount/Chain 3 Amount (bottom row); wide row rectangles stop
before the RUMBLE title art. RANDOM groups are pairs:
Style+Generate All, Random 1+Lock 1, Random 2+Lock 2,
Random 3+Lock 3 (each pair its own bank, first two knobs).
CHAIN banks by row; BLEND group 1 is Punch/Rumble/Clip
Gain/Clip Ceiling, group 2 is Duck+Duck Shape. Bank Direction
is RowTopDown on every control page; DSP/parameters unchanged.

v1.7.6: Q-Link audit (MAIN title column removed).

v1.7.5: MAIN title is large white retro bubble lettering with a
dark-blue outline, baked into the tie-dye background like pedal
artwork (original procedural rendering in _bubble_text:
DejaVu Sans Bold glyphs - free Bitstream Vera/DejaVu licence -
inflated and rounded, wavy baseline, per-letter squash/tilt;
no pedal artwork or display font copied). Clearly background
art, not controls. DSP/parameters unchanged.

v1.7.4: the duck-curve film strip is 303 frames
(Pump/Smooth/Tight x Duck 0..100 %), bound to appended display
parameter 131 (= shape*101 + duck%, synced in Rumble.cpp on
knob/automation/RANDOM/preset changes and per process block),
so curve depth scales with Duck % instead of the old static
65 % nominal. One strip (300x32 px frames, supersampled x4
then downscaled; 11.6 MB decoded, under the build warning
threshold) is stretched to the MAIN (970x198)
and CHAIN (970x108) bounds. MAIN chain-amount cells also get
a green/grey dot bound straight to each Chain On parameter,
so an off chain reads at a glance while adjusting amounts.
The MAIN title cell is no longer a plated card (it read like
controls): 'RUMBLE / 1 BEAT 3 CHAINS' is baked into the
tie-dye background itself as psychedelic artwork (wavy rings,
round daisies, waveform line, no plate or border).
Audit (v1.7.4): every other display already follows its
parameter directly - knob arcs + Atari value strips (incl.
Tone/Resonance/Delay Amt/Style/Clip Gain/Ceiling), segment
selection (Filter/Drive Mode/Duck Shape), toggles (Chain
On/Lock/Random/Generate), Delay Div/Style word strips,
meters and 1-beat bar history (display params notified from
process). No filter-response curve exists to go stale; the
only intentional hold is the bar history freezing in silence.

v1.7.2 skin: Atari pixel values, calmer tie-dye.

v1.7.2: parameter values are EmuTOS pixel text too, baked as
film strips bound directly to each parameter (frame =
round(normalised * (frames-1)), so 101 frames read 0..100 %
exactly, 301/241/181 frames read dB in 0.1 steps, enum strips
read Delay Div / Style). Scale 3 (24x48 px per character,
squeezed only for INDUSTRIAL); the Titillium value labels are
removed from the knob/toggle definitions (toggle ON/OFF was
already pixel text in the toggle image). No appended display
parameters and no DSP change: the strip follows the parameter
itself, like the duck curve (param 45) already did. Tie-dye
background desaturated toward grey and dimmed a little for
calmer readability.

v1.7.1 skin: tie-dye variant of the v1.7.0 modern UI.

v1.7.1: original procedurally generated tie-dye swirl background
(blue/purple/cyan/green/yellow/red, drawn from a formula here -
not copied from any existing pedal artwork), pedal-like light
knobs, dark plates baked behind every control cell so cream
labels/values stay readable over the swirl. Visual strip, 3D-ish
bars, layout, DSP and parameters unchanged from v1.7.0.

v1.7.0: dark modern redesign after Claude mockups (MAIN /
CHAIN1_with_visual_strip): top visual strip on MAIN + CHAIN
pages with layered 3D-ish bars (dry white back row, CH1 teal,
CH2 green, CH3 blue front rows, offset down/right per row),
duck-curve line over the bars, DRY/ALL/GR meters at right;
Duck + Duck Shape join every CHAIN page and Duck Shape joins
MAIN so adjustment happens while watching the strip. Bars are
baked 3D-shaded meter images (front face, darker side face,
top highlight) - the MPC skin has no runtime 3D. ABOUT art
unchanged. Earlier Atari label notes follow.

Run after a build has generated skins/ from ui.json (copy of Plugin
Skins). The MPC only draws Titillium Web / Roboto text itself, so the
EmuTOS 8x16 pixel font (GPL-2.0-or-later, assets/emutos-font.h,
licence in assets/GPL-2.0.txt) is baked into panel/label images here,
integer-scaled like the Spectrogram launcher. Dynamic value text
stays Titillium, enlarged: every text height is raised to >= 26 px.

MAIN page gets, under/beside the knobs:
  - a duck-envelope curve panel (film strip following Duck Shape,
    param 45; since v1.7.4 following Duck % too via param 131)
    with a live Duck GR bar under the curve;
  - a waveform panel: 16 meter columns over two beats, tail (orange,
    wide) behind dry (dark, narrow centre), params 48..63 / 64..79;
  - the Dry/Tail/Duck GR bars, compact, with pixel labels.

v1.6.1: every control name label (knobs, toggles, radios, segment
options, ABOUT text) is also EmuTOS pixel text baked into an image
at a unified scale 2 (16x32 px per character). The dynamic
Titillium "Name" label is removed from the component definitions;
only the dynamic value text stays Titillium. Label images sit
under the controls so touch/focus behaviour is unchanged.

v1.6.2: icon redrawn as an original vibrant psychedelic
flower-power mark (swirling neon petals, peace-sign centre,
subtle sine/rumble rings), still bold enough to read at 64 px.

v1.6.3: icon gains a proper swaying psychedelic pattern - the
background is flowing wavy concentric bands (phase-shifted per
band so the whole disc seems to undulate), neon contour lines
ride the wave crests, and each petal carries a wavy inner stripe.
Peace flower stays bold enough to read at 64 px.

v1.6.4: Shu-supplied psychedelic artwork (assets/about_art.png,
woman blowing a dandelion waveform under a sun, round flowers)
becomes the ABOUT art and the icon (square crop on her profile
+ flower, chosen from candidates at 64 px; no peace sign).

v1.6.5: icon adopts the recomposed square artwork
(assets/icon_art.webp) as-is; ABOUT main art
unchanged, original orientation.
"""
import copy
import json
import math
import os
import re

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SKINS = os.path.join(HERE, "skins")
TUI = os.path.join(SKINS, "TUI.json")

LCD = (176, 190, 168)        # Spectrogram retro LCD
INK = (24, 32, 24)
GRID = (150, 166, 144)
DRY_C = (20, 90, 110)
TAIL_C = (242, 140, 60)
GR_C = (232, 60, 200)
PANEL = (34, 42, 46)

# --- EmuTOS 8x16 font (assets/emutos-font.h) -------------------------
_src = open(os.path.join(HERE, "assets", "emutos-font.h")).read()
FONT = [[int(v) for v in row.split(",")]
        for row in re.findall(r"\{([0-9,]+)\}", _src)]
assert len(FONT) == 95 and all(len(r) == 16 for r in FONT), len(FONT)


def pixel_text(draw, x, y, text, scale=2, colour=INK):
    for ch in text:
        glyph = FONT[min(max(ord(ch) - 32, 0), 94)]
        for row in range(16):
            bits = glyph[row]
            for col in range(8):
                if bits & (0x80 >> col):
                    draw.rectangle(
                        [x + col * scale, y + row * scale,
                         x + (col + 1) * scale - 1, y + (row + 1) * scale - 1],
                        fill=colour)
        x += 8 * scale
    return x


def text_w(text, scale=2):
    return len(text) * 8 * scale


# --- images ----------------------------------------------------------
def panel(w, h, title, title_colour=INK):
    img = Image.new("RGB", (w, h), LCD)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w - 1, h - 1], outline=INK, width=3)
    pixel_text(d, 14, 8, title, 2, title_colour)
    return img, d


# --- v1.7.0 modern dark + 3D-ish visual strip -----------------------
BG = (18, 10, 20)
PANEL_BG = (4, 34, 43)
PANEL_LINE = (16, 74, 88)
CREAM = (255, 232, 190)
ROW_COLOURS = {  # name: (front, side, top)
    "dry": ((207, 224, 226), (120, 140, 144), (240, 248, 248)),
    "all": ((62, 184, 172), (32, 110, 104), (140, 230, 218)),
    "ch1": ((62, 184, 172), (32, 110, 104), (140, 230, 218)),
    "ch2": ((154, 214, 154), (92, 140, 96), (210, 245, 205)),
    "ch3": ((127, 178, 232), (76, 112, 160), (190, 220, 250)),
    "gr": ((127, 178, 232), (76, 112, 160), (190, 220, 250)),
    "ch1g": ((154, 214, 154), (92, 140, 96), (210, 245, 205)),
}
LEGEND = {"dry": (207, 224, 226), "all": (62, 210, 196),
          "ch1": (62, 210, 196), "ch2": (154, 214, 154),
          "ch3": (127, 178, 232), "gr": (127, 178, 232),
          "ch1g": (154, 214, 154)}


def _bar_image(name, w, h):
    """3D-ish bar: lit front face, darker right side face, bright
    top edge, vertical gradient. Meter clips it from the bottom."""
    front, side, top = ROW_COLOURS[name]
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    side_w = max(7, w // 5)
    for y in range(h):
        f = 0.72 + 0.28 * (1 - y / max(1, h - 1))  # brighter at top
        d.line([(0, y), (w - side_w - 1, y)],
               fill=tuple(int(c * f) for c in front) + (255,))
        d.line([(w - side_w, y), (w - 1, y)],
               fill=tuple(int(c * f) for c in side) + (255,))
    d.rectangle([0, 0, w - 1, 5], fill=top + (255,))          # top face
    d.rectangle([0, 0, 3, h - 1], fill=top + (160,))          # left light
    img.save(os.path.join(SKINS, f"bar_{name}.png"))


def _knob_strip(file, arc):
    """127-frame knob filmstrip: light pedal cap, coloured value
    arc, dark pointer. Min at 7:30, max at 4:30, 270 degree sweep."""
    size = 90
    strip = Image.new("RGBA", (size, size * 127), (0, 0, 0, 0))
    for i in range(127):
        fr = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        d = ImageDraw.Draw(fr)
        # pedal-like light knob: pale grey cap, dark rim, top light
        d.ellipse([10, 10, 80, 80], fill=(206, 210, 216, 255),
                  outline=(40, 36, 52, 255), width=3)
        d.ellipse([18, 14, 72, 52], fill=(232, 236, 242, 160))
        d.ellipse([30, 30, 60, 60], fill=(188, 194, 204, 255),
                  outline=(120, 126, 140, 255), width=2)
        d.arc([5, 5, 85, 85], 135, 405, fill=(30, 18, 40, 200), width=8)
        ang = 135 + 270 * i / 126
        if i:
            d.arc([5, 5, 85, 85], 135, ang, fill=arc + (255,), width=8)
        r = math.radians(ang)
        d.line([(45 + 14 * math.cos(r), 45 + 14 * math.sin(r)),
                (45 + 31 * math.cos(r), 45 + 31 * math.sin(r))],
               fill=(24, 16, 44, 255), width=6)
        strip.paste(fr, (0, i * size))
    strip.save(os.path.join(SKINS, file))


def _curve_strip(file, shape, colour=(255, 64, 150), w=300, h=32):
    """Duck gain curve over one beat for one Duck Shape, 101
    frames = Duck 0..100 %. Bound directly to the Duck
    parameter (frame = Duck %), visibility gated by
    IndexedEnabling on Duck Shape, so it moves exactly when
    the Duck % readout does. Depth scales with Duck %: 0 % is
    a flat line at the top, 100 % bites to the shape maximum.
    Thick white line + pink glow so the depth change reads
    over the bars without washing them out. Frames are
    300x32 (3.9 MB decoded per strip), stretched to bounds;
    drawn x4 supersampled then downscaled."""
    # Same numbers as the DSP (v1.7.14): Pump deep/long,
    # Smooth slow/gentle, Tight short notch.
    tau, mx, curve = [(0.28, 0.95, lambda v: v ** 1.375),
                      (0.34, 0.85, lambda v: v * v * (3 - 2 * v)),
                      (0.045, 0.98, lambda v: v ** 1.75)][shape]
    ss = 4
    depths = []
    for px in range(0, w, 2):
        t = px / w * 0.435  # one beat at 138 BPM
        env = math.exp(-t / tau)
        depth = min(1.0, max(0.0, (env - 0.08) * 1.22))  # DSP threshold
        depths.append((px, curve(depth)))
    strip = Image.new("RGBA", (w, h * 101), (0, 0, 0, 0))
    for duck in range(101):
        fr = Image.new("RGBA", (w, h * ss), (0, 0, 0, 0))
        d = ImageDraw.Draw(fr)
        pts = []
        for px, depth in depths:
            gain = 1.0 - (duck / 100.0) * mx * depth
            pts.append((px, (h - 2 - gain * (h - 6)) * ss))
        # translucent fill under the curve, then glow + line
        d.polygon(pts + [(w - 2, h * ss), (0, h * ss)],
                  fill=(255, 64, 150, 0))
        d.line([(x, y + ss) for x, y in pts],
               fill=(0, 0, 0, 170), width=2 * ss)
        glow = tuple(int(c * 0.55) for c in colour)
        d.line(pts, fill=glow + (220,), width=2 * ss)
        d.line(pts, fill=colour + (255,), width=ss)
        strip.paste(fr.resize((w, h), Image.LANCZOS), (0, duck * h))
    strip.save(os.path.join(SKINS, file), optimize=True)


def _chain_dot(file="chain_dot.png"):
    """2-frame chain on/off dot: grey = off, green = on, bound
    straight to the Chain On bool parameter."""
    strip = Image.new("RGBA", (18, 36), (0, 0, 0, 0))
    d = ImageDraw.Draw(strip)
    d.ellipse([2, 2, 16, 16], fill=(90, 84, 96, 255),
              outline=(30, 24, 40, 255), width=2)
    d.ellipse([2, 20, 16, 34], fill=(110, 230, 120, 255),
              outline=(30, 60, 34, 255), width=2)
    strip.save(os.path.join(SKINS, file))


def _strip_panel(file, h, legend, right_labels):
    img = Image.new("RGB", (1238, h), PANEL_BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 1237, h - 1], outline=PANEL_LINE, width=3)
    x = 14
    pixel_text(d, x, 8, "1 BEAT", 2, CREAM)
    x += text_w("1 BEAT") + 36
    for name in legend:
        pixel_text(d, x, 8, name.upper(), 2,
                   (154, 214, 154) if "chain" in file and name.startswith("ch")
                   else LEGEND[name])
        x += text_w(name.upper()) + 36
    pixel_text(d, 880, 8, "DUCK", 2, CREAM)
    # floor lines per row + right meter section
    for fy in range(h - 14, 44, -14):
        d.line([(14, fy), (1008, fy)], fill=(10, 54, 66), width=2)
    d.rectangle([1018, 0, 1237, h - 1], fill=(3, 26, 34))
    d.line([(1018, 0), (1018, h)], fill=PANEL_LINE, width=3)
    n = len(right_labels)
    for i, name in enumerate(right_labels):
        mx = 1028 + i * (208 // n)
        pixel_text(d, mx, 8, name.upper(), 2,
                   (154, 214, 154) if "chain" in file and name.startswith("ch")
                   else LEGEND[name])
    img.save(os.path.join(SKINS, file))


# --- v1.7.1 tie-dye background (original, procedural) --------------
# Spiral bands around two centres plus a sinusoidal warp, coloured
# through a blue -> purple -> cyan -> green -> yellow -> red ramp.
# Drawn from this formula only; no existing artwork is copied.
TIE_RAMP = [(24, 32, 160), (96, 32, 190), (190, 40, 170),
            (0, 170, 220), (0, 210, 150), (90, 220, 60),
            (250, 220, 0), (250, 130, 0), (235, 40, 60),
            (150, 30, 170), (24, 32, 160)]


def _tie_dye(w=1238, h=593):
    import numpy as np
    sw, sh = w // 2, h // 2
    y, x = np.mgrid[0:sh, 0:sw].astype("float32")
    x, y = x * 2, y * 2
    v = np.zeros_like(x)
    for cx, cy, turns, weight in [(430, 250, 2.6, 1.0),
                                  (1010, 470, -1.5, 1.0),
                                  (150, 560, 0.9, 1.0)]:
        dx, dy = (x - cx) / 620.0, (y - cy) / 620.0
        r = np.sqrt(dx * dx + dy * dy)
        v += weight * (np.arctan2(dy, dx) / (2 * math.pi)
                       + turns * r + 0.16 * np.sin(6 * r + 3 * dx))
    v += 0.10 * np.sin(x / 95.0 + 1.7 * np.sin(y / 130.0))
    v = np.mod(v, 1.0)
    ramp = np.array(TIE_RAMP, dtype="float32")
    pos = v * (len(ramp) - 1)
    i0 = np.floor(pos).astype(int)
    frac = (pos - i0)[..., None]
    img = ramp[i0] * (1 - frac) + ramp[i0 + 1] * frac
    # soft white dye streaks where bands fold, darkened vignette
    streak = np.clip(1 - np.abs(np.mod(v * 9, 1) - 0.5) * 6, 0, 1) ** 3
    img += streak[..., None] * 46
    # v1.7.2: calmer - mix toward grey (desaturate) and dim a
    # little so cream labels/values sit quieter on the swirl.
    grey = (img[..., 0] * 0.299 + img[..., 1] * 0.587
            + img[..., 2] * 0.114)
    img = grey[..., None] * 0.55 + img * 0.45
    img *= 0.90
    vig = 1 - 0.38 * (((x - w / 2) / (w * 0.72)) ** 2
                      + ((y - h / 2) / (h * 0.85)) ** 2)
    img *= np.clip(vig, 0.45, 1)[..., None]
    out = Image.fromarray(np.clip(img, 0, 255).astype("uint8"), "RGB")
    return out.resize((w, h), Image.BICUBIC).filter(
        ImageFilter.GaussianBlur(1.2))


# Control cells per page (absolute coords; bg sits at 23,35).
PAGE_CELLS = {
    "MAIN": [(x, y) for y in (320, 372, 492) for x in (23, 343, 663)]
            + [(983, 492)],
    "CHAIN": [(x, y) for y in (241, 368, 495)
              for x in (23, 343, 663, 983)],
    "RANDOM": [(x, y) for y in (332, 492) for x in (23, 343, 663, 983)],
    # BLEND is a centred 3 x 2 output page since v1.9.1.
    "BLEND": [(x, y) for y in (332, 492) for x in (183, 503, 823)],
    "ABOUT": [],
}
PAGE_BG = {"MAIN": "bg_tiedye_main.png", "CHAIN1": "bg_tiedye_chain.png",
           "CHAIN2": "bg_tiedye_chain.png", "CHAIN3": "bg_tiedye_chain.png",
           "RANDOM": "bg_tiedye_random.png", "BLEND": "bg_tiedye_blend.png",
           "ABOUT": "bg_about.png"}



def _bubble_text(text, target_w, target_h):
    """Retro bubble lettering, rendered originally: DejaVu Sans
    Bold glyphs (free Bitstream Vera / DejaVu licence; the font
    file itself is not shipped) drawn fat, inflated and rounded
    by blur+threshold so counters stay open, each letter slightly
    squashed/tilted on a wavy baseline, white fill over a dilated
    dark-blue outline mask. Direction only is borrowed from
    psychedelic pedal lettering - no artwork/font is copied."""
    ss = 4
    font = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 100 * ss)
    glyphs, total = [], 0
    for i, ch in enumerate(text):
        if ch == " ":
            glyphs.append(None)
            total += 28 * ss
            continue
        pad = 30 * ss
        im = Image.new("L", (140 * ss, 140 * ss), 0)
        ImageDraw.Draw(im).text((pad, pad), ch, font=font, fill=255,
                                anchor="la", stroke_width=5 * ss,
                                stroke_fill=255)
        im = im.crop(im.getbbox())
        im = im.filter(ImageFilter.GaussianBlur(3.2 * ss)).point(
            lambda v: 255 if v > 82 else 0)
        im = im.filter(ImageFilter.GaussianBlur(1.2 * ss))
        sx = 0.92 + 0.10 * math.sin(i * 1.7)
        sy = 1.02 + 0.08 * math.cos(i * 2.1)
        im = im.resize((int(im.width * sx), int(im.height * sy)),
                       Image.LANCZOS)
        im = im.rotate(math.degrees(0.05 * math.sin(i * 1.3)),
                       resample=Image.BICUBIC, expand=True)
        glyphs.append(im)
        total += im.width + 3 * ss
    height = max(g.height for g in glyphs if g) + 20 * ss
    mask = Image.new("L", (total, height), 0)
    x = 0
    for i, g in enumerate(glyphs):
        if g is None:
            x += 28 * ss
            continue
        y = (height - g.height) // 2 + int(4 * ss * math.sin(i * 1.4))
        mask.paste(g, (x, y), g)
        x += g.width + 3 * ss
    # Outline: dilated mask (blur + low threshold), dark blue.
    outline = mask.filter(ImageFilter.GaussianBlur(6 * ss)).point(
        lambda v: 255 if v > 18 else 0).filter(
            ImageFilter.GaussianBlur(1.2 * ss))
    out = Image.new("RGBA", mask.size, (0, 0, 0, 0))
    out.paste(Image.new("RGBA", mask.size, (22, 22, 110, 255)),
              (0, 0), outline)
    out.paste(Image.new("RGBA", mask.size, (255, 255, 255, 255)),
              (0, 0), mask)
    return out.resize((target_w, target_h), Image.LANCZOS)


# Shu-supplied logo + background (v1.7.9): transparent
# 'Rumble / 1 Beat 3 Chains' lettering (assets/rumble_logo.png)
# and the sun/dandelions/daisies/waves background
# (assets/rumble_background.jpg). Background cover-cropped,
# dimmed/desaturated under the dark plates, flipped per page
# for variety; logo stays bright in the MAIN title column.
ART_FLIP = {"bg_tiedye_main.png": False, "bg_tiedye_chain.png": True,
            "bg_tiedye_random.png": False, "bg_tiedye_blend.png": True,
            "bg_about.png": False}


def _art_bg(file, w=1238, h=593):
    art = Image.open(os.path.join(HERE, "assets",
                                  "rumble_background.jpg")).convert("RGB")
    # Cover-crop to the page aspect, centred vertically so the
    # sun (top) and dandelions (bottom) both stay in frame.
    scale = max(w / art.width, h / art.height)
    art = art.resize((round(art.width * scale),
                      round(art.height * scale)), Image.LANCZOS)
    x0 = (art.width - w) // 2
    y0 = (art.height - h) // 2
    bg = art.crop((x0, y0, x0 + w, y0 + h))
    if ART_FLIP[file]:
        bg = bg.transpose(Image.FLIP_LEFT_RIGHT)
    # dim + desaturate so cream labels/plates stay readable,
    # motif (sun/dandelions/daisies/waves) still recognisable
    grey = bg.convert("L").convert("RGB")
    bg = Image.blend(bg, grey, 0.35)
    bg = bg.point(lambda v: int(v * 0.55))
    return bg.convert("RGBA")


def _title_art(bg, x0, space_y0, space_y1):
    """MAIN title column: Shu's transparent Rumble logo at full
    brightness over the dimmed background, no plate/border -
    background art, not controls, and no Q-Link rectangle
    covers it. Vertically centred in its space (the span of
    the space above Level, bg y291-445)."""
    logo = Image.open(os.path.join(HERE, "assets",
                                   "rumble_logo.png")).convert("RGBA")
    logo = logo.crop(logo.getchannel("A").getbbox())
    logo = logo.resize((278, round(278 * logo.height / logo.width)),
                       Image.LANCZOS)
    y = space_y0 + (space_y1 - space_y0 - logo.height) // 2
    bg.alpha_composite(logo, (x0, y))


def _page_bg(file, cells):
    """Dimmed Shu-background motif with a dark rounded plate
    behind each control cell (cream labels/values need the
    plate to read)."""
    bg = _art_bg(file)
    plate = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(plate)
    if file == "bg_tiedye_main.png":
        # v1.8.3 MAIN: one tall plate per chain column
        # (ON/OFF + Amount + Duck) plus the Level plate under
        # the logo. Bg coords (screen minus 23,35).
        rects = [(-6, 287, 284, 579), (314, 287, 604, 579),
                 (634, 287, 924, 579), (954, 459, 1244, 578)]
        for x0, y0, x1, y1 in rects:
            d.rounded_rectangle([x0, y0, x1, y1], 18,
                                fill=(16, 8, 26, 218),
                                outline=(255, 243, 214, 90), width=2)
    else:
        for ax, ay in cells:
            x, y = ax - 23, ay - 35
            d.rounded_rectangle([x - 6, y - 6, x + 284, y + 113], 18,
                                fill=(16, 8, 26, 218),
                                outline=(255, 243, 214, 90), width=2)
    bg.alpha_composite(plate)
    if file == "bg_tiedye_main.png":
        # MAIN only: logo centred in the title-column space
        # above the Level plate (bg y291-445).
        _title_art(bg, 983 - 23, 291, 453)
    bg.convert("RGB").quantize(256, dither=Image.Dither.NONE).save(
        os.path.join(SKINS, file), optimize=True)


# --- v1.7.2 Atari pixel values (film strips) -----------------------
def _value_strip(file, texts, w=156, scale=3, colour=CREAM):
    """One frame per displayable value, EmuTOS pixel text scale 3
    (24x48 px/char), cream on transparent. Bound straight to the
    parameter: frame = round(normalised * (frames - 1))."""
    h = 16 * scale
    strip = Image.new("RGBA", (w, h * len(texts)), (0, 0, 0, 0))
    for i, text in enumerate(texts):
        tw = text_w(text, scale)
        frame = Image.new("RGBA", (max(w, tw), h), (0, 0, 0, 0))
        pixel_text(ImageDraw.Draw(frame), 0, 0, text, scale, colour)
        if frame.width != w:  # squeeze only (INDUSTRIAL)
            frame = frame.resize((w, h), Image.NEAREST)
        strip.paste(frame, (0, i * h))
    strip.save(os.path.join(SKINS, file), optimize=True)


def _db_texts(lo, hi):
    n = round((hi - lo) * 10)
    return [f"{lo + 0.1 * i:+.1f}DB" for i in range(n + 1)]


# v1.8.0 colours: duck curves match the chain bar colours;
# Drive Mode Soft/Hard/Fold get their own identity colours.
CHAIN_CURVE_COLOURS = {1: (62, 210, 196), 2: (154, 214, 154),
                       3: (127, 178, 232)}
DRIVE_MODE_COLOURS = {"soft": (62, 210, 196), "hard": (255, 80, 60),
                      "fold": (200, 110, 255)}
DRIVE_MODE_TINTS = {"SOFT": (170, 245, 235), "HARD": (255, 185, 160),
                    "FOLD": (232, 195, 255)}
# chain -> (Duck % parameter, Duck Shape parameter)
DUCK_PARAMS = {1: (5, 45), 2: (132, 133), 3: (134, 135)}
# Drive knob control name -> its Drive Mode parameter
DRIVE_MODE_PARAM = {"Drive": 24, "Chain 2 Drive": 29,
                    "Chain 3 Drive": 34}

# control name -> (parameter index, strip file, frames, width)
VALUE_MAP = {}
for _name, _p in [("Amount", 1), ("Tail", 2), ("Tone", 3), ("Drive", 4),
                  ("Duck", 5), ("Chain 2 Amount", 11), ("Chain 2 Tail", 12),
                  ("Chain 2 Tone", 13), ("Chain 2 Drive", 14),
                  ("Chain 3 Amount", 16), ("Chain 3 Tail", 17),
                  ("Chain 3 Tone", 18), ("Chain 3 Drive", 19),
                  ("Delay Amt", 21), ("Resonance", 23),
                  ("C2 Delay Amt", 26), ("C2 Resonance", 28),
                  ("C3 Delay Amt", 31), ("C3 Resonance", 33)]:
    VALUE_MAP[_name] = (_p, "val_pct.png", 101, 156)
for _name, _p in [("Level", 0), ("Punch Level", 43), ("Rumble Level", 44)]:
    VALUE_MAP[_name] = (_p, "val_db_level.png", 301, 168)
VALUE_MAP["Clip Gain"] = (46, "val_db_gain.png", 241, 168)
VALUE_MAP["Clip Ceiling"] = (47, "val_db_ceil.png", 181, 168)
VALUE_MAP["C2 Duck"] = (132, "val_pct.png", 101, 156)
VALUE_MAP["C3 Duck"] = (134, "val_pct.png", 101, 156)
VALUE_MAP["Sub Guard"] = (137, "val_pct.png", 101, 156)
for _name, _p in [("Delay Div", 20), ("C2 Delay Div", 25),
                  ("C3 Delay Div", 30)]:
    VALUE_MAP[_name] = (_p, "val_delay.png", 7, 156)
VALUE_MAP["Style"] = (35, "val_style.png", 6, 156)

TAIL_PARAMS = {1: 2, 2: 12, 3: 17}


def _tail_strip(chain, colour):
    """101-frame Tail decay trail bound directly to Tail %:
    short bright stub at 0%, long fading trail at 100%."""
    w, h = 122, 32
    strip = Image.new("RGBA", (w, h * 101), (0, 0, 0, 0))
    for tail in range(101):
        fr = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(fr)
        pixel_text(d, 0, 8, "TAIL", 1, colour)
        x0, x1, y = 38, w - 3, 16
        # faint full-length track
        d.line([(x0, y), (x1, y)], fill=(255, 243, 214, 55), width=2)
        frac = tail / 100.0
        length = 5 + frac * (x1 - x0 - 5)
        # decaying vertical ticks: height/alpha fall along trail;
        # decay rate itself relaxes as Tail rises.
        steps = max(2, int(length / 3))
        for i in range(steps + 1):
            t = i / steps if steps else 0
            x = x0 + t * length
            amp = math.exp(-t * (3.2 - 2.1 * frac))
            hh = 2 + 11 * amp
            alpha = int(70 + 185 * amp)
            d.line([(x, y - hh), (x, y + hh)],
                   fill=colour + (alpha,), width=2)
        d.ellipse([x0 - 3, y - 4, x0 + 3, y + 4],
                  fill=colour + (255,))
        strip.paste(fr, (0, tail * h))
    strip.save(os.path.join(SKINS, f"tail_ch{chain}.png"), optimize=True)



def make_images():
    # v1.7.2 value film strips (shared by every control of a kind).
    _value_strip("val_pct.png", [f"{i}%" for i in range(101)])
    _value_strip("val_db_level.png", _db_texts(-24, 6), w=168)
    _value_strip("val_db_gain.png", _db_texts(0, 24), w=168)
    _value_strip("val_db_ceil.png", _db_texts(-18, 0), w=168)
    _value_strip("val_delay.png",
                 ["OFF", "1/4", "1/8", "1/8D", "1/16", "1/16D", "1/32"])
    _value_strip("val_style.png",
                 ["ORBIT", "DEEP", "TIGHT", "HARD", "DUB", "INDUSTRIAL"])
    # Drive Mode colour coding (v1.8.0): Soft teal / Hard
    # red-orange / Fold purple value strips.
    for _mode, _col in DRIVE_MODE_COLOURS.items():
        _value_strip(f"val_pct_{_mode}.png",
                     [f"{i}%" for i in range(101)], colour=_col)
    # v1.7.1 tie-dye page backgrounds, dark plate per control cell.
    _page_bg("bg_tiedye_main.png", PAGE_CELLS["MAIN"])
    _page_bg("bg_tiedye_chain.png", PAGE_CELLS["CHAIN"])
    _page_bg("bg_tiedye_random.png", PAGE_CELLS["RANDOM"])
    _page_bg("bg_tiedye_blend.png", PAGE_CELLS["BLEND"])
    # ABOUT: motif only, no control plates (v1.7.13 - reusing the
    # MAIN background left its plates protruding under the panel).
    _page_bg("bg_about.png", PAGE_CELLS["ABOUT"])

    for name in ROW_COLOURS:
        _bar_image(name, 42, 156)
    Image.new("RGBA", (42, 156), (0, 0, 0, 0)).save(
        os.path.join(SKINS, "bar_off.png"))
    # Right-hand vertical meters (segmented fills).
    Image.new("RGB", (42, 176), (10, 20, 28)).save(
        os.path.join(SKINS, "vm_off.png"))
    for name in ("dry", "all", "ch1", "ch2", "ch3", "gr", "ch1g"):
        front, side, top = ROW_COLOURS[name]
        img = Image.new("RGB", (42, 176), front)
        d = ImageDraw.Draw(img)
        d.rectangle([32, 0, 41, 175], fill=side)
        for y in range(0, 176, 18):
            d.line([(0, y), (41, y)], fill=(4, 34, 43), width=3)
        img.save(os.path.join(SKINS, f"vm_{name}.png"))

    # Sub Guard GR meter (v1.9.0): horizontal segmented fill,
    # amber into red. Display only - no knob/focus affordance.
    for _name, _fill in (("sub_guard_meter_off.png", None),
                         ("sub_guard_meter_on.png", (255, 170, 40))):
        img = Image.new("RGB", (220, 28), (10, 20, 28))
        d = ImageDraw.Draw(img)
        if _fill:
            d.rectangle([0, 0, 219, 27], fill=_fill)
            d.rectangle([160, 0, 219, 27], fill=(255, 80, 60))
        for x in range(0, 220, 20):
            d.line([(x, 0), (x, 27)], fill=(4, 34, 43), width=3)
        d.rectangle([0, 0, 219, 27], outline=(255, 243, 214), width=2)
        img.save(os.path.join(SKINS, _name))
    label_image("SUB GR", 156)
    _strip_panel("strip_main.png", 216, ["dry", "ch1", "ch2", "ch3"],
                 ["dry", "all", "gr"])
    for n in (1, 2, 3):
        _strip_panel(f"strip_chain{n}.png", 150,
                     ["dry", "all", f"ch{n}"],
                     ["dry", "all", f"ch{n}", "gr"])
    for page in ("random", "blend"):
        _strip_panel(f"strip_{page}.png", 216,
                     ["dry", "ch1", "ch2", "ch3"], ["dry", "all", "gr"])
    # One duck curve strip per chain per shape, coloured like
    # the chain's bars (v1.8.0). Old single-curve strips go.
    for chain, colour in CHAIN_CURVE_COLOURS.items():
        for shape, name in enumerate(("pump", "smooth", "tight")):
            _curve_strip(f"curve_ch{chain}_{name}.png", shape, colour)
    for name in ("pump", "smooth", "tight"):
        old = os.path.join(SKINS, f"curve_{name}.png")
        if os.path.isfile(old):
            os.remove(old)
    _chain_dot()
    # MAIN per-chain state badges (v1.8.0): dark plate, shape
    # word in chain colour, drive-mode word + mini drive meter
    # in mode colour. Words squeezed to badge width if needed.
    img = Image.new("RGBA", (396, 32), (0, 0, 0, 0))
    ImageDraw.Draw(img).rounded_rectangle(
        [0, 0, 395, 31], 8, fill=(8, 20, 28, 225),
        outline=(255, 243, 214, 110), width=2)
    img.save(os.path.join(SKINS, "badge_plate.png"))
    for chain, colour in CHAIN_CURVE_COLOURS.items():
        for shape in ("PUMP", "SMOOTH", "TIGHT"):
            text = f"CH{chain} {shape}"
            fr = Image.new("RGBA", (max(118, text_w(text)), 32),
                           (0, 0, 0, 0))
            pixel_text(ImageDraw.Draw(fr), 0, 0, text, 2, colour)
            if fr.width != 118:
                fr = fr.resize((118, 32), Image.NEAREST)
            fr.save(os.path.join(
                SKINS, f"badge_ch{chain}_{shape.lower()}.png"))
    for mode, col in DRIVE_MODE_COLOURS.items():
        fr = Image.new("RGBA", (64, 32), (0, 0, 0, 0))
        pixel_text(ImageDraw.Draw(fr), 0, 0, mode.upper(), 2, col)
        fr.save(os.path.join(SKINS, f"badge_{mode}.png"))
        Image.new("RGB", (78, 14), col).save(
            os.path.join(SKINS, f"drive_meter_{mode}.png"))
    Image.new("RGB", (78, 14), (10, 20, 28)).save(
        os.path.join(SKINS, "drive_meter_off.png"))
    for chain, colour in CHAIN_CURVE_COLOURS.items():
        _tail_strip(chain, colour)

    # Modern controls: orange knobs, pink Duck, cream Level,
    # yellow ON toggle, orange/pink segment buttons.
    _knob_strip("knob_uni.png", (255, 122, 0))
    _knob_strip("knob_pink.png", (255, 64, 150))
    _knob_strip("knob_cream.png", CREAM)
    for file, fill, text, tc in [("toggle_on.png", (255, 193, 37), "ON", (24, 8, 24)),
                                 ("toggle_off.png", (44, 28, 52), "OFF", CREAM)]:
        img = Image.new("RGBA", (84, 68), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.ellipse([8, 2, 76, 66], fill=fill + (255,))
        pixel_text(d, 42 - text_w(text) // 2, 18, text, 2, tc)
        img.save(os.path.join(SKINS, file))
    # MAIN pill toggles (v1.8.4): wide rounded-rectangle,
    # LED dot + ON/OFF text in the chain colour. The circular
    # toggle_on/off above stay on the CHAIN pages.
    for chain, colour in CHAIN_CURVE_COLOURS.items():
        for state, text in ((True, "ON"), (False, "OFF")):
            img = Image.new("RGBA", (112, 40), (0, 0, 0, 0))
            d = ImageDraw.Draw(img)
            if state:
                fill = tuple(int(c * 0.28) for c in colour)
                outline, led, tc = colour, colour, CREAM
            else:
                fill = (34, 26, 40)
                outline = tuple(int(c * 0.45) for c in colour)
                led, tc = (92, 84, 100), (168, 156, 170)
            d.rounded_rectangle([1, 1, 110, 38], 19,
                                fill=fill + (255,),
                                outline=outline + (255,), width=3)
            if state:
                d.ellipse([11, 10, 31, 30],
                          fill=tuple(min(255, c + 70) for c in colour) + (70,))
            d.ellipse([15, 14, 27, 26], fill=led + (255,))
            pixel_text(d, 40, 4, text, 2, tc)
            img.save(os.path.join(
                SKINS, f"toggle_ch{chain}_{text.lower()}.png"))
    for file, fill in [("seg3_on.png", (255, 122, 0)),
                       ("seg3_on_pink.png", (255, 64, 150)),
                       ("seg3_off.png", (44, 28, 52))]:
        img = Image.new("RGBA", (77, 56), (0, 0, 0, 0))
        ImageDraw.Draw(img).rounded_rectangle(
            [0, 0, 76, 55], 10, fill=fill + (255,))
        img.save(os.path.join(SKINS, file))
    # Drive Mode segments: bright fill when on, dark tint with
    # a coloured outline when off, so the mode reads by colour
    # even before it is selected.
    for mode, col in DRIVE_MODE_COLOURS.items():
        img = Image.new("RGBA", (77, 56), (0, 0, 0, 0))
        ImageDraw.Draw(img).rounded_rectangle(
            [0, 0, 76, 55], 10, fill=col + (255,))
        img.save(os.path.join(SKINS, f"seg3_on_{mode}.png"))
        dark = tuple(int(c * 0.22) for c in col)
        img = Image.new("RGBA", (77, 56), (0, 0, 0, 0))
        ImageDraw.Draw(img).rounded_rectangle(
            [1, 1, 75, 54], 10, fill=dark + (255,),
            outline=col + (255,), width=3)
        img.save(os.path.join(SKINS, f"seg3_off_{mode}.png"))


# --- v1.6.4 dumb round daisy over swaying psychedelic ground ---
# Original artwork in a vibrant 60s/70s flower-power direction:
# fat round simple daisy petals over flowing wavy concentric
# bands that sway like a psychedelic poster, plain peace-sign
# centre. Bold shapes + thick dark outlines read at 64 px.
NEON = [(255, 45, 149), (255, 122, 0), (255, 214, 0), (120, 230, 60),
        (0, 229, 255), (150, 60, 255), (255, 80, 80), (0, 220, 180)]
ICON_INK = (24, 0, 56)
ICON_CREAM = (255, 243, 196)


def _round_petal(draw, cx, cy, angle, r_mid, a, b, fill, outline,
                 outline_w, dot=None):
    """One dumb round daisy petal: a plain fat ellipse pointing
    outward, no point and no swirl - the simple 60s flower-power
    shape. `a` is the radial radius, `b` the tangential one, so
    b close to a reads almost circular. Optional cream dot near
    the tip instead of any stripe."""
    px, py = math.cos(angle), math.sin(angle)
    nx, ny = -py, px
    mx, my = cx + px * r_mid, cy + py * r_mid
    pts = []
    for k in range(73):
        t = math.radians(k * 5)
        pts.append((mx + px * a * math.cos(t) + nx * b * math.sin(t),
                    my + py * a * math.cos(t) + ny * b * math.sin(t)))
    draw.polygon(pts, fill=fill + (255,), outline=outline + (255,),
                 width=outline_w)
    if dot:
        dx, dy = cx + px * (r_mid + a * 0.45), cy + py * (r_mid + a * 0.45)
        rr = b * 0.22
        draw.ellipse([dx - rr, dy - rr, dx + rr, dy + rr],
                     fill=dot + (255,))

def rumble_icon(size=512):
    """Recomposed square icon artwork (assets/icon_art.webp,
    1600x1600) used as-is,
    no crop. ABOUT main art stays assets/about_art.png."""
    art = Image.open(os.path.join(HERE, "assets", "icon_art.webp"))
    return art.convert("RGBA").resize((size, size), Image.LANCZOS)

def make_icon_files():
    icon = rumble_icon(512)
    icon.save(os.path.join(SKINS, "rumble_icon.png"))
    rumble_icon(1024).save(os.path.join(HERE, "rumble_icon_preview.png"))
    bdir = os.path.join(HERE, "browser_images")
    os.makedirs(bdir, exist_ok=True)
    icon.resize((64, 64), Image.LANCZOS).save(
        os.path.join(bdir, "trackedit.png"))
    tile = Image.new("RGB", (270, 110), (90, 0, 80))
    tile.paste(icon.resize((104, 104), Image.LANCZOS), (4, 3),
               icon.resize((104, 104), Image.LANCZOS))
    d = ImageDraw.Draw(tile)
    pixel_text(d, 116, 22, "RUMBLE", 3, LABEL_COLOUR)
    pixel_text(d, 116, 76, "KICK", 2, TAIL_C)
    tile.save(os.path.join(bdir, "soundsmode.png"))


def about_panel():
    """ABOUT: Shu's psychedelic artwork left, LCD info column right
    with big canonical logo and Atari pixel text."""
    # Entire plugin visible area (1280x628 at 0,0),
    # Spectrogram-style: art large at left, info column
    # right, no margin, no background layer behind it.
    img = Image.new("RGBA", (1280, 628), LCD + (255,))
    d = ImageDraw.Draw(img)
    art = Image.open(os.path.join(HERE, "assets", "about_art.png")).convert("RGB")
    # Cover-crop art into the left 802x628 (keeps woman + wave + flowers)
    scale = max(802 / art.width, 628 / art.height)
    art = art.resize((round(art.width * scale), round(art.height * scale)),
                     Image.LANCZOS)
    x0 = (art.width - 802) // 2
    y0 = (art.height - 628) // 2
    img.paste(art.crop((x0, y0, x0 + 802, y0 + 628)), (0, 0))
    d.rectangle([802, 0, 808, 628], fill=INK + (255,))
    logo = Image.open(os.path.join(HERE, "assets", "logo.png")).convert("RGBA")
    logo = logo.resize((200, int(200 * logo.height / logo.width)),
                       Image.LANCZOS)
    img.paste(logo, (941, 28), logo)
    # Shu's Rumble logo under the CuckooParrot mark.
    rlogo = Image.open(os.path.join(HERE, "assets",
                                    "rumble_logo.png")).convert("RGBA")
    rlogo = rlogo.crop(rlogo.getchannel("A").getbbox())
    rlogo = rlogo.resize((442, round(442 * rlogo.height / rlogo.width)),
                         Image.LANCZOS)
    img.alpha_composite(rlogo, (820, 244))
    x = 830
    pixel_text(d, x, 490, "VERSION 1.9.3", 2, INK)
    pixel_text(d, x, 530, "BY CUCKOOPARROT", 2, INK)
    pixel_text(d, x, 570, "& MUSEY", 2, INK)
    # site line right-aligned under the credit block
    pixel_text(d, 1248 - text_w("CUCKOOPARROT.COM", 2), 570,
               "CUCKOOPARROT.COM", 2, (170, 80, 20))
    img.save(os.path.join(SKINS, "about_panel.png"))
    return "about_panel.png"

# --- TUI entries -----------------------------------------------------
def bounds(x, y, w, h):
    return {"version": 1, "acceptsHWFocus": "No",
            "showWhenDataModelInvalid": "Hide", "whenVisible": "Always",
            "boundsType": "Absolute", "bounds": f"{x:g} {y:g} {w:g} {h:g}"}


def entry(name, type_, data, x, y, w, h):
    return {"version": 2,
            "componentData": {"version": 1, "name": name, "type": type_,
                              "data": data},
            "handle remapping": {"version": 1, "map": []},
            "bounds": bounds(x, y, w, h)}


def image(name, file, x, y, w, h, frames=None, param=None,
          invalidating=None):
    data = {"version": 2, "imageType": "FilmStrip" if frames else "Regular",
            "colour": "0", "image": file}
    if frames:
        data["numFrames"] = frames
        data["handleName"] = f"Parameter {param}"
    e = entry(name, "Image", data, x, y, w, h)
    if invalidating:
        e["bounds"]["version"] = 2
        e["bounds"]["additionalInvalidatingHandles"] = invalidating
    return e


def _curve_entries(y, h, chains=(1, 2, 3)):
    """One curve strip per chain per Duck Shape (v1.8.0), each
    bound directly to that chain's Duck % parameter (101 frames
    = 0..100 %) and shown only while that chain's Duck Shape is
    at that step. Coloured like the chain's bars, drawn chain
    1 first so chain 3 sits in front, like the bar rows."""
    out = []
    for chain in chains:
        duck_param, shape_param = DUCK_PARAMS[chain]
        for shape, name in enumerate(("pump", "smooth", "tight")):
            out.append(image(
                f"viz curve ch{chain} {name}",
                f"curve_ch{chain}_{name}.png",
                35, y, 970, h, frames=101, param=duck_param,
                invalidating=[f"IndexedEnabling/{shape}/3/"
                              f"Parameter {shape_param}"]))
    return out


def meter(name, param, off, on, x, y, w, h, direction="Right",
          invalidating=None):
    e = entry(name, "Meter", {
        "version": 3, "direction": direction, "invert": False,
        "inactiveImage": off, "peakImage": on, "rmsImage": on,
        "peakHandle": f"Parameter {param}",
        "rmsHandle": f"Parameter {param}",
        "peakHoldHandle": f"Parameter {param}",
        "peakHoldSize": 3, "peakHoldColour": "ffffffff",
    }, x, y, w, h)
    if invalidating:
        e["bounds"]["version"] = 2
        e["bounds"]["additionalInvalidatingHandles"] = invalidating
    return e


# --- v1.6.1 Atari control labels -------------------------------------
LABEL_COLOUR = (255, 232, 190)
# Short forms so every name fits its cell at unified scale 2.
SHORT = {
    "Amount": "CH1 AMT", "Chain 2 Amount": "CH2 AMT",
    "Chain 3 Amount": "CH3 AMT",
    "Chain 1 On": "CH1 ON", "Chain 2 On": "CH2 ON", "Chain 3 On": "CH3 ON",
    "Chain 2 Tail": "CH2 TAIL", "Chain 2 Tone": "CH2 TONE",
    "Chain 2 Drive": "CH2 DRIVE", "Chain 3 Tail": "CH3 TAIL",
    "Chain 3 Tone": "CH3 TONE", "Chain 3 Drive": "CH3 DRIVE",
    "C2 Resonance": "RESONANCE", "C3 Resonance": "RESONANCE",
    "C2 Filter": "FILTER", "C3 Filter": "FILTER",
    "C2 Drive Mode": "DRIVE MODE", "C3 Drive Mode": "DRIVE MODE",
    "C2 Delay Div": "DELAY DIV", "C3 Delay Div": "DELAY DIV",
    "C2 Duck": "CH2 DUCK", "C3 Duck": "CH3 DUCK",
    "C2 Duck Shape": "CH2 DUCK SHAPE",
    "C3 Duck Shape": "CH3 DUCK SHAPE",
    "C2 Delay Amt": "DELAY AMT", "C3 Delay Amt": "DELAY AMT",
    "Generate All": "GEN ALL", "Punch Level": "PUNCH LVL",
    "Rumble Level": "RUMBLE LVL", "Clip Ceiling": "CLIP CEIL",
}
ABOUT_LINES = [["RUMBLE 1.9.3"], ["BY CUCKOOPARROT", "& MUSEY"],
               ["CUCKOOPARROT.COM"], ["DRY PUNCH + 3", "DUCKED LOW TAILS."],
               ["FONT: EMUTOS (GPL)."]]


def slug(text):
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


def label_image(text, w, colour=LABEL_COLOUR, suffix=""):
    """Pixel label, scale 2, squeezed horizontally only if needed."""
    img = Image.new("RGBA", (max(w, text_w(text.upper())), 32), (0, 0, 0, 0))
    pixel_text(ImageDraw.Draw(img), 0, 0, text.upper(), 2, colour)
    if img.width != w:
        img = img.resize((w, 32), Image.NEAREST)
    name = f"atari_{slug(text)}_{w}{suffix}.png"
    img.save(os.path.join(SKINS, name))
    return name


def seg_image(text, colour=(255, 243, 214)):
    img = Image.new("RGBA", (max(77, text_w(text.upper())), 32), (0, 0, 0, 0))
    x = (img.width - text_w(text.upper())) // 2
    d = ImageDraw.Draw(img)
    pixel_text(d, x + 2, 2, text.upper(), 2, (24, 8, 24))
    pixel_text(d, x, 0, text.upper(), 2, colour)
    if img.width != 77:
        img = img.resize((77, 32), Image.NEAREST)
    name = f"atari_seg_{slug(text)}.png"
    img.save(os.path.join(SKINS, name))
    return name


def about_image(i):
    img = Image.new("RGBA", (278, 107), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for j, line in enumerate(ABOUT_LINES[i]):
        pixel_text(d, 8, 8 + j * 40, line, 2, LABEL_COLOUR)
    name = f"atari_about_{i}.png"
    img.save(os.path.join(SKINS, name))
    return name


# name-label geometry inside each composite control (x, y, w)
NAME_GEOM = {"knobUni": (110, 8, 156), "knobUniMenu": (110, 8, 156),
             "knobPink": (110, 8, 156), "knobCream": (110, 8, 156),
             "toggle": (15, 8, 170), "toggleSmall": (15, 6, 170), "radio3": (15, 2, 248),
             "radio3Pink": (15, 2, 248), "radio3Drive": (15, 2, 248)}


def atari_labels(tui):
    # Drop the dynamic Titillium name label from every definition;
    # the value label stays.
    for d in tui["pageData"]["componentDefinitions"]["localComponentDefinitions"]:
        v = d["value"]
        if isinstance(v, dict) and "componentsData" in v:
            # v1.7.2: value labels go too - values are pixel film
            # strips on the tabs (toggle ON/OFF is in its image).
            v["componentsData"][:] = [
                c for c in v["componentsData"]
                if not (c["componentData"]["name"] in ("name", "value")
                        and c["componentData"]["type"] == "Label")]
    for tab in tui["pageData"]["tabs"]:
        comps = tab["componentDefinition"]["componentsData"]
        comps[:] = [c for c in comps
                    if not c["componentData"]["name"].startswith("atari ")
                    and not c["componentData"]["name"].endswith(" tap atari")]
        # (value strips are "atari value ..." - dropped above and
        # re-added below at the control's current position)
        under, out, radio_labels = [], [], []
        for c in comps:
            cd = c["componentData"]
            x, y, w, h = [float(v) for v in c["bounds"]["bounds"].split()]
            if cd["type"] in NAME_GEOM:
                dx, dy, lw = NAME_GEOM[cd["type"]]
                # MAIN/CHAIN1 Duck is chain 1's (v1.8.0; BLEND removed v1.9.1),
                # not a master - say so on the label.
                text = {"Duck": "CH1 DUCK",
                        "Duck Shape": "CH1 DUCK SHAPE"}.get(
                            cd["name"], SHORT.get(cd["name"], cd["name"]))
                # Radio name labels must draw OVER the radio
                # composite (under it they were hidden).
                label_sink = radio_labels if cd["type"].startswith(
                    "radio") else under
                if cd["name"] in DRIVE_MODE_PARAM:
                    # DRIVE label + value follow Drive Mode colour
                    # (Soft teal / Hard red-orange / Fold purple):
                    # one gated copy per mode.
                    mode_param = DRIVE_MODE_PARAM[cd["name"]]
                    param, _, frames, vw = VALUE_MAP[cd["name"]]
                    for mi, (mode, col) in enumerate(
                            DRIVE_MODE_COLOURS.items()):
                        gate = [f"IndexedEnabling/{mi}/3/"
                                f"Parameter {mode_param}"]
                        under.append(image(
                            f"atari label {cd['name']}",
                            label_image(text, lw, col, f"_{mode}"),
                            x + dx, y + dy, lw, 32, invalidating=gate))
                        under.append(image(
                            f"atari value {cd['name']}",
                            f"val_pct_{mode}.png",
                            x + 110, y + 48, vw, 48,
                            frames=frames, param=param,
                            invalidating=gate))
                else:
                    label_sink.append(image(f"atari label {cd['name']}",
                                            label_image(text, lw),
                                            x + dx, y + dy, lw, 32))
                    if cd["name"] in VALUE_MAP:
                        param, file, frames, vw = VALUE_MAP[cd["name"]]
                        under.append(image(f"atari value {cd['name']}",
                                           file, x + 110, y + 48, vw, 48,
                                           frames=frames, param=param))
                out.append(c)
            elif cd["type"] == "Label" and " seg " in cd["name"]:
                pass  # replaced by synthesised pixel seg labels below
            elif cd["type"] == "Label" and tab["tabName"] == "ABOUT":
                pass  # replaced by synthesised pixel ABOUT below
            else:
                out.append(c)
        # Re-synthesise segment / ABOUT labels on re-runs (the
        # original Titillium labels were replaced on first run).
        names = [c["componentData"]["name"] for c in out]
        seg_texts = {"Filter": ["LP", "HP", "BP"],
                     "Drive Mode": ["SOFT", "HARD", "FOLD"],
                     "Duck Shape": ["PUMP", "SMOOTH", "TIGHT"]}
        extra = list(radio_labels)
        for c in out:
            cd = c["componentData"]
            base = re.sub(r"^C[23] ", "", cd["name"])
            if cd["type"].startswith("radio") and base in seg_texts:
                x, y = [float(v) for v in c["bounds"]["bounds"].split()][:2]
                for i, text in enumerate(seg_texts[base]):
                    tint = DRIVE_MODE_TINTS.get(text, (255, 243, 214)) \
                        if base == "Drive Mode" else (255, 243, 214)
                    extra.append(image(f"atari seg {text}",
                                       seg_image(text, tint),
                                       x + 15 + i * 85, y + 56, 77, 32))
        if tab["tabName"] == "ABOUT":
            # Full visible-area panel (v1.8.5): 1280x628 at
            # 0,0, no margin, nothing peeking around it.
            extra.append(image("atari about panel", about_panel(),
                               0, 0, 1280, 628))
        # Segment labels draw over the radio buttons; re-add the
        # transparent tap buttons after them so taps still land.
        taps = []
        for c in out:
            if c["componentData"]["name"].endswith(" tap"):
                t = copy.deepcopy(c)
                t["componentData"]["name"] += " atari"
                taps.append(t)
        tab["componentDefinition"]["componentsData"] = \
            under + out + extra + taps


def enlarge_text(node):
    """Minimum text size 26 px everywhere (values stay 30)."""
    if isinstance(node, dict):
        font = node.get("font")
        if isinstance(font, dict) and font.get("height", 99) < 26:
            font["height"] = 26.0
        for v in node.values():
            enlarge_text(v)
    elif isinstance(node, list):
        for v in node:
            enlarge_text(v)


# --- v1.7.0 layout ---------------------------------------------------
# Display parameter indices (see src/Rumble.cpp; appended, permanent).
P_DRY_M, P_ALL_M, P_GR_M = 6, 7, 8
P_WAVE_DRY, P_WAVE_ALL, P_WAVE_CH = 48, 64, 80
P_CHAIN_M = 128


def _bounds_of(c):
    return [float(v) for v in c["bounds"]["bounds"].split()]


def _set_pos(c, x, y):
    _, _, w, h = _bounds_of(c)
    c["bounds"]["bounds"] = f"{x:g} {y:g} {w:g} {h:g}"


def _clone_control(tab, src_tab, name, x, y):
    """Copy a control (+ its tap buttons) from another tab if absent."""
    comps = tab["componentDefinition"]["componentsData"]
    if any(c["componentData"]["name"] == name for c in comps):
        return
    for c in src_tab["componentDefinition"]["componentsData"]:
        n = c["componentData"]["name"]
        if n == name or n.startswith(name + " seg ") \
                or n == f"atari value {name}":
            t = copy.deepcopy(c)
            cx, cy, _, _ = _bounds_of(t)
            # source control origin: find it for the delta
            src = next(s for s in src_tab["componentDefinition"]["componentsData"]
                       if s["componentData"]["name"] == name)
            sx, sy, _, _ = _bounds_of(src)
            _set_pos(t, cx - sx + x, cy - sy + y)
            comps.append(t)


def _ensure_sub_guard(tab):
    """BLEND Sub Guard knob (v1.9.0): clone the Clip Ceiling knob
    into the centred bottom-middle cell and remap it to appended
    parameter 137. Idempotent; a TUI regenerated from ui.json
    already has the control and is left alone."""
    comps = tab["componentDefinition"]["componentsData"]
    if any(c["componentData"]["name"] == "Sub Guard" for c in comps):
        return
    src = next(c for c in comps
               if c["componentData"]["name"] == "Clip Ceiling")
    t = copy.deepcopy(src)
    t["componentData"]["name"] = "Sub Guard"
    for m in t.get("handle remapping", {}).get("map", []):
        if m.get("key") == "Data":
            m["value"] = "Parameter 137"
    _set_pos(t, 503, 492)
    comps.append(t)


def _badge_entries(y, chains=(1, 2, 3)):
    """State badges in the legend row below the graph: per
    chain, Duck Shape word (chain colour, gated by Duck
    Shape), Drive Mode word + Drive amount mini-meter (mode
    colour, gated by Drive Mode), and a Tail decay trail
    (chain colour, bound directly to Tail %)."""
    out = []
    drive_param = {1: 4, 2: 14, 3: 19}
    mode_param = {1: 24, 2: 29, 3: 34}
    for chain in chains:
        x = 23 + (chain - 1) * 410
        out.append(image(f"viz badge plate {chain}", "badge_plate.png",
                         x, y, 396, 32))
        _, shape_param = DUCK_PARAMS[chain]
        for si, shape in enumerate(("pump", "smooth", "tight")):
            out.append(image(
                f"viz badge ch{chain} {shape}",
                f"badge_ch{chain}_{shape}.png", x + 8, y, 118, 32,
                invalidating=[f"IndexedEnabling/{si}/3/"
                              f"Parameter {shape_param}"]))
        for mi, mode in enumerate(DRIVE_MODE_COLOURS):
            gate = [f"IndexedEnabling/{mi}/3/"
                    f"Parameter {mode_param[chain]}"]
            out.append(image(f"viz badge ch{chain} {mode}",
                             f"badge_{mode}.png", x + 130, y, 64, 32,
                             invalidating=gate))
            out.append(meter(f"viz badge ch{chain} drive {mode}",
                             drive_param[chain], "drive_meter_off.png",
                             f"drive_meter_{mode}.png",
                             x + 198, y + 9, 62, 14, "Right",
                             invalidating=gate))
        out.append(image(f"viz badge ch{chain} tail",
                         f"tail_ch{chain}.png", x + 266, y, 122, 32,
                         frames=101, param=TAIL_PARAMS[chain]))
    return out


def _strip_entries(page):
    """Visual strip: panel, layered bars back-to-front, duck
    curve, right meters. Resident on every control page.
    MAIN (tall) / RANDOM / BLEND rows dry/CH1/CH2/CH3;
    CHAIN rows dry/ALL/CHn."""
    out = []
    if page == "MAIN":
        out.append(image("viz panel", "strip_main.png", 23, 45, 1238, 216))
        rows = [("dry", P_WAVE_DRY, 0, 0), ("ch1", P_WAVE_CH, 8, 12),
                ("ch2", P_WAVE_CH + 16, 16, 24), ("ch3", P_WAVE_CH + 32, 24, 36)]
        for name, base, dx, dy in rows:
            for c in range(16):
                out.append(meter(f"viz {name} {c}", base + c, "bar_off.png",
                                 f"bar_{name}.png", 45 + c * 56 + dx,
                                 83 + dy, 42, 140, "Up"))
        out += _curve_entries(80, 176)
        for i, (name, param) in enumerate(
                [("dry", P_DRY_M), ("all", P_ALL_M), ("gr", P_GR_M)]):
            out.append(meter(f"viz meter {name}", param, "vm_off.png",
                             f"vm_{name}.png", 1052 + i * 66, 88, 42, 160, "Up"))
        out += _badge_entries(273)  # legend row below the graph
    elif page.startswith("CHAIN"):
        n = int(page[-1])
        out.append(image("viz panel", f"strip_chain{n}.png", 23, 45, 1238, 150))
        rows = [("dry", P_WAVE_DRY, 0, 0), ("all", P_WAVE_ALL, 10, 10),
                ("ch1g" if n == 1 else f"ch{n}", P_WAVE_CH + (n - 1) * 16, 20, 20)]
        for name, base, dx, dy in rows:
            for c in range(16):
                out.append(meter(f"viz {name} {c}", base + c, "bar_off.png",
                                 f"bar_{name}.png", 45 + c * 56 + dx,
                                 82 + dy, 42, 96, "Up"))
        out += _curve_entries(82, 108, chains=(n,))
        for i, (name, param) in enumerate(
                [("dry", P_DRY_M), ("all", P_ALL_M),
                 (("ch1g" if n == 1 else f"ch{n}"), P_CHAIN_M + n - 1),
                 ("gr", P_GR_M)]):
            out.append(meter(f"viz meter {name}", param, "vm_off.png",
                             f"vm_{name}.png", 1044 + i * 52, 88, 42, 96, "Up"))
        out += _badge_entries(201, chains=(n,))
    else:  # RANDOM / BLEND: same tall strip geometry as MAIN
        out.append(image("viz panel", f"strip_{page.lower()}.png",
                         23, 45, 1238, 216))
        rows = [("dry", P_WAVE_DRY, 0, 0), ("ch1", P_WAVE_CH, 8, 12),
                ("ch2", P_WAVE_CH + 16, 16, 24), ("ch3", P_WAVE_CH + 32, 24, 36)]
        for name, base, dx, dy in rows:
            for c in range(16):
                out.append(meter(f"viz {name} {c}", base + c, "bar_off.png",
                                 f"bar_{name}.png", 45 + c * 56 + dx,
                                 83 + dy, 42, 140, "Up"))
        out += _curve_entries(80, 176)
        for i, (name, param) in enumerate(
                [("dry", P_DRY_M), ("all", P_ALL_M), ("gr", P_GR_M)]):
            out.append(meter(f"viz meter {name}", param, "vm_off.png",
                             f"vm_{name}.png", 1052 + i * 66, 88, 42, 160, "Up"))
        out += _badge_entries(273)  # legend row below the graph
    return out


def ensure_replacement_strings(tui):
    """Choice/bool display strings for the appended per-chain
    Duck parameters (v1.8.0); without them the radio tap
    buttons select nothing."""
    rs = tui["pageData"].setdefault("replacementStrings", [])
    have = {r["key"] for r in rs}
    for key, value in [("Parameter 133", ["Pump", "Smooth", "Tight"]),
                       ("Parameter 135", ["Pump", "Smooth", "Tight"]),
                       ("Parameter 136", ["Off", "On"])]:
        if key not in have:
            rs.append({"key": key, "value": value})


def rename_chain_duck(tui):
    """CHAIN2/3 Duck controls become C2/C3 Duck + Duck Shape
    bound to the appended per-chain parameters (v1.8.0).
    Idempotent: already-renamed controls are left alone, and a
    TUI regenerated from ui.json already has the new names."""
    for tab in tui["pageData"]["tabs"]:
        if tab["tabName"] not in ("CHAIN2", "CHAIN3"):
            continue
        n = tab["tabName"][-1]
        duck_param, shape_param = DUCK_PARAMS[int(n)]
        for c in tab["componentDefinition"]["componentsData"]:
            cd = c["componentData"]
            name = cd["name"]
            new = None
            if name == "Duck" or name.startswith(
                    ("atari label Duck", "atari value Duck")) \
                    and "Shape" not in name:
                new = name.replace("Duck", f"C{n} Duck", 1)
                param = duck_param
            elif name == "Duck Shape" or name.startswith(
                    ("Duck Shape seg", "atari label Duck Shape",
                     "atari value Duck Shape")):
                new = name.replace("Duck Shape", f"C{n} Duck Shape", 1)
                param = shape_param
            if new is None:
                continue
            cd["name"] = new
            for m in c.get("handle remapping", {}).get("map", []):
                if m.get("key") == "Data":
                    m["value"] = f"Parameter {param}"


def modern_layout(tui):
    tabs = {t["tabName"]: t for t in tui["pageData"]["tabs"]}
    # Definitions: pink Duck knob, cream Level knob, pink segments.
    defs = tui["pageData"]["componentDefinitions"]["localComponentDefinitions"]
    def ensure_def(key, src_key, **swaps):
        if any(d["key"] == key for d in defs):
            return
        src = next(d for d in defs if d["key"] == src_key)
        d = copy.deepcopy(src)
        d["key"] = key
        blob = json.dumps(d)
        for a, b in swaps.items():
            blob = blob.replace(a, b)
        defs.append(json.loads(blob))
    ensure_def("knobPink", "knobUni", **{"knob_uni.png": "knob_pink.png"})
    ensure_def("knobCream", "knobUni", **{"knob_uni.png": "knob_cream.png"})
    ensure_def("radio3Pink", "radio3", **{"seg3_on.png": "seg3_on_pink.png"})
    ensure_def("radio3Drive", "radio3")
    # Compact ON/OFF toggle for the MAIN chain columns (v1.8.3):
    # same images, button squeezed into a 44 px strip.
    ensure_def("toggleSmall", "toggle")
    for chain in (1, 2, 3):
        ensure_def(f"togglePill{chain}", "toggle",
                   **{"toggle_on.png": f"toggle_ch{chain}_on.png",
                      "toggle_off.png": f"toggle_ch{chain}_off.png"})
    for d in defs:
        if d["key"] == "toggleSmall" or d["key"].startswith("togglePill"):
            for comp in d["value"]["componentsData"]:
                if comp["componentData"]["name"] == "focus":
                    comp["bounds"]["bounds"] = "0 0 278 44"
                elif comp["componentData"]["name"] == "toggle":
                    comp["bounds"]["bounds"] = "158 2 112 40"
    # Drive Mode segments are colour-coded per segment (v1.8.0):
    # Soft teal / Hard red-orange / Fold purple, on and off.
    for d in defs:
        if d["key"] == "radio3Drive":
            modes = list(DRIVE_MODE_COLOURS)
            for comp in d["value"]["componentsData"]:
                cd = comp["componentData"]
                if cd["type"] == "Button":
                    mode = modes[cd["data"]["buttonId"]]
                    cd["data"]["onImage"] = f"seg3_on_{mode}.png"
                    cd["data"]["offImage"] = f"seg3_off_{mode}.png"
    # Cream values, orange focus, dark page/overlay backgrounds.
    blob = json.dumps(tui)
    blob = blob.replace('"colour": "ffffffff"', '"colour": "ffffe8be"')
    blob = blob.replace('"outlineColour": "ff37c8d9"',
                        '"outlineColour": "ffff7a00"')
    blob = blob.replace('"colour": "ff14181a"', '"colour": "ff120a14"')
    tui.clear()
    tui.update(json.loads(blob))
    tabs = {t["tabName"]: t for t in tui["pageData"]["tabs"]}

    # MAIN performance columns (v1.8.3, also declared in
    # ui.json; cloning keeps make_skin idempotent on the
    # already-generated skins/TUI.json): per chain ON/OFF,
    # Amount, Duck. Duck Shape leaves MAIN (CHAIN pages and
    # the legend badges carry it).
    for n in (1, 2, 3):
        _clone_control(tabs["MAIN"], tabs[f"CHAIN{n}"],
                       f"Chain {n} On", 23 + (n - 1) * 320, 328)
    _clone_control(tabs["MAIN"], tabs["CHAIN2"], "C2 Duck", 343, 500)
    _clone_control(tabs["MAIN"], tabs["CHAIN3"], "C3 Duck", 663, 500)
    main_comps = tabs["MAIN"]["componentDefinition"]["componentsData"]
    main_comps[:] = [c for c in main_comps
                     if not c["componentData"]["name"].startswith(
                         ("Duck Shape", "atari label Duck Shape",
                          "atari seg "))]
    # CHAIN1 shares MAIN's CH1 Duck controls; CHAIN2/3
    # have their own C2/C3 Duck controls (ui.json / rename above).
    _clone_control(tabs["CHAIN1"], tabs["BLEND"], "Duck", 663, 495)
    _clone_control(tabs["CHAIN1"], tabs["BLEND"], "Duck Shape", 983, 495)
    # v1.9.1: BLEND is output-only. Remove CH1 Duck/Shape and
    # every label/value/tap belonging to them from this tab only.
    # (Done after the CHAIN1 clone above so an old TUI can still
    # migrate those controls to CHAIN1 first.)
    blend_comps = tabs["BLEND"]["componentDefinition"]["componentsData"]
    blend_comps[:] = [
        c for c in blend_comps
        if c["componentData"]["name"] not in (
            "Duck", "Duck Shape", "atari label Duck",
            "atari value Duck", "atari label Duck Shape",
            "atari seg PUMP", "atari seg SMOOTH", "atari seg TIGHT")
        and not c["componentData"]["name"].startswith(
            "Duck Shape seg ")]
    _ensure_sub_guard(tabs["BLEND"])

    targets = {
        "MAIN": {"Chain 1 On": (23, 328), "Chain 2 On": (343, 328),
                 "Chain 3 On": (663, 328),
                 "Amount": (23, 380), "Chain 2 Amount": (343, 380),
                 "Chain 3 Amount": (663, 380),
                 "Duck": (23, 500), "C2 Duck": (343, 500),
                 "C3 Duck": (663, 500), "Level": (983, 500)},
    }
    targets["RANDOM"] = {name: (23 + (i % 4) * 320, 332 + (i // 4) * 160)
                         for i, name in enumerate(
                             ["Style", "Generate All", "Random 1", "Lock 1",
                              "Random 2", "Lock 2", "Random 3", "Lock 3"])}
    targets["BLEND"] = {"Punch Level": (183, 332),
                        "Rumble Level": (503, 332),
                        "Clip Gain": (823, 332),
                        "Clip Ceiling": (183, 492),
                        "Sub Guard": (503, 492)}
    for n, page in enumerate(("CHAIN1", "CHAIN2", "CHAIN3"), 1):
        pre = "" if n == 1 else f"Chain {n} "
        cpre = "" if n == 1 else f"C{n} "
        duck_name = "Duck" if n == 1 else f"C{n} Duck"
        shape_name = "Duck Shape" if n == 1 else f"C{n} Duck Shape"
        names = [f"Chain {n} On", f"{pre}Amount", f"{pre}Tail", f"{pre}Tone",
                 f"{pre}Drive", f"{cpre}Filter", f"{cpre}Resonance",
                 f"{cpre}Drive Mode", f"{cpre}Delay Div", f"{cpre}Delay Amt",
                 duck_name, shape_name]
        targets[page] = {name: (23 + (i % 4) * 320, 241 + (i // 4) * 127)
                         for i, name in enumerate(names)}

    for page, tab in tabs.items():
        comps = tab["componentDefinition"]["componentsData"]
        comps[:] = [c for c in comps
                    if not c["componentData"]["name"].startswith(
                        ("viz ", "modern ", "meter ", "label ", "wave ",
                         "duck env"))]
        if page in targets:
            # Associate labels/taps/seg-labels with their control,
            # then move everything by the control's delta.
            controls = {c["componentData"]["name"]: c for c in comps
                        if c["componentData"]["name"] in targets[page]}
            deltas = {}
            for name, c in controls.items():
                x, y, _, _ = _bounds_of(c)
                tx, ty = targets[page][name]
                deltas[name] = (tx - x, ty - y)
            radios = [(name, _bounds_of(c)) for name, c in controls.items()
                      if c["componentData"]["type"].startswith("radio")]
            for c in comps:
                name = c["componentData"]["name"]
                owner = None
                if name in deltas:
                    owner = name
                elif name.startswith("atari label "):
                    owner = name[len("atari label "):]
                elif name.startswith("atari value "):
                    owner = name[len("atari value "):]
                elif " seg " in name and name.endswith(("tap", "tap atari")):
                    owner = name.split(" seg ")[0]
                elif name.startswith("atari seg "):
                    x, y, _, _ = _bounds_of(c)
                    for rname, (rx, ry, rw, rh) in radios:
                        if rx - 5 <= x <= rx + rw and abs(y - (ry + 56)) < 60:
                            owner = rname
                            break
                if owner in deltas:
                    x, y, _, _ = _bounds_of(c)
                    _set_pos(c, x + deltas[owner][0], y + deltas[owner][1])
            # Labels for synthesised controls (first run only; later
            # runs atari_labels regenerates them like the rest).
            have = {c["componentData"]["name"] for c in comps}
            for name in targets[page]:
                if name in controls and f"atari label {name}" not in have:
                    x, y = targets[page][name]
                    text = {"Duck": "CH1 DUCK",
                            "Duck Shape": "CH1 DUCK SHAPE"}.get(
                                name, SHORT.get(name, name))
                    if name.endswith(" On"):
                        comps.insert(0, image(f"atari label {name}",
                                              label_image(text, 170),
                                              x + 15, y + 6, 170, 32))
                    elif name.endswith("Duck Shape"):
                        comps.insert(0, image(f"atari label {name}",
                                              label_image(text, 248),
                                              x + 15, y + 2, 248, 32))
                        for i, text in enumerate(["PUMP", "SMOOTH", "TIGHT"]):
                            comps.append(image(f"atari seg {text}",
                                               seg_image(text),
                                               x + 15 + i * 85, y + 56, 77, 32))
                    elif name in VALUE_MAP:
                        comps.insert(0, image(f"atari label {name}",
                                              label_image(text, 156),
                                              x + 110, y + 8, 156, 32))
                        param, file, frames, vw = VALUE_MAP[name]
                        if f"atari value {name}" not in have:
                            comps.insert(0, image(
                                f"atari value {name}", file,
                                x + 110, y + 48, vw, 48,
                                frames=frames, param=param))
                    else:
                        comps.insert(0, image(f"atari label {name}",
                                              label_image(text, 170),
                                              x + 15, y + 6, 170, 32))
        # Knob/segment colour variants.
        for c in comps:
            name = c["componentData"]["name"]
            if name.startswith("atari ") or " seg " in name:
                continue  # labels/taps are not controls to retype
            if page == "MAIN" and name.endswith(" On"):
                c["componentData"]["type"] = \
                    f"togglePill{name.split()[1]}"
                c["bounds"]["bounds"] = \
                    c["bounds"]["bounds"].rsplit(" ", 1)[0] + " 44"
            elif name == "Level":
                c["componentData"]["type"] = "knobCream"
            elif name in ("Duck", "C2 Duck", "C3 Duck"):
                c["componentData"]["type"] = "knobPink"
            elif name.endswith("Duck Shape"):
                c["componentData"]["type"] = "radio3Pink"
            elif name.endswith("Drive Mode"):
                c["componentData"]["type"] = "radio3Drive"
        # Background + strip under everything else.
        # ABOUT is a full visible-area panel; no background
        # layer under it to peek out at the edges (v1.8.5).
        under = [] if page == "ABOUT" else \
            [image("modern bg", PAGE_BG[page], 23, 35, 1238, 593)]
        if page in ("MAIN", "CHAIN1", "CHAIN2", "CHAIN3",
                    "RANDOM", "BLEND"):
            under += _strip_entries(page)
        if page == "BLEND":
            # SUB GR meter (v1.9.0): display only, actual gain
            # reduction from parameter 138. Named "viz ..." so
            # re-runs strip and re-add it instead of duplicating.
            under.append(image("viz sub guard label",
                               "atari_sub_gr_156.png",
                               884, 500, 156, 32))
            under.append(meter("viz sub guard meter", 138,
                               "sub_guard_meter_off.png",
                               "sub_guard_meter_on.png",
                               852, 548, 220, 28, "Right"))
        tab["componentDefinition"]["componentsData"] = under + comps
    # Q-Link rectangles: MAIN chain columns + Level (v1.8.3),
    # none over the logo/graph/legend. RANDOM: one rectangle per pair
    # (Style+Generate All, Random n+Lock n). CHAIN: rows.
    # BLEND (v1.9.1): centred output rows; rectangles enclose
    # knobs only and leave the SUB GR meter outside.
    tabs["MAIN"]["qlinkBoundsData"] = ["13 320 298 300",
                                       "333 320 298 300",
                                       "653 320 298 300",
                                       "973 490 298 127"]
    for page in ("CHAIN1", "CHAIN2", "CHAIN3"):
        tabs[page]["qlinkBoundsData"] = ["13 236 1258 122",
                                         "13 358 1258 127",
                                         "13 485 1258 127"]
    tabs["RANDOM"]["qlinkBoundsData"] = ["13 322 618 127",
                                         "653 322 618 127",
                                         "13 482 618 127",
                                         "653 482 618 127"]
    tabs["BLEND"]["qlinkBoundsData"] = ["173 322 938 127",
                                        "173 482 618 127"]


def update_qlinks():
    """Q-Link banks are rows/pairs (v1.7.7, Bank Direction
    RowTopDown: banks are Q13-16, Q9-12, Q5-8, Q1-4).

    MAIN banks are chain columns (v1.8.3): CH1 On/Amount/Duck
    (Q13/14/15), CH2 (Q9/10/11), CH3 (Q5/6/7), Level (Q1);
    no rectangle over the logo/graph/legend. RANDOM pairs each get their
    own bank on its first two knobs: Style+Generate All
    (Q13/14), Random 1+Lock 1 (Q9/10), Random 2+Lock 2 (Q5/6),
    Random 3+Lock 3 (Q1/2). BLEND group 1 = Punch/Rumble/Clip
    Gain (Q13-15), bottom row Clip Ceiling/Sub Guard (Q9/10;
    v1.9.1, no CH1 Duck/Shape on BLEND). CHAIN keeps its slot assignments
    (slot_qlink: 13+col-4*row) and banks by row. ABOUT none.
    """
    path = os.path.join(SKINS, "Q-Links.json")
    if not os.path.isfile(path):
        return
    q = json.load(open(path))
    # Parameter indices per tab, in visual row-major order.
    grids = {
        2: [9, 1, 2, 3, 4, 22, 23, 24, 20, 21, 5, 45],  # CHAIN1
        3: [10, 11, 12, 13, 14, 27, 28, 29, 25, 26, 132, 133],
        4: [15, 16, 17, 18, 19, 32, 33, 34, 30, 31, 134, 135],
        7: [],                                         # ABOUT
    }
    # MAIN chain columns + Level: explicit Q-Link numbers.
    main_groups = {13: 9, 14: 1, 15: 5,     # CH1 On/Amount/Duck
                   9: 10, 10: 11, 11: 132,  # CH2
                   5: 15, 6: 16, 7: 134,    # CH3
                   1: 0}                    # Level
    # BLEND groups: explicit Q-Link numbers.
    blend_groups = {13: 43, 14: 44, 15: 46,  # Punch/Rumble/Clip Gain
                    9: 47, 10: 137}          # Clip Ceiling/Sub Guard
    # RANDOM pairs: explicit Q-Link numbers, one bank per pair.
    random_pairs = {13: 35, 14: 36,   # Style, Generate All
                    9: 37, 10: 40,    # Random 1, Lock 1
                    5: 38, 6: 41,     # Random 2, Lock 2
                    1: 39, 2: 42}     # Random 3, Lock 3
    for tab in q["Screen Mode Q-Links"]["map"]:
        links = {f"Q-Link {i}": -1 for i in range(1, 17)}
        if tab["Tab"] in (1, 5, 6):  # MAIN columns/RANDOM/BLEND
            explicit = {1: main_groups, 5: random_pairs,
                        6: blend_groups}[tab["Tab"]]
            for qnum, param in explicit.items():
                links[f"Q-Link {qnum}"] = param
        else:
            for i, param in enumerate(grids.get(tab["Tab"], [])):
                if param is not None:
                    row, col = divmod(i, 4)
                    links[f"Q-Link {13 + col - 4 * row}"] = param
        tab["Bank Direction"] = "RowTopDown"
        tab["Q-Links"] = links
    # Program Mode (v1.9.2 audit): live-first, four banks of
    # four in Q1..Q16 order, no meters/display params.
    #   Q1-4   Level, CH1 Amount, CH1 Duck, Rumble Level
    #   Q5-8   CH2 Amount, CH2 Duck, CH3 Amount, CH3 Duck
    #   Q9-12  Punch, Clip Gain, Clip Ceiling, Sub Guard
    #   Q13-16 CH1 On, CH2 On, CH3 On, Generate All
    # Sound-design controls (Tail/Tone/Drive/Duck Shape/Style)
    # stay on their pages; Style is set on RANDOM and Generate
    # All uses the current style.
    program = [0, 1, 5, 44, 11, 132, 16, 134,
               43, 46, 47, 137, 9, 10, 15, 36]
    q["Program Mode Q-Links"] = {f"Q-Link {i + 1}": p
                                 for i, p in enumerate(program)}
    json.dump(q, open(path, "w"), indent=4)


def main():
    make_images()
    make_icon_files()
    with open(TUI) as f:
        tui = json.load(f)
    enlarge_text(tui)
    rename_chain_duck(tui)
    ensure_replacement_strings(tui)
    atari_labels(tui)
    modern_layout(tui)
    update_qlinks()
    with open(TUI, "w") as f:
        json.dump(tui, f, indent=1)
    print("skin updated: v1.9.3 Sub Guard recalibration (ABOUT version)")


if __name__ == "__main__":
    main()
