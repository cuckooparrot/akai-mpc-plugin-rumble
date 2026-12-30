# Rumble v1.9.0

- **Sub Guard** (new, BLEND page, default 50 %): a minimal,
  transparent safety net on the summed wet tail only. The dry
  punch is never filtered or gain-reduced by it.
  - Gentle 1st-order DC/subsonic highpass on the tail
    (8 Hz at the default, 5–11 Hz across the knob).
  - Linked-stereo excursion guard: only excessive
    low-frequency build-up eases the whole wet tail down
    (slow gain movement, no crossover split, stereo preserved).
  - SUB GR meter beside the knob shows actual gain reduction.
  - 0 % is an exact bypass (pre-v1.9.0 sound); 100 % guards
    earlier and firmer.
- Existing BLEND Q-Link banks unchanged; Sub Guard is on Q5.
  MAIN (live page) unchanged.
- New parameters appended (137/138); old projects load with
  the transparent 50 % default.
- Host renders (138 BPM drums): Orbit/Deep/Submarine change by
  about −0.1 dB RMS at the default; an all-chains-maxed extreme
  drops 3.2 dB RMS at 50 % and 7.0 dB at 100 %.

Sub Guard restrains Rumble's own tail only. It is not a
speaker-safety guarantee: a hot dry kick, downstream gain, PA
tuning and volume remain outside its reach. Master-stage care
(e.g. Sub Garden) is still recommended for room/PA protection.

Install: save your project, unzip, copy `CuckooParrot - VST - Rumble`
into `VST2 Plugins` at the root of your SD/USB/internal drive, restart
the MPC (or re-add the insert), add External Plugins → Rumble on the
kick track. MPC OS 3.10.1+, Enhancements + External Plugin Support
enabled. (MPC Sample: Knob FX, firmware v1.4.0+; the 3+3 knob
mapping is unchanged, so Sub Guard stays at its default there.)

v1.9.0 is host-tested (native + arm32/arm64 builds, host_sim);
not yet hardware-verified. Third-party plugins are unsupported
by inMusic/Akai and can crash the MPC — save often.

GPL-2.0-or-later. Pixel lettering: EmuTOS system font
(© 2001–2021 The EmuTOS development team).
