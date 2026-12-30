# Rumble development changelog

# Rumble

A rumble-kick insert effect for MPC standalone by **CuckooParrot & Musey**.

Put it on the kick track. The dry kick punch passes through untouched.
Inside, a tail is generated from the input: Schroeder reverb (feedback
combs + allpasses) into a lowpass (Tone, 60-450 Hz) and soft drive, then
ducked by an envelope follower on the input itself - no sidechain input
or Mother Ducker wiring needed. The kick ducks its own tail, so the low
rumble blooms between kicks instead of masking the next hit. A light
feedforward glue compressor (~2:1 above -14 dBFS) blends dry and tail.
All DSP written from scratch (textbook structures); no third-party code.

Three tail chains run in parallel, each with On/Off, Amount (tail
level), Tail (decay length), Tone (tail lowpass cutoff) and Drive
(tail saturation); chain 1 is the original single tail (same defaults,
so older projects sound the same), chains 2/3 default off and use
stretched/shrunk reverb lengths so the tails decorrelate. Level is
shared; Duck amount + Duck Shape are per chain since v1.8.0 (below).
Pages: MAIN (performance columns per chain: ON/OFF, Amount,
Duck; Level under the logo),
CHAIN1/2/3, RANDOM, BLEND, ABOUT.
Programs: Orbit (default), Deep, Tight, Triple Stack (all 3 chains),
plus (v1.7.3) North Floor 98, Warehouse, Dub Pressure, Industrial Floor,
Minimal Pulse, Acid Room, Submarine, Broken Chain.

The MAIN page also shows three meters under the knobs: Dry (input
peak), Tail (rumble level after ducking) and Duck GR (how much the
kick is pulling the tail down right now). Watch Tail dip on each hit
and bloom in between.

CPU: per active chain 8 combs + 4 allpasses + 2 one-pole pairs,
per-sample; off chains are skipped entirely. Light on MPC One (arm32)
with one chain, roughly 3x that with all three on. No samples, no allocation in process().

Built with the inMusic MPC Plugin Builder SDK (framework DSP, MIT).

v1.9.3 Sub Guard recalibration: hardware showed the v1.9.0
guard appeared dead even at 100 % on normal presets. Kick
renders put detector peaks at about 0.46-0.50 (Orbit/Triple
Stack), 0.84 (Deep), 0.27 (Tight) and 1.22 (Submarine),
against old thresholds of +1.5 dB at 50 % and -3 dB at
100 %, so only Deep/Submarine or stacked extremes engaged.
Threshold is now 0 dB at the 50 % default and -7.5 dB at
100 %, with gentler strength (0.35 / 0.50, was 0.45 / 0.65);
the SUB GR meter gains square-root display scaling so small
reductions are visible (binding to parameter 138 was already
correct). Kick render (138 BPM, kick peak 0.5): Orbit/Deep/
Triple Stack at 50 % meter 0, RMS -0.05/-0.06/-0.05 dB vs
bypass; at 100 % Orbit meter 0.15 / -0.16 dB, Deep meter
0.56 / -1.42 dB. Excessive Deep (Amount 90, Duck 20,
Rumble +3 dB, kick peak 0.8): meter 0.46 / -1.18 dB at
50 %, 0.78 / -4.26 dB at 100 %. Regression check in
tests/sub_guard_check.cpp. Parameters, order and state
unchanged. Hardware check after packaging confirmed the
SUB GR meter moves on an MPC; broader model coverage is listed
under Compatibility below.

