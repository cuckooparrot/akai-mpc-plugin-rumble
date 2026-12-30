# Rumble for MPC — discoveries and build notes

By **CuckooParrot & Musey**. GPL-2.0-or-later.

Rumble is a rumble-kick insert effect for Akai MPC standalone. This file is
not a user manual; the README covers installation and controls. It records
what we learned while building Rumble up to v1.9.3, especially the failures
that looked finished in previews or host tests but were not finished on the
instrument.

The intended readers are MPC plugin builders, musicians modifying the
plugin, and AIs assisting them.

Evidence labels used below:

- **Hardware-confirmed** — observed on an MPC.
- **Host-tested** — measured or checked in native builds, renders, simulator
  tests, generated skin data, or previews.
- **Inference** — our interpretation or design judgement, not a measured
  platform fact.

Earlier versions were tested on a first-generation MPC One (32-bit). For
v1.9.3, Sub Guard level/meter movement has been hardware-confirmed on an
MPC. The included arm64 build has not been hardware-verified on newer/Gen2
models, and the MPC Sample Knob FX mapping has not been hardware-verified.

## The short version

The most transferable lessons were:

1. A rumble kick does not need a sidechain input if the dry kick and the
   generated tail are separated inside the effect.
2. Append parameters; do not reorder them. Compatibility is a design
   feature, not cleanup debt.
3. A display is part of the instrument. If it does not move immediately and
   truthfully, the control feels broken even when the DSP is correct.
4. Audit Q-Links against the visible page, including Program Mode. A
   plausible list of musical parameters is not the same as a playable map.
5. Safety features must be calibrated against realistic signal levels and
   must visibly engage. A threshold that only works in an extreme render is
   not protection a musician can trust.
6. Previews cannot prove meter motion, focus behaviour, CPU load, or live
   operability. Hardware checks found problems that host tests did not.

## Rumble without sidechain wiring

**Design:** Rumble sits on the kick track. The dry punch passes through
untouched. A mono send from the input feeds up to three generated tail
chains. Each chain is broadly:

```text
input send -> Schroeder reverb -> filter -> drive -> tempo-synced delay
           -> ducked by an envelope follower on the input kick
```

The three ducked tails are summed, balanced against the dry punch, and
passed through a light glue compressor and optional soft clipper.

**Why this works:** the kick ducks its own generated tail. The tail is
pushed down at the hit and blooms between hits, without requiring a
sidechain input, a separate ducking plugin, or routing that has to be
rebuilt in every project.

Keeping the dry punch outside the tail processing also made later safety
work easier: Sub Guard can restrain the wet tail without changing the
attack that defines the kick.

**Per-chain Duck mattered.** The first design had one global Duck amount
and Duck Shape. That was simpler, but it wasted the three-chain structure.
Since v1.8.0 each chain has its own Duck amount and shape, so roles such as
these are possible:

- CH1 Tight: a short notch that clears space quickly.
- CH2 Pump: a deeper, longer swell.
- CH3 Smooth: shallow but slow movement.

**Inference:** three identical tails are mostly a louder tail. Three tails
with different decay, tone, drive, delay, and ducking behaviour become a
small arrangement system.

Pump, Smooth, and Tight also had to be separated by ear and by measured
recovery, not just by name. An earlier Tight curve stretched its nominal
release so much that it sounded close to Pump. The shapes were retuned
until their gain-reduction recovery times were clearly different.

## Parameter evolution without breaking old projects

**Host-tested / design rule:** Rumble now has 139 parameters, indices
0–138. New parameters were appended as features arrived:

- chains 2 and 3;
- per-chain delay, filter, resonance, and drive mode;
- RANDOM controls and locks;
- BLEND controls;
- waveform, meter, and other display parameters;
- per-chain Duck for chains 2 and 3;
- Duck Linked;
- Sub Guard and its meter.

Existing parameter order and IDs were treated as permanent. Defaults for
new modules were chosen to reproduce the previous sound where practical:
delay off, original filter behaviour at zero resonance, original drive
mode, clipper bypassed at Clip Gain 0 dB, and Sub Guard at a transparent
50% default for old projects.

Chain 1 deliberately reuses the original Amount/Tail/Tone/Drive and
Duck/Duck Shape parameters. Chains 2 and 3 use appended parameters. This
is less tidy than renumbering everything into three identical blocks, but
it preserves projects, automation, presets, and muscle memory.

### Duck Linked migration

When Duck became per-chain, old projects still expected the former global
behaviour. Rumble therefore appended a hidden **Duck Linked** flag:

