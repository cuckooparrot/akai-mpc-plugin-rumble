# Rumble v1.9.3

- Sub Guard recalibration. On hardware the v1.9.0 guard appeared
  dead even at 100 % on normal presets: kick-render detector
  peaks measure about 0.46-0.50 (Orbit/Triple Stack), 0.84
  (Deep), 0.27 (Tight) and 1.22 (Submarine), against old
  thresholds of +1.5 dB at 50 % and -3 dB at 100 %. Only
  Deep/Submarine or stacked extremes could engage it.
- Threshold is now 0 dB excursion estimate at the 50 % default
  and -7.5 dB at 100 % (was +1.5 / -3 dB), with a gentler
  strength curve (0.35 at 50 %, 0.50 at 100 %; was 0.45 / 0.65)
  so the lower threshold does not become an always-on
  compressor. The dry punch is still never touched; 0 % is
  still an exact bypass.
- SUB GR meter now uses square-root display scaling: a real
  1 % gain reduction reads about 0.10 (roughly 22 px on the
  220 px meter) instead of an invisible 2 px. Zero stays zero.
  The skin binding (parameter 138) was already correct.
- Kick-render check (138 BPM, kick peak 0.5, RMS vs 0 % bypass):
  Orbit/Deep/Triple Stack at 50 % show meter 0 and change by
  -0.05/-0.06/-0.05 dB RMS (the subsonic highpass only); at
  100 % Orbit meter 0.15 / -0.16 dB, Deep meter 0.56 /
  -1.42 dB. An excessive Deep setting (Amount 90, Duck 20,
  Rumble +3 dB, kick peak 0.8) reads meter 0.46 / -1.18 dB at
  50 % and 0.78 / -4.26 dB at 100 %.
- New regression check: `tests/sub_guard_check.cpp` (silence,
  50 % transparency, 100 % engagement, excessive-setting
  catch, meter rise/fall, exact-bypass determinism, parameter
  tail). No parameter, parameter-order, preset or state
  changes; old projects load the same.

Install: save your project, unzip, copy `CuckooParrot - VST - Rumble`
into `VST2 Plugins` at the root of your SD/USB/internal drive, restart
the MPC (or re-add the insert), add External Plugins → Rumble on the
kick track. MPC OS 3.10.1+, Enhancements + External Plugin Support
enabled. (MPC Sample: Knob FX, firmware v1.4.0+; the 3+3 knob
mapping is unchanged.)

v1.9.3 is host-tested (native + arm32/arm64 builds, host_sim,
Sub Guard regression check, UI previews), and Sub Guard
level/meter movement has been hardware-confirmed on an MPC.
The arm64 build has not been hardware-verified on newer/Gen2
models, and MPC Sample use remains unverified. Third-party
plugins are unsupported by
inMusic/Akai and can crash the MPC — save often.

GPL-2.0-or-later. Pixel lettering: EmuTOS system font
(© 2001–2021 The EmuTOS development team).