v1.9.2 Q-Link audit: every page checked against its visible
controls. Screen Mode was already complete - MAIN chain-column
banks + Level, CHAIN row banks, RANDOM pairs, BLEND output
rows, ABOUT none; every operable control assigned exactly
once, no meter/graph/logo assignments, rectangles tight around
their controls - and is unchanged. Program Mode is rebuilt
live-first in four banks of four (Q1-16): Level / CH1 Amount /
CH1 Duck / Rumble Level; CH2 Amount / CH2 Duck / CH3 Amount /
CH3 Duck; Punch / Clip Gain / Clip Ceiling / Sub Guard;
CH1/CH2/CH3 On / Generate All. The old list left Q16 empty,
included Style without Generate All, and spent slots on
CH1-only sound design (Duck Shape/Tail/Tone/Drive) while
CH2/CH3 Duck and the chain switches were missing; those
sound-design controls stay on their pages. DSP, parameters,
parameter order and state compatibility are unchanged.

v1.9.1 BLEND cleanup: CH1 Duck and CH1 Duck Shape leave the
BLEND page only (they remain on MAIN/CHAIN1). BLEND is now a
centred output page - Punch / Rumble / Clip Gain over Clip
Ceiling / Sub Guard / SUB GR meter - with row Q-Links
(Q13-15, then Q9-10) and rectangles around the knobs only.
Parameters, parameter order, DSP, Duck Linked old-project
behaviour and automation compatibility are unchanged.

v1.9.0 Sub Guard: a minimal safety net on the summed wet tail
only - the dry punch is never filtered or gain-reduced by it.
BLEND gains a Sub Guard knob (default 50 %; on Q5 in v1.9.0,
Q10 since the v1.9.1 row layout) and a SUB GR meter showing the
actual gain reduction. The guard is a gentle 1st-order
DC/subsonic highpass on the tail (8 Hz at the default, 5-11 Hz
across the knob - chosen over a steeper filter because host
renders showed less phase movement in the audible rumble band)
plus a linked-stereo excursion guard: a 120 Hz lowpass detector
and leaky integrator normalised at 45 Hz estimate cone
movement, and only excessive low-frequency build-up eases the
whole wet tail down (slow 5 ms attack / 350 ms release gain, no
crossover split, stereo image preserved). 0 % is an exact
bypass (the pre-v1.9.0 sound, verified sample-identical on the
Orbit render); 100 % lowers the threshold and firms the guard.
New parameters are appended (137 Sub Guard, 138 display meter);
old projects load with the transparent 50 % default. Host
renders (138 BPM drums): Orbit/Deep/Submarine at the default
change by -0.05/-0.11/-0.11 dB RMS with peak essentially
unchanged, while an all-chains-maxed, Duck 0, Rumble +6 dB
extreme drops 3.2 dB RMS / 2.3 dB estimated excursion at 50 %
and 7.0 / 5.7 dB at 100 %. This is not a speaker-safety
guarantee: it only restrains Rumble's own tail, not a hot dry
kick, downstream gain, PA tuning or volume. A master-stage
guard (e.g. Sub Garden) is still the place for room/PA care.
Not yet hardware-verified.

v1.8.5 full-screen ABOUT: the ABOUT page fills the entire
plugin visible area (1280x628) like Spectrogram v3.24.3 -
artwork large at left, info column at right, no margin
and no background peeking around it. DSP and parameters
unchanged.

v1.8.4 MAIN pill toggles: each chain ON/OFF on MAIN is a
wide pill toggle (LED dot + ON/OFF text, chain colour)
fitting its performance column, replacing the squashed
circular indicator. DSP and parameters unchanged.

v1.8.3 MAIN performance layout: one column per chain
(CH1/CH2/CH3), each ON/OFF + Amount + that chain's Duck, for
live use (deep settings stay on the CHAIN pages); Level sits
under the logo. Q-Link banks are the three chain columns
plus Level, no rectangle over the logo/graph/legend.
DSP and parameters unchanged.

v1.8.2 Tail legend: each chain badge in the legend row below
the graph gains a Tail decay trail in the chain colour (short
stub at Tail 0%, long fading trail at 100%), a 101-frame strip
bound directly to that chain's Tail parameter beside its Duck
Shape and Drive state. MAIN/RANDOM/BLEND show all three
chains, CHAIN pages their own. DSP and parameters unchanged.

