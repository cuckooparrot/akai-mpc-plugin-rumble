# Rumble v1.8.4

First public release of Rumble — 1 Beat 3 Chains, a rumble-kick insert
effect for Akai MPC standalone (MPC OS 3.10.1+, Enhancements +
External Plugin Support enabled).

- Dry kick punch untouched; up to 3 parallel tail chains
  (reverb → LP/HP/BP filter → Soft/Hard/Fold drive → tempo-synced delay),
  each ducked by the kick itself — no sidechain wiring.
- Per-chain Duck amount + Duck Shape (Pump/Smooth/Tight).
- MAIN performance page (per-chain ON/OFF, Amount, Duck; Level),
  CHAIN pages for deep editing, RANDOM generation with per-chain Lock,
  BLEND page with Punch/Rumble levels and a soft clipper.
- 1-beat visualisation on every page: layered dry/chain bars,
  per-chain duck curves, legend with Duck Shape / Drive / Tail state.
- 12 presets: Orbit, Deep, Tight, Triple Stack, North Floor 98,
  Warehouse, Dub Pressure, Industrial Floor, Minimal Pulse, Acid Room,
  Submarine, Broken Chain.
- Q-Link banks follow each page's layout.

Install: save your project, unzip, copy `CuckooParrot - VST - Rumble`
into `VST2 Plugins` at the root of your SD/USB/internal drive, restart
the MPC, add External Plugins → Rumble on the kick track.

Tested on MPC One (1st gen, arm32); arm64 build included, not yet
hardware-verified. Third-party plugins are unsupported by inMusic/Akai
and can crash the MPC — save often.

GPL-2.0-or-later. Pixel lettering: EmuTOS system font
(© 2001–2021 The EmuTOS development team).
