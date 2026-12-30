# Rumble v1.9.3 — Sub Guard, BLEND cleanup, and Q-Link audit

Rumble is a rumble-kick insert effect for Akai MPC standalone. The dry
punch passes through untouched while up to three internal
reverb/filter/drive/delay tail chains are ducked by the kick itself — no
sidechain wiring — so the low rumble blooms between kicks instead of
masking the next hit.

## What's new since v1.8.5

- **Sub Guard** on the BLEND page (default 50%): a transparent safety
  net on the summed wet tail only. A gentle DC/subsonic low-cut and a
  linked-stereo excursion guard ease the tail down only when
  low-frequency build-up becomes excessive. The dry punch is untouched,
  and 0% is an exact bypass.
- **SUB GR meter** beside Sub Guard shows the gain reduction being
  applied. In v1.9.3 the threshold and meter scaling were recalibrated
  after hardware testing showed the first version did not engage on
  normal presets. Sub Guard level/meter movement has now been
  hardware-confirmed on an MPC.
- **BLEND page cleanup:** CH1 Duck and CH1 Duck Shape were removed from
  BLEND; BLEND is now Punch / Rumble / Clip Gain over Clip Ceiling /
  Sub Guard / SUB GR. CH1 Duck remains on MAIN and CHAIN1.
- **Full Q-Link audit:** every page was checked against its visible
  controls. Program Mode Q-Links are now live-first in four banks:
  Level/CH1 Amount/CH1 Duck/Rumble Level; CH2 Amount/CH2 Duck/
  CH3 Amount/CH3 Duck; Punch/Clip Gain/Clip Ceiling/Sub Guard;
  CH1/CH2/CH3 On/Generate All.
- Old projects remain compatible: parameters were appended, not
  reordered, and old projects load Sub Guard at its 50% default.

## Install

1. **Save your project first.**
2. Download `rumble-1.9.3-mpc.zip`, unzip it, and copy
   `CuckooParrot - VST - Rumble` into a folder named exactly
   `VST2 Plugins` at the root of an SD card, USB drive, or internal drive.
3. On the MPC, open **Preferences → Enhancements (Beta)** and enable
   **Enable Enhancements** and **External Plugin Support**
   (MPC OS 3.10.1 or later).
4. Restart the MPC, or re-add the insert when updating, then add
   **External Plugins → Rumble** on the kick track.

## Compatibility and known limitations

- Standalone MPCs running MPC OS 3.10.1 or later.
- Earlier versions were tested on a first-generation MPC One (32-bit).
  The included arm64 build has not been hardware-verified on newer/Gen2
  models.
- An MPC Sample Knob FX mapping is included (firmware v1.4.0 or later),
  but MPC Sample use has not been hardware-verified. Sub Guard stays at
  its 50% default there.
- Sub Guard restrains Rumble's own wet tail only. It is not a
  speaker-safety guarantee: a hot dry kick, downstream gain, PA tuning,
  and playback volume remain outside its reach.
- Third-party plugins are not supported by inMusic/Akai and can freeze
  or crash the MPC. Save often and test thoroughly before live use.

## Licence and credits

GPL-2.0-or-later. By CuckooParrot & Musey. Pixel lettering uses the
EmuTOS system font (© 2001–2021 The EmuTOS development team,
GPL-2.0-or-later). DSP is written from scratch using textbook structures
and built with the inMusic MPC Plugin Builder SDK.