v1.8.1 preset display refresh: changing preset/program sometimes
left the visualisation graph (bars/curves/badges/meters) showing
the old settings. Cause: a program/state load sets every
parameter - display wave/meter parameters included, to the
program's zeros - without notifying the host, and reset()
restored the wave rows from those zeroed parameters while
leaving the "already sent" caches untouched, so later bar/meter
updates could be suppressed as unchanged against a stale cache.
Now bulk external parameter changes (a preset sets 137 in a row;
a knob sets one) and reset() schedule a forced refresh on the
next process block: sent caches invalidated, current meter/wave
values written back, every parameter notified once, plus a
display-update request. A 1 s periodic safety net re-notifies
the display parameters. The per-chain state badges also move
out of the graph's active area into a legend row below the
graph (all three chains on MAIN/RANDOM/BLEND, the page's own
chain on CHAIN pages); controls move down a little
(MAIN/RANDOM/BLEND y332/492, CHAIN y241/368/495) and Q-Link
rectangles and the MAIN logo centring follow. DSP and
parameters unchanged.

v1.8.0 per-chain Duck + Drive Mode colours: each chain has its own
Duck amount and Duck Shape (Pump/Smooth/Tight), each with its own
envelope follower, so e.g. CH1 Tight / CH2 Pump / CH3 Smooth divide
the work. Chain 1 keeps the original Duck/Duck Shape parameters
(5/45); chains 2/3 use appended C2/C3 Duck + Duck Shape parameters
(132-135). MAIN and BLEND (until v1.9.1) show chain 1's, labelled CH1 DUCK /
CH1 DUCK SHAPE (there is no master duck); CHAIN2/3 pages show their
own. Old projects keep the old global behaviour: an appended
Duck Linked flag (136) defaults on and is absent in old state, and
while linked, CH1 Duck/Shape changes (automation included) copy to
chains 2/3 until a chain 2/3 Duck control is touched, which
unlinks. Programs whose C2/C3 duck equals CH1 (Orbit/Deep/Tight/
Minimal Pulse) keep the link on; the others set per-chain values
and unlink. RANDOM rolls each chain's Duck amount and a
style-weighted shape; locked/off chains keep theirs. The MAIN
visual strip draws three duck curves, coloured per chain (CH1
teal, CH2 green, CH3 blue, matching the bars), each bound to that
chain's Duck % and gated by its Duck Shape, plus a state badge per
chain along the strip's bottom edge: CHn + shape word in the chain
colour, Drive Mode word and a mini Drive amount meter in the mode
colour. CHAIN pages show their own chain's curve; bars/meters are
post per-chain ducking and the GR meter shows the deepest ducking
among chains that are on. Drive Mode is colour-coded everywhere:
Soft teal, Hard red-orange, Fold purple (segment buttons, DRIVE
label and % value). Also fixed: the duck-curve display parameter
enum was 129 instead of 131 (kChainMeter0 spans three parameters),
so the v1.7.4 curve sync wrote into the chain 2 meter - the real
reason that curve never moved on hardware; it is synced correctly
now (the skin binds Duck directly regardless). Radio name labels
(FILTER/DRIVE MODE/DUCK SHAPE) draw over the radio composite now;
they were hidden under it.

v1.7.14 Pump/Tight differentiation: the two shapes sounded
alike because Tight's sqrt depth curve stretched its 70 ms
release to an effective ~140 ms, next to Pump's old 160 ms
linear recovery. Now Pump is the classic deep, long pump
(1 ms attack / 280 ms release, depth^1.375, max 0.95 - bites
deep and swells back through the second half of the beat),
Tight is a short sharp notch (0.3 ms / 45 ms, depth^1.75,
max 0.98 - gain reduction down to 10% about 55 ms after the
kick envelope falls), and Smooth is unchanged (4 ms / 340 ms
S-curve, max 0.85: shallower but slowest). The duck curve
strips are redrawn with the same numbers, including the DSP
depth threshold. Analytic GR recovery (impulse envelope,
Duck 100%): Pump 50%/10% at 155/407 ms, Smooth 243/485 ms,
Tight 21/54 ms. Per-chain visualisation peaks are now
max(|L|,|R|) of the post-chain signal instead of |(L+R)/2|,
so decorrelated stereo tails cannot cancel in the bars.
The bar history fades smoothly to zero on silence/transport
stop instead of freezing the last beat (stale left bars).

