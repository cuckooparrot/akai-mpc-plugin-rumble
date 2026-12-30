# Rumble — 1 Beat 3 Chains

A rumble-kick insert effect for Akai MPC standalone, by **CuckooParrot & Musey**.

![MAIN](screenshots/main.png)

![BLEND](screenshots/blend.png)

Put it on the kick track. The dry punch passes through untouched; up to
three internal tail chains (reverb → filter → drive → tempo-synced delay)
are ducked by the kick itself — no sidechain wiring — so the low rumble
blooms between kicks instead of masking the next hit.

## Install

1. **Save your project first.**
2. Unzip `rumble-1.9.3-mpc.zip` and copy the folder
   `CuckooParrot - VST - Rumble` into a folder named exactly
   `VST2 Plugins` at the root of an SD card, USB drive, or internal drive.
3. On the MPC, open **Preferences → Enhancements (Beta)** and enable both
   **Enable Enhancements** and **External Plugin Support**
   (MPC OS 3.10.1 or later).
4. Restart the MPC, or re-add the insert when updating, then add
   **External Plugins → Rumble** as an insert on the kick track.

To uninstall, delete the folder from `VST2 Plugins`. Projects that used
Rumble will still open, but the effect will be missing.

## Pages and controls

- **MAIN** (performance): one column per chain — ON/OFF, Amount, Duck —
  plus Level. The one-beat graph shows the dry signal, each chain, the
  per-chain duck curves, and each chain's Duck Shape, Drive state, and
  Tail trail.
- **CHAIN 1/2/3** (sound design): Amount, Tail, Tone, Drive and Drive
  Mode (Soft/Hard/Fold), Filter LP/HP/BP with Resonance, tempo-synced
  Delay, and that chain's Duck amount and Duck Shape. Pump is a deep,
  long swell; Smooth is slow and shallow; Tight is a short, sharp notch.
- **RANDOM**: choose a Style (Orbit, Deep, Tight, Hard, Dub, or
  Industrial), use Generate All, or roll one chain at a time. Lock
  protects a chain you like. Level is never randomised.
- **BLEND** (output): Punch and Rumble levels, a soft clipper
  (Clip Gain into Clip Ceiling; Clip Gain 0 dB bypasses it), and
  **Sub Guard**.
- **ABOUT**: version and credits.

### Sub Guard

Sub Guard is a safety net on the summed wet tail only; the dry punch is
not filtered or gain-reduced by it. It combines a gentle DC/subsonic
low-cut with a linked-stereo guard that eases the tail down only when
low-frequency build-up becomes excessive. The default is 50%; 0% is an
exact bypass, and higher settings guard earlier and more firmly. The
**SUB GR** meter shows the gain reduction being applied.

Sub Guard restrains Rumble's own tail. It is not a speaker-safety
guarantee: a hot dry kick, downstream gain, PA tuning, and playback
volume remain outside its reach. Check sub-heavy settings at a safe
volume on a system that reproduces low frequencies.

## Q-Links

Q-Link banks follow each page layout: MAIN uses one bank per chain
column plus Level; CHAIN pages use row banks; RANDOM pairs Style with
Generate All and each Random with its Lock; BLEND groups
Punch/Rumble/Clip Gain, then Clip Ceiling/Sub Guard; ABOUT has none.

Program Mode Q-Links are live-first, in four banks of four:

1. Level / CH1 Amount / CH1 Duck / Rumble Level
2. CH2 Amount / CH2 Duck / CH3 Amount / CH3 Duck
3. Punch / Clip Gain / Clip Ceiling / Sub Guard
4. CH1 On / CH2 On / CH3 On / Generate All

## Presets

Orbit, Deep, Tight, Triple Stack, North Floor 98, Warehouse,
Dub Pressure, Industrial Floor, Minimal Pulse, Acid Room, Submarine,
and Broken Chain.

## Compatibility and cautions

- Requires MPC OS 3.10.1 or later, with Enhancements and External
  Plugin Support enabled.
- Earlier versions were tested on a first-generation MPC One (32-bit).
  For v1.9.3, Sub Guard level/meter movement has been hardware-confirmed
  on an MPC. The included arm64 build has not been hardware-verified on
  newer/Gen2 models.
- An MPC Sample Knob FX mapping is included (firmware v1.4.0 or later;
  Amount/Tail/Duck, with Tone/Drive/Level on Shift), but MPC Sample use
  has not been hardware-verified. Sub Guard remains at its 50% default
  there because it is not part of the 3+3 knob mapping.
- Third-party plugins run inside the MPC software and are not supported
  by inMusic/Akai. A faulty plugin can freeze or crash the MPC:
  **save often**, and test thoroughly before relying on it live.
- The graph is a 1/16-beat peak history, not an oscilloscope.

## Licence and credits

GPL-2.0-or-later; see `LICENSE` in the source repository. The pixel
lettering uses the EmuTOS 8×16 system font
(© 2001–2021 The EmuTOS development team, GPL-2.0-or-later;
`assets/emutos-font.h`). DSP is written from scratch using textbook
structures and built with the inMusic MPC Plugin Builder SDK. Artwork by
CuckooParrot.

Source: `src/Rumble.cpp`. Skin generator: `make_skin.py`, which
regenerates `skins/` from `assets/`.


Development history is in `CHANGELOG.md`; recent release notes are in
the `RELEASE-NOTES-*.md` files. Build lessons, failures, and notes for
other MPC plugin builders and AIs are in
[`DISCOVERIES.md`](DISCOVERIES.md).
