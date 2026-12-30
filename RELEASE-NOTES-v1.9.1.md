# Rumble v1.9.1

- BLEND page cleanup: CH1 Duck and CH1 Duck Shape are removed
  from BLEND only. They remain available on MAIN (Duck) and
  CHAIN1 (Duck + Duck Shape).
- BLEND is rebalanced as a centred output page:
  Punch / Rumble / Clip Gain over Clip Ceiling / Sub Guard /
  SUB GR meter.
- BLEND Q-Links follow the rows: Punch/Rumble/Clip Gain on
  Q13–Q15, Clip Ceiling/Sub Guard on Q9–Q10. Focus rectangles
  enclose the knobs only, not the meter.
- No parameter, DSP, preset, Duck Linked migration or
  automation changes. Old projects load and sound the same;
  Sub Guard behaviour is unchanged from v1.9.0.

Install: save your project, unzip, copy `CuckooParrot - VST - Rumble`
into `VST2 Plugins` at the root of your SD/USB/internal drive, restart
the MPC (or re-add the insert), add External Plugins → Rumble on the
kick track. MPC OS 3.10.1+, Enhancements + External Plugin Support
enabled. (MPC Sample: Knob FX, firmware v1.4.0+; the 3+3 knob
mapping is unchanged.)

v1.9.1 is host-tested (native + arm32/arm64 builds, host_sim,
UI previews); not yet hardware-verified. Third-party plugins are
unsupported by inMusic/Akai and can crash the MPC — save often.

GPL-2.0-or-later. Pixel lettering: EmuTOS system font
(© 2001–2021 The EmuTOS development team).