v1.3.0 modules, per chain: Delay (tempo-synced 1/4, 1/8, 1/8D, 1/16,
1/16D, 1/32 divisions from the host tempo, feedback repeats darkened
each pass, Amount = wet level + feedback), Filter type LP/HP/BP with
Resonance (Tone is still the cutoff; LP at resonance 0 is the exact
original two one-poles), Drive Mode Soft (original tanh) / Hard clip /
Fold (wavefolder). All defaults (delay Off/0, LP, resonance 0, Soft)
reproduce the v1.2.0 sound, so older projects are unchanged. New
parameters are appended after the existing ones; parameter order/ids
of v1.2.0 are untouched.

v1.4.0 RANDOM / GENERATE ALL, on the RANDOM page: pick a Style
(Orbit, Deep, Tight, Hard, Dub, Industrial), then Generate All rolls
every unlocked chain (on/off count, Amount/Tail/Tone/Drive, filter
type + resonance, drive mode, delay division + amount) plus Duck,
inside constrained ranges written for this plugin so rolls stay
musical (amounts scaled down per chain role, resonance and delay
amount capped). Random 1/2/3 rolls a single chain in the current
style and switches it on. Lock 1/2/3 excludes a chain from both.
Level is never randomised. The switches are momentary: they fire
once and reset to Off. New parameters are appended after the
existing ones; older projects are unchanged.

v1.5.0 BLEND page: Punch Level and Rumble Level (dB, before the glue
compressor) balance the dry punch against the summed tails; Duck
Shape picks the ducking curve - Pump, Smooth or Tight
(v1.7.14 values above; originally Pump 1 ms/160 ms linear,
Tight 0.5 ms/70 ms sqrt, which sounded too similar);
Clip Gain drives the glued mix into a soft clipper (tanh) at the
Clip Ceiling, after the glue compressor, for a rounder, louder
kick. Defaults (Punch 0 dB, Rumble 0 dB, Pump, Clip Gain 0 = clipper
bypassed) reproduce the v1.4.0 sound exactly. The Duck GR meter on
MAIN still shows the ducking amount. New parameters are appended
after the existing ones; older projects are unchanged.

v1.6.0 UI brush-up, Atari style like the Spectrogram launcher: the
MAIN page shows a two-beat waveform history (16 meter columns, orange
tail behind dark dry, scrolling by 1/8 beat), a duck-envelope curve
panel that follows the Duck Shape (Pump/Smooth/Tight) with a live
Duck GR bar, and the Dry/Tail/Duck GR bars below. Static labels are
EmuTOS 8x16 pixel text baked into panel images (the MPC itself only
draws Titillium Web/Roboto, so dynamic value text stays Titillium);
all text is at least 26 px. Font: EmuTOS system font, Copyright
2001-2021 The EmuTOS development team, GPL-2.0-or-later
(assets/emutos-font.h, licence in assets/GPL-2.0.txt); the baked
skin artwork follows that licence, the DSP code is unchanged.
Waveform columns are appended display-only parameters (48-79);
older projects are unchanged. Limits: the waveform is a peak
history at 1/8-beat resolution, not a sample-accurate scope, and
the envelope curve is drawn for a nominal Duck of 65%.