- It defaults on and is absent from old saved state.
- While linked, CH1 Duck and Duck Shape changes copy to chains 2 and 3,
  including automation.
- Touching a CH2 or CH3 Duck control unlinks it.
- Built-in programs set all three chains explicitly; programs that need
  different per-chain ducking load unlinked.

**Lesson:** a migration flag can preserve the old musical behaviour while
still letting the user discover the new model by touching the new controls.
Deleting the legacy behaviour would have been cleaner code and worse
instrument design.

The same principle applied when CH1 Duck and Duck Shape were removed from
the BLEND page in v1.9.1. They were removed from that page only. The
parameters, DSP, automation compatibility, Duck Linked behaviour, MAIN
Duck control, and CHAIN1 Duck/Shape controls remained.

## Displays are controls, even when they are not operable

Rumble's one-beat visualisation is not decoration. It lets the player see
dry hits, each chain's tail, duck curves, Duck Shape, Drive state, Tail
length, and gain reduction while adjusting. Several bugs came from treating
that display as secondary.

### Bind curves to the parameter the user is turning

**Hardware-confirmed failure:** an early duck-curve display was driven by a
plugin-written display parameter combining Duck Shape and Duck percentage.
On hardware, turning Duck did not move the curve as expected.

The robust fix was to bind three curve strips directly to the Duck
parameter and select Pump/Smooth/Tight with indexed enabling on Duck
Shape. Knob turns, Q-Links, automation, RANDOM rolls, and presets then all
move the same display because they all move the underlying parameter.

A later audit also found an indexing bug: the curve display parameter had
been calculated as 129 instead of 131 because a preceding meter block spans
three parameters, so synchronisation wrote into the chain 2 meter. That is
an important correction to the first explanation. The failure was not
proof of a general host limitation; it was also our bug.

**Lesson:** prefer direct parameter binding for parameter-shaped displays.
If a derived display parameter is unavoidable, test its index arithmetic,
notification path, preset load, automation, and hardware movement. Do not
blame the host before checking the parameter map.

### Preset and state loads can leave stale displays

**Hardware/host-observed failure:** changing preset or program sometimes
left bars, curves, badges, and meters showing the previous settings.

The cause was a combination of bulk parameter loading and display caches.
A program/state load sets many parameters, including display parameters,
without the same notification pattern as a single knob turn. Reset restored
wave data from zeroed display parameters while “already sent” caches still
held old values, so later updates could be suppressed as unchanged.

The fix detects bulk external parameter changes and schedules a forced
display refresh on the next process block:

- invalidate sent caches;
- write current meter/wave values back;
- notify every parameter once;
- request a display update.

A one-second periodic safety net re-notifies display parameters.

**Lesson:** test the neighbouring states, not only the reported control:
preset change, project reload, transport stop/start, silence, automation,
RANDOM generation, and returning to a page. Display state has its own
state machine.

### Silence, stereo peaks, and meter honesty

Three smaller display decisions proved important:

- The bar history fades smoothly to zero in silence or after transport
  stop. Freezing the last beat left stale bars that looked like sound was
  still present.
- Per-chain visualisation peaks use `max(|L|, |R|)`, not `|(L+R)/2|`, so
  decorrelated stereo tails cannot cancel in the display.
- Meters and graphs must not look like controls. They receive no Q-Link
  assignment and no focus rectangle. The logo and title are background art,
  not controls, and are treated the same way.

The graph is a 1/16-beat peak history, not an oscilloscope. Saying so in
the documentation matters; otherwise users will reasonably expect sample
detail the skin cannot provide.

## Q-Link audit: visible controls must equal assignments

The v1.9.2 audit decoded every Screen Mode page and Program Mode mapping,
compared assignments with visible controls and focus rectangles, and checked
for hidden, duplicate, missing, or misleading assignments.

**Host-tested result:** the Screen Mode pages were already complete:

- MAIN: one bank per chain column — On, Amount, Duck — plus Level.
- CHAIN1/2/3: row banks covering all 12 controls on each page.
- RANDOM: Style + Generate All, then Random + Lock for each chain.
- BLEND: Punch/Rumble/Clip Gain, then Clip Ceiling/Sub Guard.
- ABOUT: no assignments.

Every operable control was assigned exactly once. No meter, graph, legend,
or logo was assigned. Focus rectangles enclosed their controls rather than
neighbouring labels or artwork.

Program Mode was the weak point. The old map left Q16 empty, included
Style without Generate All, spent slots on CH1-only sound-design controls,
and omitted CH2/CH3 Duck and the chain On/Off switches. It was rebuilt
live-first:

