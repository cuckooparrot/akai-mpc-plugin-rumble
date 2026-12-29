# Rumble — 1 Beat 3 Chains

A rumble-kick insert effect for Akai MPC standalone, by **CuckooParrot & Musey**.

![MAIN](screenshots/main.png)

Put it on the kick track. The dry punch passes through untouched; up to
three internal tail chains (reverb → filter → drive → tempo-synced delay)
are ducked by the kick itself — no sidechain wiring — so the low rumble
blooms between kicks instead of masking the next hit.

## Install

1. **Save your project first.**
2. Unzip `rumble-1.8.5-mpc.zip` and copy the folder
   `CuckooParrot - VST - Rumble` into a folder named exactly
   `VST2 Plugins` at the root of an SD card / USB drive / internal drive.
3. On the MPC: Preferences → Enhancements (Beta) → enable both
   **Enable Enhancements** and **External Plugin Support**
   (MPC OS 3.10.1 or later).
4. Restart the MPC (or re-add the insert if updating), then add
   **External Plugins → Rumble** as an insert on the kick track.

To uninstall, delete the folder from `VST2 Plugins`.

## Pages & controls

- **MAIN** (performance): one column per chain — ON/OFF, Amount, Duck —
  plus Level under the logo. The 1-beat graph shows dry + each chain,
  per-chain duck curves, and a legend with each chain's Duck Shape,
  Drive mode/amount and Tail trail.
- **CHAIN 1/2/3**: Amount, Tail, Tone, Drive + Drive Mode
  (Soft/Hard/Fold, colour-coded), Filter LP/HP/BP + Resonance,
  tempo-synced Delay, and that chain's Duck amount + Duck Shape
  (Pump = deep long swell, Smooth = slow and shallow,
  Tight = short sharp notch).
- **RANDOM**: pick a Style (Orbit/Deep/Tight/Hard/Dub/Industrial),
  Generate All, or roll one chain; Lock protects a chain you like.
  Level is never randomised.
- **BLEND**: Punch/Rumble levels, CH1 Duck/Shape, soft clipper
  (Clip Gain into Clip Ceiling; gain 0 = bypassed).
- **ABOUT**: version and credits, filling the whole plugin
  visible area.

Q-Link banks follow the page layout (MAIN: one bank per chain column,
then Level; RANDOM: Style+Generate, then Random+Lock pairs;
BLEND: Punch/Rumble/Clip, then Duck+Duck Shape).

## Presets

Orbit, Deep, Tight, Triple Stack, North Floor 98, Warehouse,
Dub Pressure, Industrial Floor, Minimal Pulse, Acid Room,
Submarine, Broken Chain.

## Cautions

- Third-party plugins run inside the MPC software and are not supported
  by inMusic/Akai. A faulty plugin can freeze or crash the MPC —
  **save often**, and test thoroughly before relying on it live.
- Tested on a first-generation MPC One (32-bit). An arm64 build is
  included but has not been hardware-verified on newer models.
- Low-frequency tails are easy to overdo: check on a system that
  reproduces sub, and mind headroom (the glue compressor and clipper
  help, they do not make it foolproof).
- The graph is a 1/16-beat peak history, not an oscilloscope.

## Licence & credits

GPL-2.0-or-later (see `LICENSE`). The pixel lettering uses the EmuTOS
8×16 system font (© 2001–2021 The EmuTOS development team,
GPL-2.0-or-later; `assets/emutos-font.h`). DSP is written from scratch
(textbook structures); built with the inMusic MPC Plugin Builder SDK.
Artwork supplied by Shu / CuckooParrot.

## Support

Rumble is free. If it earns a place in your set, a donation is welcome:
<!-- TODO: donation link --> (coming soon — see https://cuckooparrot.com)

Source: `src/Rumble.cpp`, skin generator `make_skin.py`
(regenerates `skins/` from `assets/`).