v1.6.1: knob/control name labels on every page are EmuTOS pixel
text baked into skin images at a unified scale 2 (16x32 px per
character, short forms like CH2 AMT / GEN ALL where a cell is
narrow); the dynamic Titillium name label is removed and only
the value text stays Titillium. Segment options (LP/HP/BP,
Soft/Hard/Fold, Pump/Smooth/Tight) and the ABOUT text are pixel
text as well. No DSP or parameter changes.
ABOUT pairs Shu's psychedelic artwork with an Atari/LCD info
column (CuckooParrot logo, pixel text) and the icon is the
recomposed square artwork (skins/rumble_icon.png, also browser_images/
soundsmode.png + trackedit.png - note the MPC only shows
browser images for instruments, effects keep the generic FX
icon), and pixel text throughout.

v1.6.5: icon adopts the recomposed square artwork
(assets/icon_art.webp) as-is
in skins/rumble_icon.png (512 px; 1024 px preview:
rumble_icon_preview.png) and browser_images/. ABOUT main art
(assets/about_art.png) unchanged, original orientation.
No DSP or parameter changes.

v1.6.2: icon redrawn (original artwork) in a vibrant psychedelic
flower-power direction - swirling neon petals over a deep-purple
sunburst, peace-sign centre, wavy rumble rings and a thin sine as
the waveform hint; bold outlines so it still reads at 64 px.
Updated in skins/rumble_icon.png, the ABOUT panel and
browser_images/. No DSP or parameter changes.

v1.6.4: Shu-supplied psychedelic artwork (assets/about_art.png -
woman blowing a dandelion waveform under a sun, round flowers,
swaying pattern) is now the ABOUT art (left of the LCD info
column with logo/version/credit in Atari pixel text) and the
icon: a square crop on her profile + flower + waveform breath,
chosen over sun/wave crops because the silhouette still reads at
64 px. No peace sign. Updated in skins/rumble_icon.png (1024 px
preview: rumble_icon_preview.png), the ABOUT panel and
browser_images/. No DSP or parameter changes.

v1.6.3: icon iteration - a swaying psychedelic pattern is now the
ground of the mark: flowing wavy concentric bands (phase-shifted
per band so the disc undulates), neon contour lines on the wave
crests, and a wavy stripe down each petal. Original artwork,
peace-flower centre unchanged, still readable at 64 px. Updated in
skins/rumble_icon.png (1024 px preview: rumble_icon_preview.png),
the ABOUT panel and browser_images/. No DSP or parameter changes.

v1.7.0 modern UI (after Claude mockups, Serum-2-like depth):
dark plum background, orange knobs (pink Duck, cream Level),
yellow ON toggles, orange/pink segment buttons, cream pixel
labels. MAIN and CHAIN1/2/3 get a top visual strip so chains
are adjusted while watching: 1 beat of layered 3D-ish bars
(dry white back row, CH1 teal, CH2 green, CH3 blue front rows
on MAIN; dry / ALL / that chain on CHAIN pages), the duck
curve for the current Duck Shape drawn over the bars, and
DRY/ALL/GR meters at the right (CHAIN pages add that chain's
meter). Duck and Duck Shape controls join every CHAIN page,
Duck Shape joins MAIN. Per-chain history/meter display
parameters are appended (80-130); existing parameter order/ids
and all DSP are unchanged, older projects sound the same.
Limits: bars are baked 3D-shaded meter images (the MPC skin
cannot render real 3D), history is 1/16-beat peak columns,
the duck curve was nominal (Duck 65%; fixed in v1.7.4), and preview renders
meters as grey placeholders - bar motion is hardware-only.
ABOUT artwork unchanged.

v1.7.1 tie-dye variant: original procedurally generated psychedelic
swirl background (blue/purple/cyan/green/yellow/red, formula-drawn
in make_skin.py, not copied from any existing pedal artwork),
pedal-like light knobs, and dark plates baked behind every control
cell so cream labels/values stay readable. Visual strip, layered
3D-ish bars, layout, DSP and parameters are unchanged from v1.7.0;
older projects sound the same.

