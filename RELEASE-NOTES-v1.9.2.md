# Rumble v1.9.2

- Full Q-Link audit of every page against its visible controls.
- Screen Mode pages were already complete and are unchanged:
  MAIN chain-column banks (On/Amount/Duck per chain) + Level,
  CHAIN1/2/3 row banks covering all 12 controls each, RANDOM
  Style+Generate All and Random+Lock pairs, BLEND output rows
  (Punch/Rumble/Clip Gain, then Clip Ceiling/Sub Guard), ABOUT
  none. Every operable control is assigned exactly once; no
  meter, graph or logo is assigned; focus rectangles enclose
  only their controls.
- Program Mode Q-Links are rebuilt live-first, four banks of
  four: Q1-4 Level / CH1 Amount / CH1 Duck / Rumble Level;
  Q5-8 CH2 Amount / CH2 Duck / CH3 Amount / CH3 Duck;
  Q9-12 Punch / Clip Gain / Clip Ceiling / Sub Guard;
  Q13-16 CH1 On / CH2 On / CH3 On / Generate All.
  Previously Q16 was empty, Style was assigned without
  Generate All, and CH1-only sound-design controls (Duck
  Shape/Tail/Tone/Drive) took slots while CH2/CH3 Duck and
  the chain On/Off switches were missing. Sound design stays
  on the CHAIN/RANDOM pages; Style is chosen there and
  Generate All uses the current style.
- No DSP, parameter, parameter-order, preset or state changes.
  Old projects load and sound the same.

Install: save your project, unzip, copy `CuckooParrot - VST - Rumble`
into `VST2 Plugins` at the root of your SD/USB/internal drive, restart
the MPC (or re-add the insert), add External Plugins → Rumble on the
kick track. MPC OS 3.10.1+, Enhancements + External Plugin Support
enabled. (MPC Sample: Knob FX, firmware v1.4.0+; the 3+3 knob
mapping is unchanged.)

v1.9.2 is host-tested (native + arm32/arm64 builds, host_sim,
UI previews); not yet hardware-verified. Third-party plugins are
unsupported by inMusic/Akai and can crash the MPC — save often.

GPL-2.0-or-later. Pixel lettering: EmuTOS system font
(© 2001–2021 The EmuTOS development team).