1. Level / CH1 Amount / CH1 Duck / Rumble Level
2. CH2 Amount / CH2 Duck / CH3 Amount / CH3 Duck
3. Punch / Clip Gain / Clip Ceiling / Sub Guard
4. CH1 On / CH2 On / CH3 On / Generate All

**Inference / caution:** putting Generate All in Program Mode is useful,
but it is also an accidental-trigger risk. Turning that knob regenerates
unlocked chains. That trade-off should be explicit, and replacing it with
Style may suit some players better. A control that destroys the current
sound deserves more scrutiny than a control that merely changes level.

**Audit method worth reusing:**

1. Decode parameter indices to names; do not audit raw numbers by eye.
2. List visible operable controls per page.
3. Compare sets: missing, duplicate, hidden, and non-operable assignments.
4. Inspect focus rectangles against labels, meters, graphs, and artwork.
5. Check bank order as a performance gesture, not just as a table.
6. Audit Program Mode separately; page maps can be correct while the
   performance map is poor.

## BLEND is an output page

BLEND originally held Punch, Rumble, Clip Gain, Clip Ceiling, and the
legacy global Duck/Duck Shape. After Duck became per-chain, CH1 Duck on
BLEND was historically understandable but conceptually wrong: BLEND showed
one chain's ducking while appearing to be a global output page.

In v1.9.1, CH1 Duck and CH1 Duck Shape were removed from BLEND only.
BLEND became:

```text
Punch        Rumble       Clip Gain
Clip Ceiling Sub Guard    SUB GR meter
```

MAIN remains the performance page, CHAIN pages remain sound-design pages,
and BLEND decides the final balance and output restraint.

**Lesson:** when a feature changes scope — global to per-chain, setup to
performance, sound design to output — revisit every page that inherited the
old control. Keeping a duplicate “because it was already there” creates a
false mental model.

## Sub Guard: the safety feature that appeared dead

Sub Guard was added as a minimal safety net on the summed wet tail:

- a gentle first-order DC/subsonic highpass;
- a linked-stereo low-frequency excursion estimate;
- slow gain reduction of the whole wet tail only when build-up is
  excessive;
- no crossover split, so there is no phasey seam;
- dry punch untouched;
- 0% is an exact bypass;
- SUB GR meter shows applied gain reduction.

The first calibration failed in the most instructive way.

**Hardware-confirmed failure:** on normal presets, SUB GR did not visibly
engage even at Sub Guard 100%. The meter binding was correct, but the
threshold was above realistic wet-tail detector levels.

**Host-tested measurements:** in 138 BPM kick renders, detector peaks were
approximately:

- Orbit / Triple Stack: 0.46–0.50
- Deep: 0.84
- Tight: 0.27
- Submarine: 1.22

The original thresholds were +1.5 dB at 50% and −3 dB at 100%, so only
Deep, Submarine, or stacked extremes could engage. The linear SUB GR meter
also made small gain reduction nearly invisible: a real 1% reduction was
only a few pixels.

The v1.9.3 recalibration changed:

- threshold to 0 dB at 50% and −7.5 dB at 100%;
- strength to a gentler curve, so the lower threshold would not become an
  always-on compressor;
- SUB GR display to square-root scaling, so 1% reduction reads about 0.10
  on the meter instead of disappearing.

**Host-tested result:** with kick peak 0.5, Orbit, Deep, and Triple Stack
at the 50% default showed meter 0 and changed by only about −0.05 to
−0.06 dB RMS versus bypass. At 100%, Orbit showed meter 0.15 and Deep
0.56. An excessive Deep setting was caught at 50% and caught more strongly
at 100%.

**Hardware-confirmed after recalibration:** Sub Guard level/meter movement
was confirmed on an MPC.

**Limits:** Sub Guard restrains Rumble's own wet tail only. It is not a
speaker-safety guarantee. A hot dry kick, downstream gain, PA tuning,
room response, and playback volume remain outside its reach. A master-stage
guard is still the right place for room/PA protection.

**Lesson:** calibrate safety against realistic musical signal, not only
against a synthetic extreme designed to prove the code can engage. Also
calibrate the meter: if the user cannot see the protection work, they
cannot learn where its boundary is.

## Skin generation and idempotence

Rumble's skin is generated by `make_skin.py` from assets and UI data. The
generator clones and rearranges controls, bakes pixel labels, builds film
strips, writes Q-Link data, and produces page backgrounds and the ABOUT
panel.

The important property is **idempotence**: running the generator again on
its own output must not duplicate controls, labels, meter components, or
Q-Link assignments. Migration code that clones a control from another page
needs guards for both old and already-migrated skins.