v1.7.2 Atari values + calmer tie-dye: parameter values join the
name labels as EmuTOS pixel text, baked as film strips bound
directly to each parameter (frame = round(normalised *
(frames-1))): 101 frames read 0..100 % exactly, 301/241/181
frames read dB in 0.1 steps, enum strips read Delay Div and
Style. Scale 3 (24x48 px per character; INDUSTRIAL squeezed to
fit), cream on the dark control plates. The Titillium value
labels are removed from the knob/toggle definitions (toggle
ON/OFF was already pixel text in the toggle image); radio
segment labels were already pixel. No appended display
parameters, no DSP change, older projects sound the same - the
strip follows the parameter itself, as the duck curve already
did. Tie-dye background desaturated toward grey and dimmed a
little for calmer readability. Limits: values quantise to the
strip steps (1 %, 0.1 dB - the same precision the Titillium
labels showed); the knob long-press overlay still uses the
MPC's own text.

v1.7.3 presets: eight more built-in programs using the 3 chains,
delay/filter/drive modules and BLEND (North Floor 98 = two rolling chains
with 1/16 + dotted-1/8 delay; Warehouse = three long chains;
Dub Pressure = dotted/quarter delays, smooth duck; Industrial Floor
= fold/hard + bandpass/highpass clang, clipped ceiling; Minimal
Pulse = one short clean chain, tight duck; Acid Room = resonant
bandpass pair; Submarine = very dark long pair; Broken Chain =
fold/hard, short-division delays, tight duck). Existing Orbit/Deep/
Tight/Triple Stack values unchanged; DSP, parameters and UI unchanged.

v1.7.5 bubble title: the MAIN 'RUMBLE / 1 BEAT 3 CHAINS' title is
large white retro bubble lettering with a dark-blue outline, baked
into the tie-dye background as artwork (original procedural
rendering: DejaVu Sans Bold glyphs inflated and rounded in
make_skin.py, wavy baseline; no pedal artwork or display font
copied). Clearly background art, not controls. DSP and parameters
unchanged.

v1.7.4 duck curve follows Duck %: the curve over the bars was a
3-frame strip following Duck Shape only, drawn at a nominal
Duck 65 %, so turning Duck did not move it. It is now a
303-frame strip (Pump/Smooth/Tight x Duck 0..100 %, depth
scales with Duck %, 0 % flat) bound to appended display
parameter 131 (= shape*101 + duck%), synced in the DSP on
Duck/Duck Shape parameter changes (knob, automation, RANDOM
rolls, preset/state load) and checked once per process block.
One 970x47 px-frame strip (14241 px tall, supersampled) is
stretched to the MAIN and CHAIN bounds. MAIN chain-amount
cells gain a green/grey dot bound to each Chain On parameter.
The MAIN 'RUMBLE 1 BEAT 3 CHAINS' title is no longer a plated
card (it read like controls): it is baked into the tie-dye
background as psychedelic artwork (wavy rings, round daisies,
waveform line, no plate or border).
Display audit: everything else already reflects its parameter
immediately - knob arcs and Atari value strips (Tone,
Resonance, Delay Amt, Style, Clip Gain/Ceiling included),
segment selection (Filter, Drive Mode, Duck Shape), toggles
(Chain On, Lock, Random, Generate), Delay Div/Style word
strips, and the meters / 1-beat bar history notified from
process(). There is no filter-response curve display to go
stale, and no clip-activity meter (Clip Gain/Ceiling knobs
and values do follow); the bar history intentionally holds
the last beat in silence. DSP and existing parameter
order/ids unchanged; older projects sound the same and the
curve resyncs on load.

v1.7.6 Q-Link audit: MAIN Q-Link groups match the visual
3-column layout (Level/Amount, Duck/Chain 2 Amount,
Duck Shape/Chain 3 Amount); no Q-Link rectangle over the
RUMBLE title art or visual strip. CHAIN/RANDOM/BLEND verified
against their grids; Program Mode lists musical parameters.

v1.7.7 Q-Link grouping: MAIN banks by row - group 1
Level/Duck/Duck Shape, group 2 Amount/Chain 2 Amount/
Chain 3 Amount - with wide row rectangles that stop before
the RUMBLE title art. RANDOM banks by pair: Style+Generate
All, Random 1+Lock 1, Random 2+Lock 2, Random 3+Lock 3,
each pair its own bank on its first two knobs. BLEND
group 1 is Punch/Rumble/Clip Gain/Clip Ceiling, group 2
Duck+Duck Shape. CHAIN banks by row (Bank Direction
RowTopDown everywhere;
ui.json qlinkGroups "rows", RANDOM pairs hand-set in
make_skin.py). DSP and parameters unchanged.

v1.7.13 ABOUT tidy:
the ABOUT panel (artwork, logos, text) sits 16 px lower,
vertically centred on the page background (26 px margins).
ABOUT also gets its own plate-free background: it used to
reuse the MAIN background, and MAIN's baked-in control
plates protruded below the panel looking like stray
buttons. DSP and parameters unchanged.

v1.7.12 unified margins:
RANDOM and BLEND share MAIN's exact two-row geometry - tall
240 px visualisation strip (y45-285), controls at y324/484 -
so the strip-to-plate gap is 33 px on MAIN/RANDOM/BLEND and
28 px on CHAIN1-3, instead of RANDOM/BLEND's old 60 px.
Bottom plate margin matches MAIN (~31 px); Q-Link rectangles
follow, grouping unchanged. DSP and parameters unchanged;
older projects sound the same.

v1.7.11 controls lowered:
controls on MAIN, CHAIN1-3, RANDOM and BLEND sit lower,
opening a clear gap under the visualisation strip
(MAIN/CHAIN +24 px, RANDOM/BLEND +56 px; bottom margins
rebalanced). Q-Link rectangles and the MAIN logo centring
follow the control rows. DSP and parameters unchanged;
older projects sound the same.

v1.7.10 MAIN logo centred:
the MAIN title-column logo is lowered and vertically
centred in the space beside the two control rows; the
ABOUT logo is unchanged. DSP and parameters unchanged;
older projects sound the same.

v1.7.9 Shu-supplied logo + background:
Shu supplied the finished transparent 'Rumble / 1 Beat 3
Chains' logo (assets/rumble_logo.png) and the sun/
dandelions/daisies/waves background
(assets/rumble_background.jpg), replacing the v1.7.8
Grok-artwork crop/motif. The background is cover-cropped,
dimmed (x0.55) and desaturated (grey blend 0.35) on every
page under the dark control plates, flipped per page; the
logo sits bright in the MAIN title column (no Q-Link
rectangle over it) and in ABOUT under the CuckooParrot
mark. Resident visualisation, Q-Link grouping and the
Duck-bound duck curve unchanged; DSP and parameters
unchanged; older projects sound the same.

v1.7.8 resident visualisation + curve fix + Grok artwork:
the 1-beat strip (layered dry/CH1/CH2/CH3 bars, duck curve,
DRY/ALL/GR meters) now sits on RANDOM and BLEND as well as
MAIN/CHAIN, so rolls and blend tweaks happen while watching;
controls moved down two rows, Q-Link grouping unchanged
(RANDOM pairs, BLEND left block + Duck pair, rectangles
shifted below the strip). The duck curve did not move on
hardware when it was driven by plugin-written display
parameter 131 (303-frame strip): it is now three 101-frame
strips (Pump/Smooth/Tight) bound directly to the Duck
parameter, shown one at a time via IndexedEnabling on Duck
Shape, exactly like the Atari Duck % readout - knob, Q-Link,
automation, RANDOM rolls and presets all move it. Param 131
is still synced for state compatibility but drives nothing.
Backgrounds are Shu's Grok artwork (assets/rumble_logo_art.jpg:
sun, dandelions, daisies, orange-pink-purple waves) dimmed
and desaturated under the dark control plates; the MAIN
title column carries the artwork's own 'Rumble / 1 Beat 3
Chains' lettering crop at full brightness. DSP and
parameters unchanged; older projects sound the same.