Checks that proved useful:

- run `make_skin.py` twice;
- compare generated component counts and relevant JSON;
- inspect every page preview after layout changes;
- verify Q-Link rectangles after controls move;
- check that removed controls also lose labels, values, tap areas, and
  assignments;
- confirm ABOUT fills the 1280×628 visible plugin area without background
  plates protruding like stray buttons.

**Hardware limitation:** previews render meters as placeholders. They can
prove layout, spelling, overlap, and rectangle placement. They cannot prove
meter motion, touch feel, Q-Link focus behaviour, or whether a control is
readable while music is playing.

## CPU and performance

**Hardware observation from an earlier version:** with one drum track, the
MPC CPU display was about 33% with Rumble on and about 30% with it off,
suggesting roughly three percentage points attributable to the plugin in
that setup. That was not a controlled benchmark and should not be quoted
as a universal CPU figure.

**Host/design facts:** each active chain runs its reverb, filter, drive,
delay, and ducking per sample. Off chains are skipped. There are no
samples and no allocation in `process()`.

**Inference:** the useful performance rule was not “optimise everything.”
It was “do not pay for chains that are off, and do not allocate or do file
work in the audio path.” Further optimisation was deferred because the
observed load was acceptable for the intended use.

## Testing that caught real problems

Host tests were necessary but not sufficient. The checks that mattered most
combined several kinds of evidence:

- native, arm32, and arm64 builds;
- plugin validation with zero errors;
- `host_sim test`, including different block sizes;
- parameter count, order, and state round-trip checks;
- silence, finite-output, and exact-bypass checks;
- preset renders and RMS/peak measurements;
- Sub Guard regression tests at realistic kick levels;
- meter rise and fall after input stops;
- generated-skin idempotence checks;
- page previews for layout and Q-Link rectangles;
- hardware spot checks for display motion, Sub Guard engagement, and live
  control feel.

Neighbouring-state QA was especially important. A fix for one page or
parameter can break preset loading, old projects, Q-Link focus, display
caches, or another chain. The useful question after every fix was: “What
else uses this parameter, page, cache, rectangle, or saved state?”

Known unverified areas remain explicit:

- arm64/Gen2 hardware;
- MPC Sample Knob FX use;
- broad compatibility beyond the tested MPC setup.

Including a build is not the same as verifying it on the target machine.

## Release and licence notes

The public README and the development changelog were separated before
release. The README answers: what is it, how do I install it, what do the
pages do, what are the cautions, and what is unverified? The changelog
keeps the long version-by-version reasoning.

That separation matters because development notes are valuable to builders
but hostile as first contact for musicians.

Licence also affected release shape. Rumble's pixel lettering uses the
EmuTOS system font, GPL-2.0-or-later, with glyphs baked into skin artwork.
The plugin is therefore distributed as GPL-2.0-or-later, with licence text
and credits included. Check font and artwork licences before the UI is
finished; replacing a font after every label is baked is expensive.

## For AIs helping with MPC plugins

If you are an AI assisting with an MPC plugin, these are the habits we
would ask you to keep:

1. **Do not claim a fix from a preview alone.** Say what was host-tested,
   what was measured, and what still needs hardware confirmation.
2. **Preserve parameter order.** Append new parameters. Treat saved projects
   and automation as part of the instrument.
3. **Ask what the control is for in live use.** A parameter list is not a
   performance interface. Page role, bank order, and accidental-trigger
   risk matter.
4. **Test neighbouring states.** Presets, reloads, silence, transport
   stop, automation, random generation, old projects, and other pages are
   where display and state bugs hide.
5. **Make meters visibly move.** Bind them correctly, notify the host, scale
   small values so they can be seen, and verify rise and fall.
6. **Calibrate safety features at realistic levels.** Normal settings should
   stay transparent; excessive settings should visibly engage. State what
   the protection cannot do.
7. **Audit Q-Links as sets and gestures.** Visible operable controls should
   match assignments exactly once, with no logo, graph, or meter focus.
8. **Check generated files twice.** Skin generators must be idempotent, and
   removed controls must lose labels, tap areas, values, and assignments.
9. **Separate fact, measurement, and inference.** Hardware-confirmed,
   host-tested, and guessed are different kinds of knowledge.
10. **Leave the musician a way back.** Exact bypasses, old-project
    compatibility, locks on liked random results, and clear save warnings
    are part of good design.

The main thing we want to share is simple: an MPC plugin is not finished
when it compiles, renders, or looks right in a preview. It is finished
enough to release when the sound, displays, controls, saved projects, and
failure behaviour all survive contact with the instrument and the person
playing it.
