// Rumble - a rumble-kick insert effect by CuckooParrot & Musey
//
// Signal flow (all DSP written from scratch, textbook structures):
//   dry input passes through untouched (the punch stays dry)
//   tail send = mono sum of input
//     -> Schroeder reverb (4 feedback combs + 2 allpasses per side)
//     -> lowpass (Tone: keeps only the low rumble, 60..450 Hz)
//     -> soft drive (tanh)
//     -> ducked by an envelope follower on the input itself
//        (no sidechain input needed: the kick ducks its own tail,
//         so the tail blooms between kicks instead of masking them)
//   Per chain (v1.3.0 modules, all defaulting to the v1.2.0 sound):
//   filter type LP/HP/BP + resonance (LP at resonance 0 is the exact
//   original two one-poles), drive mode soft/hard/fold, and a
//   tempo-synced feedback delay after the drive (Off / amount 0).
//   Three such chains can run in parallel (chain 1 = the original
//   Amount/Tail/Tone/Drive parameters, chains 2/3 appended later);
//   their tails sum into the glue compressor. Since v1.8.0 each
//   chain also has its own Duck amount + Duck Shape (chain 1 keeps
//   the original Duck / Duck Shape parameters, chains 2/3 use
//   appended ones), so e.g. CH1 Tight / CH2 Pump / CH3 Smooth can
//   divide the work. MAIN shows CH1 Duck and CHAIN1 shows CH1
//   Duck / Duck Shape (BLEND dropped them in v1.9.1; parameters
//   and DSP unchanged). Old projects: an appended
//   "Duck Linked" flag defaults on (absent in old state), and while
//   it is on, CH1 Duck/Shape changes copy to chains 2/3 - the old
//   global behaviour - until a chain 2/3 Duck control is touched,
//   which unlinks. Built-in programs set all three explicitly.
//   v1.4.0: RANDOM (per chain) and GENERATE ALL (whole setup in a
//   chosen style) momentary switches roll new chain settings inside
//   constrained, musical ranges written for this plugin; a per-chain
//   Lock keeps a chain out of both. Level is never randomised.
//   dry + sum(Amount_i * tail_i) -> light feedforward glue compressor
//        (envelope detector, ~2:1 above -14 dBFS)
//   v1.5.0 BLEND: Punch / Rumble levels before the glue, Duck Shape
//   (Pump / Smooth / Tight; see v1.7.14 below), and a soft clipper
//   after the
//   glue (Clip Gain into a Clip Ceiling; gain 0 = bypassed exactly).
//   All Blend defaults reproduce the v1.4.0 sound bit for bit.
// Knobs: Level, Amount, Tail, Tone, Drive, Duck. Wide sweet spots.
// v1.7.0 modern UI: visual strip on MAIN + CHAIN pages (1-beat
// layered 3D-ish bars: dry / ALL / per-chain rows, duck curve,
// DRY/ALL/GR meters) so chains are adjusted while watching.
// v1.7.4: the duck curve follows Duck % as well as Duck Shape
// (appended display parameter 131 = shape*101 + duck%, 303-frame
// film strip, depth scales with Duck %; DSP unchanged).
// v1.7.8: that curve did not move on hardware, so the skin now
// binds three 101-frame curve strips directly to Duck, gated
// by IndexedEnabling on Duck Shape (see make_skin.py); param
// 131 is still synced below for state compatibility only.
// v1.7.14: Pump and Tight differentiated (they sounded alike:
// Tight's sqrt depth turned its 70 ms release into an effective
// ~140 ms, next to Pump's 160 ms linear). Pump is now the classic
// deep, long pump (1 ms / 280 ms, depth^1.375, max 0.95: bites
// deep, swells back through the second half of the beat); Tight
// is a short sharp notch (0.3 ms / 45 ms, depth^1.75, max 0.98:
// GR down to 10% in ~55 ms
// after the kick envelope falls); Smooth unchanged (4 ms / 340 ms S-curve,
// max 0.85, shallower but slowest). Curve strips in make_skin.py
// use the same numbers. Per-chain viz peaks are now max(|L|,|R|)
// instead of |(L+R)/2|, so decorrelated stereo tails cannot
// cancel in the bars/meters (display only; audio unchanged).
// The bar history also fades smoothly to zero on silence /
// transport stop instead of freezing the last beat (stale
// left-side bars after stopping playback).
// v1.8.1: preset/program (and state) changes sometimes left the
// graph stale. Cause: the framework's setProgram()/state load set
// every parameter (display wave/meter parameters included, to the
// program's zeros) without any audioMasterAutomate notification,
// so the host UI could keep showing the old bars/curves/badges;
// worse, reset() restored the wave rows from those zeroed
// parameters but left the "already sent" caches untouched, so
// updateWave()/updateMeters() then suppressed notifications for
// any column whose new value was close to the stale cached one -
// the graph could stay wrong indefinitely. Fix: bulk external
// parameter changes (a program/state load sets 137 parameters in
// a row; a knob sets one) and reset() schedule a forced refresh
// on the next process block - sent caches invalidated, current
// meter/wave values written back, every parameter notified once,
// plus requestDisplayUpdate(). A 1 s periodic safety net also
// re-notifies the display parameters and asks for a display
// update. DSP and parameters unchanged.
// Meters: Dry / Tail / Duck GR levels are written into display-only
// parameters (appended after the knobs) that drive Meter components in
// the hand-written skin (skins/TUI.json, see make_skin.py). They stay
// automatable and the host is notified at ~30 Hz: a Meter bound to a
// parameter nobody notifies about does not move (Spectrogram lesson).
// v1.9.0 Sub Guard (BLEND, default 50 %): a minimal safety net on
// the summed wet tail only - the dry punch is never touched. A
// 1st-order DC/subsonic highpass (8 Hz at the default, 5..11 Hz
// across the knob) removes DC/subsonic energy, and a linked-stereo
// excursion estimate (120 Hz lowpass detector + leaky integrator
// normalised at 45 Hz, after Sub Garden's much fuller master-stage
// care) eases the whole wet tail down only when low-frequency
// build-up is excessive. No crossover split (so no phasey seam),
// slow gain movement (no pumping at normal levels), and 0 % is an
// exact bypass. Appended parameters 137/138; old projects load
// with the transparent default. The BLEND meter shows Sub Guard
// gain reduction (square-root display scaling, v1.9.3, so the
// first few percent are visible instead of a 4 px sliver).
// v1.9.3 recalibration: hardware showed the v1.9.0 threshold was
// above realistic wet-tail levels (Orbit/Triple Stack detector
// peaks ~0.46-0.50, Deep ~0.84 in kick renders, against old
// thresholds of +1.5 dB at 50 % and -3 dB at 100 %), so even
// 100 % appeared dead on normal presets. The threshold is now
// 0 dB at the 50 % default and -7.5 dB at 100 %, with a gentler
// strength curve; normal presets stay unguarded at 50 %, while
// 100 % visibly catches Deep/Submarine and hot Orbit tails.

#include "mpc_plugin.h"
#include "dsp/math.h"
#include "dsp/smoother.h"

#include <algorithm>
#include <cmath>
#include <atomic>
#include <cstdint>
#include <chrono>
#include <cstring>

using namespace mpc;
using namespace mpc::dsp;

namespace {
enum ParamIndex {
    kLevel = 0,  // dB, parameter 0: harmless when nudged by the host
    kAmount,     // 0..100 tail level
    kTail,       // 0..100 reverb decay length
    kTone,       // 0..100 tail lowpass cutoff (dark..less dark)
    kDrive,      // 0..100 tail saturation
    kDuck,       // 0..100 how much the kick ducks its own tail
    kDryMeter,   // display only, 0..1 dry peak (written by audio thread)
    kTailMeter,  // display only, 0..1 tail peak after ducking
    kDuckMeter,  // display only, 0..1 ducking gain reduction
    // Appended in v1.2.0 (parameter order/ids above are permanent):
    kChain1On,   // bool, chain 1 (Amount/Tail/Tone/Drive above) on/off
    kChain2On, kChain2Amount, kChain2Tail, kChain2Tone, kChain2Drive,
    kChain3On, kChain3Amount, kChain3Tail, kChain3Tone, kChain3Drive,
    // Appended in v1.3.0, per chain: delay div/amount, filter type,
    // resonance, drive mode. Defaults = v1.2.0 sound exactly.
    kChain1DelayDiv, kChain1DelayAmt, kChain1Filter, kChain1Reso, kChain1DriveMode,
    kChain2DelayDiv, kChain2DelayAmt, kChain2Filter, kChain2Reso, kChain2DriveMode,
    kChain3DelayDiv, kChain3DelayAmt, kChain3Filter, kChain3Reso, kChain3DriveMode,
    // Appended in v1.4.0: RANDOM / GENERATE ALL (momentary switches,
    // reset to 0 after firing) and per-chain locks.
    kStyle,      // choice: Orbit/Deep/Tight/Hard/Dub/Industrial
    kGenerate,   // bool trigger: roll all unlocked chains in the style
    kRandom1, kRandom2, kRandom3,  // bool triggers, one chain each
    kLock1, kLock2, kLock3,        // bool: chain excluded from rolls
    // Appended in v1.5.0: BLEND page. Defaults = v1.4.0 sound.
    kPunchLevel,   // dB, dry punch level before the glue
    kRumbleLevel,  // dB, summed tail level before the glue
    kDuckShape,    // choice: Pump (original) / Smooth / Tight
    kClipGain,     // dB, drive into the clipper (0 = bypass)
    kClipCeiling,  // dB, soft-clip ceiling
    // Appended in v1.6.0: waveform history, display only.
    // 16 columns over two beats, dry peaks then tail peaks.
    kWaveDry0,   // +0..15
    kWaveTail0 = kWaveDry0 + 16,  // +0..15 (summed tail, "ALL")
    // Appended in v1.7.0: per-chain history + meters, display only.
    kWaveCh0 = kWaveTail0 + 16,   // chain n: kWaveCh0 + n*16 + 0..15
    kChainMeter0 = kWaveCh0 + 48, // +0..2 per-chain peak meters
    // Appended in v1.7.4: duck-curve display, shape*101 + duck%
    // (0..302), synced from Duck / Duck Shape; drives the
    // 303-frame curve film strip on MAIN + CHAIN pages.
    kDuckCurve = kChainMeter0 + 3,  // 131 (was implicitly 129:
    // kChainMeter0 spans 3 parameters, so the curve sync used to
    // write into the chain 2 meter - why the v1.7.4 curve strip
    // never moved on hardware; the skin binds Duck directly now,
    // but the display parameter is synced correctly again)
    // Appended in v1.8.0: per-chain Duck for chains 2/3 (chain 1
    // keeps kDuck / kDuckShape above) + the link flag that gives
    // old projects the old global-duck behaviour (see header).
    kChain2Duck, kChain2DuckShape,
    kChain3Duck, kChain3DuckShape,
    kDuckLinked,  // bool, default on: CH1 duck drives CH2/CH3 too
    // Appended in v1.9.0: Sub Guard amount + its GR meter.
    kSubGuard,      // 0..100, default 50; 0 = exact bypass
    kSubGuardMeter, // display only, 0..1 gain reduction
    kNumParams = kSubGuardMeter + 1
};

constexpr int kCombs = 4;
constexpr int kAllpass = 2;
constexpr int kCombBase[kCombs] = { 1116, 1188, 1277, 1356 };
constexpr int kApBase[kAllpass] = { 556, 441 };
constexpr int kMaxDelay = 8192;
constexpr int kDelayBuf = 98304;  // ~2.2 s at 44.1 kHz: 1/4 note down to ~27 BPM
// Delay divisions in quarter notes; index 0 = Off.
constexpr float kDelayBeats[7] = { 0.0f, 1.0f, 0.5f, 0.75f, 0.25f, 0.375f, 0.125f };

struct Comb {
    float buf[kMaxDelay] = { 0 };
    int len = 1000, pos = 0;
    float lp = 0.0f;
    float process(float in, float feedback, float damp)
    {
        float out = buf[pos];
        lp += (1.0f - damp) * (out - lp);
        buf[pos] = in + lp * feedback;
        if (++pos >= len) pos = 0;
        return out;
    }
    void clear() { std::memset(buf, 0, sizeof(buf)); lp = 0.0f; pos = 0; }
};

struct Allpass {
    float buf[kMaxDelay] = { 0 };
    int len = 500, pos = 0;
    float process(float in)
    {
        float bufOut = buf[pos];
        float out = bufOut - in;
        buf[pos] = in + bufOut * 0.5f;
        if (++pos >= len) pos = 0;
        return out;
    }
    void clear() { std::memset(buf, 0, sizeof(buf)); pos = 0; }
};

struct Envelope {
    float env = 0.0f;
    float atk = 0.01f, rel = 0.001f;
    void setTimes(float attackSec, float releaseSec, float sr)
    {
        atk = 1.0f - std::exp(-1.0f / (attackSec * sr));
        rel = 1.0f - std::exp(-1.0f / (releaseSec * sr));
    }
    float process(float x)
    {
        float a = std::fabs(x);
        env += (a > env ? atk : rel) * (a - env);
        return env;
    }
    void clear() { env = 0.0f; }
};

// Minimal RBJ biquad for the Sub Guard wet-path highpass and its
// lowpass detector. Coefficients are set once per process block;
// state is flushed of denormals so a silent tail costs nothing and
// cannot sing.
struct Biquad {
    float b0 = 1.0f, b1 = 0.0f, b2 = 0.0f, a1 = 0.0f, a2 = 0.0f;
    float x1 = 0.0f, x2 = 0.0f, y1 = 0.0f, y2 = 0.0f;
    void set(float nb0, float nb1, float nb2, float na1, float na2)
    { b0 = nb0; b1 = nb1; b2 = nb2; a1 = na1; a2 = na2; }
    float process(float x)
    {
        if (!std::isfinite(x)) x = 0.0f;
        float y = b0 * x + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2;
        x2 = x1; x1 = x; y2 = y1; y1 = y;
        if (std::fabs(y1) < 1.0e-20f) y1 = 0.0f;
        if (std::fabs(y2) < 1.0e-20f) y2 = 0.0f;
        return std::isfinite(y) ? y : 0.0f;
    }
    void clear() { x1 = x2 = y1 = y2 = 0.0f; }
};
void butterworth(Biquad& f, float hz, float sr, bool highpass)
{
    const float w = 6.2831853f * hz / sr;
    const float cw = std::cos(w), sw = std::sin(w);
    const float alpha = sw / (2.0f * 0.70710678f);
    const float a0 = 1.0f + alpha;
    if (highpass)
        f.set(((1.0f + cw) * 0.5f) / a0, -(1.0f + cw) / a0,
              ((1.0f + cw) * 0.5f) / a0, (-2.0f * cw) / a0,
              (1.0f - alpha) / a0);
    else
        f.set(((1.0f - cw) * 0.5f) / a0, (1.0f - cw) / a0,
              ((1.0f - cw) * 0.5f) / a0, (-2.0f * cw) / a0,
              (1.0f - alpha) / a0);
}
// 1st-order DC blocker for the wet tail: deliberately gentler
// than a 2nd-order highpass - less phase shift in the audible
// rumble band (so the tail/dry relationship barely moves), while
// DC and the deepest subsonic energy are still removed.
struct DcBlocker {
    float a = 0.999f, x1 = 0.0f, y1 = 0.0f;
    void setHz(float hz, float sr)
    { a = std::exp(-6.2831853f * hz / sr); }
    float process(float x)
    {
        if (!std::isfinite(x)) x = 0.0f;
        float y = a * (y1 + x - x1);
        x1 = x; y1 = y;
        if (std::fabs(y1) < 1.0e-20f) y1 = 0.0f;
        return std::isfinite(y) ? y : 0.0f;
    }
    void clear() { x1 = y1 = 0.0f; }
};
} // namespace

class Rumble : public mpc::Plugin
{
public:
    Rumble() : mpc::Plugin(makeInfo())
    {
        addParam(floatParam("level", "Level", -24.0f, 6.0f, 0.0f, "dB", 1));
        addParam(floatParam("amount", "Amount", 0.0f, 100.0f, 55.0f, "%", 0));
        addParam(floatParam("tail", "Tail", 0.0f, 100.0f, 55.0f, "%", 0));
        addParam(floatParam("tone", "Tone", 0.0f, 100.0f, 40.0f, "%", 0));
        addParam(floatParam("drive", "Drive", 0.0f, 100.0f, 30.0f, "%", 0));
        addParam(floatParam("duck", "Duck", 0.0f, 100.0f, 65.0f, "%", 0));
        // Display-only meters: keep automatable so the host tracks changes.
        addParam(floatParam("dry_meter", "Dry Meter", 0.0f, 1.0f, 0.0f, "", 2));
        addParam(floatParam("tail_meter", "Tail Meter", 0.0f, 1.0f, 0.0f, "", 2));
        addParam(floatParam("duck_meter", "Duck Meter", 0.0f, 1.0f, 0.0f, "", 2));
        // v1.2.0: three chains. Chain 1 reuses Amount/Tail/Tone/Drive
        // (defaults unchanged, so old projects sound the same);
        // chains 2/3 default off.
        addParam(boolParam("chain1_on", "Chain 1 On", true));
        addParam(boolParam("chain2_on", "Chain 2 On", false));
        addParam(floatParam("chain2_amount", "Chain 2 Amount", 0.0f, 100.0f, 35.0f, "%", 0));
        addParam(floatParam("chain2_tail", "Chain 2 Tail", 0.0f, 100.0f, 70.0f, "%", 0));
        addParam(floatParam("chain2_tone", "Chain 2 Tone", 0.0f, 100.0f, 25.0f, "%", 0));
        addParam(floatParam("chain2_drive", "Chain 2 Drive", 0.0f, 100.0f, 40.0f, "%", 0));
        addParam(boolParam("chain3_on", "Chain 3 On", false));
        addParam(floatParam("chain3_amount", "Chain 3 Amount", 0.0f, 100.0f, 25.0f, "%", 0));
        addParam(floatParam("chain3_tail", "Chain 3 Tail", 0.0f, 100.0f, 40.0f, "%", 0));
        addParam(floatParam("chain3_tone", "Chain 3 Tone", 0.0f, 100.0f, 60.0f, "%", 0));
        addParam(floatParam("chain3_drive", "Chain 3 Drive", 0.0f, 100.0f, 15.0f, "%", 0));
        // v1.3.0 modules per chain (defaults keep the v1.2.0 sound).
        const char* pre[3] = { "chain1", "chain2", "chain3" };
        const char* nm[3] = { "", "C2 ", "C3 " };
        for (int n = 0; n < 3; ++n)
        {
            auto id = [&](const char* suf) { return std::string(pre[n]) + suf; };
            auto label = [&](const char* suf) { return std::string(nm[n]) + suf; };
            addParam(choiceParam(id("_delay_div").c_str(), label("Delay Div").c_str(),
                                 { "Off", "1/4", "1/8", "1/8D", "1/16", "1/16D", "1/32" }, 0));
            addParam(floatParam(id("_delay_amt").c_str(), label("Delay Amt").c_str(), 0.0f, 100.0f, 0.0f, "%", 0));
            addParam(choiceParam(id("_filter").c_str(), label("Filter").c_str(),
                                 { "LP", "HP", "BP" }, 0));
            addParam(floatParam(id("_reso").c_str(), label("Resonance").c_str(), 0.0f, 100.0f, 0.0f, "%", 0));
            addParam(choiceParam(id("_drive_mode").c_str(), label("Drive Mode").c_str(),
                                 { "Soft", "Hard", "Fold" }, 0));
        }

        // v1.4.0 random/generate controls (triggers default off).
        addParam(choiceParam("style", "Style",
                             { "Orbit", "Deep", "Tight", "Hard", "Dub", "Industrial" }, 0));
        addParam(boolParam("generate", "Generate All", false));
        addParam(boolParam("random1", "Random 1", false));
        addParam(boolParam("random2", "Random 2", false));
        addParam(boolParam("random3", "Random 3", false));
        addParam(boolParam("lock1", "Lock 1", false));
        addParam(boolParam("lock2", "Lock 2", false));
        addParam(boolParam("lock3", "Lock 3", false));
        // v1.5.0 Blend (defaults keep the v1.4.0 sound exactly).
        addParam(floatParam("punch_level", "Punch Level", -24.0f, 6.0f, 0.0f, "dB", 1));
        addParam(floatParam("rumble_level", "Rumble Level", -24.0f, 6.0f, 0.0f, "dB", 1));
        addParam(choiceParam("duck_shape", "Duck Shape",
                             { "Pump", "Smooth", "Tight" }, 0));
        addParam(floatParam("clip_gain", "Clip Gain", 0.0f, 24.0f, 0.0f, "dB", 1));
        addParam(floatParam("clip_ceiling", "Clip Ceiling", -18.0f, 0.0f, -3.0f, "dB", 1));
        for (int c = 0; c < 16; ++c)
        {
            addParam(floatParam(("wave_dry_" + std::to_string(c)).c_str(),
                                ("Wave Dry " + std::to_string(c + 1)).c_str(),
                                0.0f, 1.0f, 0.0f, "", 2));
        }
        for (int c = 0; c < 16; ++c)
        {
            addParam(floatParam(("wave_tail_" + std::to_string(c)).c_str(),
                                ("Wave Tail " + std::to_string(c + 1)).c_str(),
                                0.0f, 1.0f, 0.0f, "", 2));
        }
        // v1.7.0 per-chain history rows (CH1 teal / CH2 green /
        // CH3 blue in the visual strip) + per-chain meters.
        for (int n = 0; n < 3; ++n)
            for (int c = 0; c < 16; ++c)
                addParam(floatParam(("wave_ch" + std::to_string(n + 1) + "_" + std::to_string(c)).c_str(),
                                    ("Wave CH" + std::to_string(n + 1) + " " + std::to_string(c + 1)).c_str(),
                                    0.0f, 1.0f, 0.0f, "", 2));
        for (int n = 0; n < 3; ++n)
            addParam(floatParam(("chain" + std::to_string(n + 1) + "_meter").c_str(),
                                ("Chain " + std::to_string(n + 1) + " Meter").c_str(),
                                0.0f, 1.0f, 0.0f, "", 2));
        // v1.7.4 duck-curve display: Pump 0..100, Smooth 101..201,
        // Tight 202..302 (shape*101 + duck%). Default = Pump 65%.
        addParam(floatParam("duck_curve", "Duck Curve",
                            0.0f, 302.0f, 65.0f, "", 0));
        // v1.8.0 per-chain Duck (chain 1 = Duck/Duck Shape above).
        // Defaults match the old global defaults (65 % Pump); the
        // Duck Linked flag below copies CH1 over these on old
        // projects whose global Duck was set differently.
        addParam(floatParam("chain2_duck", "C2 Duck", 0.0f, 100.0f, 65.0f, "%", 0));
        addParam(choiceParam("chain2_duck_shape", "C2 Duck Shape",
                             { "Pump", "Smooth", "Tight" }, 0));
        addParam(floatParam("chain3_duck", "C3 Duck", 0.0f, 100.0f, 65.0f, "%", 0));
        addParam(choiceParam("chain3_duck_shape", "C3 Duck Shape",
                             { "Pump", "Smooth", "Tight" }, 0));
        addParam(boolParam("duck_linked", "Duck Linked", true));
        // v1.9.0 Sub Guard: appended, so old projects (which have
        // no value for it) load at the transparent 50 % default.
        addParam(floatParam("sub_guard", "Sub Guard", 0.0f, 100.0f,
                            50.0f, "%", 0));
        addParam(floatParam("sub_guard_meter", "Sub Guard Meter",
                            0.0f, 1.0f, 0.0f, "", 2));
        rngState_ = (uint32_t)std::chrono::steady_clock::now()
                        .time_since_epoch().count() | 1u;

        // Plain values in parameter order (meters 0; chains 2/3 off
        // except in Triple Stack).
        addProgram("Orbit", { 0, 55, 55, 40, 30, 65, 0, 0, 0,
                              1, 0, 35, 70, 25, 40, 0, 25, 40, 60, 15,
                              0,0,0,0,0, 0,0,0,0,0, 0,0,0,0,0,
                              0,0,0,0,0,0,0,0, 0,0,0,0,-3,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0, 65 , 65, 0, 65, 0, 1, 50, 0});
        addProgram("Deep", { 0, 75, 85, 18, 45, 55, 0, 0, 0,
                              1, 0, 35, 70, 25, 40, 0, 25, 40, 60, 15,
                              0,0,0,0,0, 0,0,0,0,0, 0,0,0,0,0,
                              0,0,0,0,0,0,0,0, 0,0,0,0,-3,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0, 55 , 55, 0, 55, 0, 1, 50, 0});
        addProgram("Tight", { 0, 40, 28, 55, 20, 85, 0, 0, 0,
                              1, 0, 35, 70, 25, 40, 0, 25, 40, 60, 15,
                              0,0,0,0,0, 0,0,0,0,0, 0,0,0,0,0,
                              0,0,0,0,0,0,0,0, 0,0,0,0,-3,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0, 85 , 85, 0, 85, 0, 1, 50, 0});
        addProgram("Triple Stack", { 0, 40, 50, 35, 25, 65, 0, 0, 0,
                              1, 1, 30, 78, 20, 45, 1, 22, 35, 65, 15,
                              0,0,0,0,0, 0,0,0,0,0, 0,0,0,0,0,
                              0,0,0,0,0,0,0,0, 0,0,0,0,-3,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
                              0,0,0, 65 , 60, 1, 75, 2, 0, 50, 0});
        // v1.7.3: eight more programs. Existing four above are
        // untouched; levels/clip ceilings keep peaks in check.
        addProgram("North Floor 98", { -1, 58, 62, 38, 32, 72, 0, 0, 0, 1, 1, 34, 74, 24, 38, 0, 25, 40, 60, 15, 4, 18, 0, 12,
                              0, 3, 22, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 3, -3, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 72 , 68, 0, 72, 0, 0, 50, 0});
        addProgram("Warehouse", { -2, 62, 88, 30, 38, 58, 0, 0, 0, 1, 1, 38, 92, 18, 30, 1, 24, 60, 48, 20, 2, 25, 0, 5,
                              0, 1, 30, 0, 0, 0, 3, 20, 2, 25, 0, 1, 0, 0, 0, 0, 0, 0, 0, -1, 0, 1, 2, -4, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 159 , 52, 1, 66, 2, 0, 50, 0});
        addProgram("Dub Pressure", { -1, 52, 80, 26, 28, 62, 0, 0, 0, 1, 1, 36, 86, 20, 22, 1, 20, 55, 55, 12, 3, 42, 0, 10,
                              0, 1, 38, 0, 5, 0, 5, 30, 2, 35, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, -3, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 163 , 55, 1, 70, 0, 0, 50, 0});
        addProgram("Industrial Floor", { -3, 55, 45, 48, 72, 55, 0, 0, 0, 1, 1, 38, 60, 38, 80, 1, 28, 35, 62, 65, 5, 30, 2, 45,
                              2, 4, 35, 2, 55, 2, 6, 28, 1, 40, 1, 5, 0, 0, 0, 0, 0, 0, 0, -2, -2, 0, 6, -6, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 55 , 48, 2, 62, 0, 0, 50, 0});
        addProgram("Minimal Pulse", { 0, 34, 30, 58, 12, 88, 0, 0, 0, 1, 0, 35, 70, 25, 40, 0, 25, 40, 60, 15, 4, 20, 0, 18,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 1, -2, 2, 2, -3, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 290 , 88, 2, 88, 2, 1, 50, 0});
        addProgram("Acid Room", { -1, 48, 58, 66, 42, 68, 0, 0, 0, 1, 1, 30, 72, 52, 35, 0, 25, 40, 60, 15, 5, 32, 2, 68,
                              0, 3, 26, 2, 55, 1, 0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 4, -4, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 68 , 60, 2, 68, 0, 0, 50, 0});
        addProgram("Submarine", { -1, 70, 95, 10, 35, 50, 0, 0, 0, 1, 1, 40, 90, 14, 28, 0, 25, 40, 60, 15, 0, 0, 0, 0,
                              0, 1, 18, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, -1, 0, 1, 0, -3, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 151 , 44, 1, 50, 1, 0, 50, 0});
        addProgram("Broken Chain", { -2, 45, 38, 55, 60, 78, 0, 0, 0, 1, 1, 32, 66, 34, 70, 1, 22, 28, 70, 50, 6, 45, 2, 40,
                              2, 5, 40, 1, 30, 1, 4, 38, 2, 60, 2, 5, 0, 0, 0, 0, 0, 0, 0, -1, -3, 2, 5, -6, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 280 , 70, 0, 84, 2, 0, 50, 0});
    }

    // Momentary RANDOM / GENERATE switches: fire on the rising edge.
    // The switch itself is reset at the top of the next process()
    // block (not here: a parameter that resets inside its own change
    // callback never displays "On", so hosts/tools probing the value
    // display cannot tell it is a bool switch at all).
    void parameterChanged(int index, float plainValue) override
    {
        // v1.8.1: a program/state load sets every parameter from
        // outside in one burst (139 calls, no host notification);
        // a knob/Q-Link/automation move sets one or a few. Count
        // external changes between process blocks; a burst means
        // "preset changed", so force a full display refresh on
        // the next block (see forceDisplayRefresh). Our own
        // display writes are guarded by internalWriteDepth_.
        if (internalWriteDepth_.load(std::memory_order_relaxed) == 0
            && bulkParamChanges_.fetch_add(1, std::memory_order_relaxed) + 1 >= 8)
            refreshPending_.store(true, std::memory_order_relaxed);
        // Duck / Duck Shape moves (knob, automation, RANDOM's
        // put(kDuck), preset/state load) resync the curve display.
        // set(kDuckCurve) re-enters here with kDuckCurve and falls
        // through, so no recursion.
        if (index == kDuck || index == kDuckShape) syncDuckCurve();
        // v1.8.0 Duck link: while linked (the default, and the
        // state old projects load in, since they have no
        // duck_linked value), CH1 Duck/Shape drives chains 2/3 -
        // exactly the old global behaviour, automation included.
        // Touching a chain 2/3 Duck control unlinks (state/program
        // loads set those parameters explicitly, so they unlink
        // too, before their stored duck_linked value arrives).
        if (!linkCopying_)
        {
            if ((index == kDuck || index == kDuckShape)
                && get(kDuckLinked) > 0.5f)
                copyDuckToChains();
            else if (index >= kChain2Duck && index <= kChain3DuckShape
                     && get(kDuckLinked) > 0.5f)
                setInternal(kDuckLinked, 0.0f);
        }
        if (index < kGenerate || index > kRandom3) return;
        const int slot = index - kGenerate;
        const bool on = plainValue >= 0.5f;
        const bool rising = on && !triggerPrev_[slot];
        triggerPrev_[slot] = on;
        if (!rising) return;
        if (index == kGenerate) rollAll();
        else rollChain(index - kRandom1, (int)(get(kStyle) + 0.5f), true);
    }

private:
    // set()/setNormalised() for our own writes, so parameterChanged
    // does not mistake them for an external bulk (preset) change.
    void setInternal(int index, float plain)
    {
        internalWriteDepth_.fetch_add(1, std::memory_order_relaxed);
        set(index, plain);
        internalWriteDepth_.fetch_sub(1, std::memory_order_relaxed);
    }
    void setNormalisedInternal(int index, float norm)
    {
        internalWriteDepth_.fetch_add(1, std::memory_order_relaxed);
        setNormalised(index, norm);
        internalWriteDepth_.fetch_sub(1, std::memory_order_relaxed);
    }

    // v1.8.1 forced display refresh after a preset/program/state
    // change (see header): write the current meter/wave state back
    // into the display parameters, invalidate the sent caches so
    // the next meter/wave push cannot be suppressed, notify the
    // host about every parameter once (bars, curves, badges,
    // meters and value readouts all re-read), and ask for a
    // display update. Runs at the top of a process block; 139
    // notifications once per preset change is nothing.
    void forceDisplayRefresh()
    {
        syncDuckCurve();
        static const int kMeterParam[7] = { kDryMeter, kTailMeter, kDuckMeter,
                                            kChainMeter0, kChainMeter0 + 1,
                                            kChainMeter0 + 2, kSubGuardMeter };
        for (int m = 0; m < 7; ++m)
        {
            meterSent_[m] = meter_[m];
            setNormalisedInternal(kMeterParam[m], meter_[m]);
        }
        for (int c = 0; c < 16; ++c)
        {
            waveDrySent_[c] = waveDry_[c];
            waveTailSent_[c] = waveTail_[c];
            setNormalisedInternal(kWaveDry0 + c, waveDry_[c]);
            setNormalisedInternal(kWaveTail0 + c, waveTail_[c]);
            for (int n = 0; n < 3; ++n)
            {
                waveChSent_[n][c] = waveCh_[n][c];
                setNormalisedInternal(kWaveCh0 + n * 16 + c, waveCh_[n][c]);
            }
        }
        for (int i = 0; i < kNumParams; ++i)
            notifyHostParameterChanged(i);
        requestDisplayUpdate();
    }

    // Periodic safety net (1 s): re-notify only the display
    // parameters (meters, wave rows, duck curve) and ask the host
    // to re-read values, so a missed notification anywhere heals
    // within a second without spamming musical parameters (which
    // the host could record as automation).
    void periodicDisplayRefresh()
    {
        syncDuckCurve();
        notifyHostParameterChanged(kDryMeter);
        notifyHostParameterChanged(kTailMeter);
        notifyHostParameterChanged(kDuckMeter);
        notifyHostParameterChanged(kSubGuardMeter);
        for (int n = 0; n < 3; ++n)
            notifyHostParameterChanged(kChainMeter0 + n);
        for (int c = 0; c < 16; ++c)
        {
            notifyHostParameterChanged(kWaveDry0 + c);
            notifyHostParameterChanged(kWaveTail0 + c);
            for (int n = 0; n < 3; ++n)
                notifyHostParameterChanged(kWaveCh0 + n * 16 + c);
        }
        notifyHostParameterChanged(kDuckCurve);
        requestDisplayUpdate();
    }

    // Keep display parameter 131 = shape*101 + duck% so the curve
    // film strip tracks both controls. Called from
    // parameterChanged (knob/automation/random/preset) and once
    // per process() block as a safety net (e.g. a state load that
    // restored Duck/Shape without a change callback we saw).
    // Only writes/notifies when the frame actually changes.
    void syncDuckCurve()
    {
        int shape = (int)(get(kDuckShape) + 0.5f);
        shape = shape < 0 ? 0 : (shape > 2 ? 2 : shape);
        int duckPct = (int)(get(kDuck) + 0.5f);
        duckPct = duckPct < 0 ? 0 : (duckPct > 100 ? 100 : duckPct);
        const float frame = (float)(shape * 101 + duckPct);
        if (std::fabs(get(kDuckCurve) - frame) > 0.01f)
        {
            setInternal(kDuckCurve, frame);
            notifyHostParameterChanged(kDuckCurve);
        }
    }

    // Copy CH1 Duck/Shape to chains 2/3 (Duck link, above).
    // Guarded so the copies do not unlink themselves.
    void copyDuckToChains()
    {
        linkCopying_ = true;
        const int dst[4] = { kChain2Duck, kChain2DuckShape,
                             kChain3Duck, kChain3DuckShape };
        const float src[4] = { get(kDuck), get(kDuckShape),
                               get(kDuck), get(kDuckShape) };
        for (int i = 0; i < 4; ++i)
            if (std::fabs(get(dst[i]) - src[i]) > 0.01f)
            {
                setInternal(dst[i], src[i]);
                notifyHostParameterChanged(dst[i]);
            }
        linkCopying_ = false;
    }

    // xorshift32; seeded once in the constructor, advanced per roll.
    float rnd()  // 0..1
    {
        uint32_t x = rngState_;
        x ^= x << 13; x ^= x >> 17; x ^= x << 5;
        rngState_ = x;
        return (float)(x >> 8) * (1.0f / 16777216.0f);
    }
    float rndRange(float lo, float hi) { return lo + (hi - lo) * rnd(); }
    bool rndChance(float p) { return rnd() < p; }

    void put(int index, float plain)
    {
        setInternal(index, plain);
        notifyHostParameterChanged(index);
    }

    // Original style recipes: [lo,hi] ranges per knob plus how wild
    // the modules may get. Chain 2/3 amounts are scaled down by role
    // so three chains sum to a rumble, not a landslide.
    struct Style {
        float amount[2], tail[2], tone[2], drive[2], duck[2];
        float resoMax, delayChance, delayAmtMax, bpChance, hpChance;
        float foldChance, hardChance;
        float duckShapeW[3];  // Pump / Smooth / Tight weights
        int minChains, maxChains;
    };
    static const Style& styleDef(int style)
    {
        static const Style styles[6] = {
            // Orbit: round, rolling, mostly one or two chains
            { {40,65},{40,70},{28,52},{15,45},{55,80}, 25,0.25f,30,0.10f,0.0f, 0.0f,0.10f, {0.70f,0.20f,0.10f}, 1,2 },
            // Deep: long, dark, heavy duck so it breathes
            { {55,80},{65,95},{8,30},{25,60},{45,70}, 20,0.15f,25,0.05f,0.0f, 0.0f,0.15f, {0.45f,0.45f,0.10f}, 1,2 },
            // Tight: short tail, brighter, hard ducking, one chain
            { {28,50},{15,40},{42,68},{5,30},{70,95}, 35,0.30f,35,0.15f,0.0f, 0.0f,0.20f, {0.15f,0.05f,0.80f}, 1,1 },
            // Hard: driven, resonant, stacked
            { {45,72},{35,65},{30,58},{45,85},{50,78}, 60,0.35f,40,0.25f,0.05f, 0.15f,0.45f, {0.50f,0.10f,0.40f}, 2,3 },
            // Dub: spacious, dotted delays, softer drive
            { {38,62},{55,88},{22,48},{10,38},{48,72}, 40,0.75f,55,0.20f,0.05f, 0.0f,0.05f, {0.30f,0.60f,0.10f}, 2,2 },
            // Industrial: folded/hard, bandpass clang, all three chains
            { {42,70},{30,70},{25,65},{50,90},{40,70}, 70,0.50f,50,0.40f,0.15f, 0.45f,0.35f, {0.35f,0.10f,0.55f}, 3,3 },
        };
        return styles[style < 0 ? 0 : (style > 5 ? 5 : style)];
    }

    void rollChain(int n, int style, bool turnOn)
    {
        if (get(kLock1 + n) > 0.5f) return;
        const Style& st = styleDef(style);
        const float role = n == 0 ? 1.0f : (n == 1 ? 0.72f : 0.55f);
        const int amt = n == 0 ? kAmount : (n == 1 ? kChain2Amount : kChain3Amount);
        const int on = n == 0 ? kChain1On : (n == 1 ? kChain2On : kChain3On);
        const int mod = kChain1DelayDiv + n * 5;
        if (turnOn) put(on, 1.0f);
        put(amt,     rndRange(st.amount[0], st.amount[1]) * role);
        put(amt + 1, rndRange(st.tail[0], st.tail[1]));
        put(amt + 2, rndRange(st.tone[0], st.tone[1]));
        put(amt + 3, rndRange(st.drive[0], st.drive[1]));
        // Modules: filter mostly LP; BP/HP only with a sane cutoff.
        int filter = 0;
        const float fr = rnd();
        if (fr < st.hpChance) filter = 1;
        else if (fr < st.hpChance + st.bpChance) filter = 2;
        put(mod + 2, (float)filter);
        put(mod + 3, filter == 0 ? rndRange(0.0f, st.resoMax)
                                 : rndRange(15.0f, st.resoMax));
        const float dr = rnd();
        put(mod + 4, dr < st.foldChance ? 2.0f
                     : (dr < st.foldChance + st.hardChance ? 1.0f : 0.0f));
        // Delay: musical divisions only, amount capped by style.
        if (rndChance(st.delayChance))
        {
            static const int divs[6] = { 4, 3, 2, 5, 1, 6 };  // 1/16 1/8D 1/8 1/16D 1/4 1/32
            static const float w[6] = { 0.30f, 0.55f, 0.75f, 0.88f, 0.96f, 1.0f };
            const float r = rnd();
            int div = divs[5];
            for (int i = 0; i < 6; ++i) if (r < w[i]) { div = divs[i]; break; }
            put(mod, (float)div);
            put(mod + 1, rndRange(12.0f, st.delayAmtMax));
        }
        else { put(mod, 0.0f); put(mod + 1, 0.0f); }
        // Per-chain Duck (v1.8.0): amount from the style range,
        // shape weighted per style, so chains divide the work
        // (e.g. a Tight chain under a Pump chain). Rolling a
        // chain 2/3 duck unlinks it from CH1 via parameterChanged.
        const int duckIdx = n == 0 ? kDuck
                            : (n == 1 ? kChain2Duck : kChain3Duck);
        put(duckIdx, rndRange(st.duck[0], st.duck[1]));
        const float sr2 = rnd();
        put(duckIdx == kDuck ? kDuckShape : duckIdx + 1,
            sr2 < st.duckShapeW[0] ? 0.0f
            : (sr2 < st.duckShapeW[0] + st.duckShapeW[1] ? 1.0f : 2.0f));
    }

    void rollAll()
    {
        const int style = (int)(get(kStyle) + 0.5f);
        const Style& st = styleDef(style);
        int chains = st.minChains;
        if (st.maxChains > st.minChains && rndChance(0.5f)) ++chains;
        for (int n = 0; n < 3; ++n)
        {
            if (get(kLock1 + n) > 0.5f) continue;  // locked: untouched
            const int on = n == 0 ? kChain1On : (n == 1 ? kChain2On : kChain3On);
            if (n < chains) rollChain(n, style, true);
            else put(on, 0.0f);
        }
        // Duck is rolled per chain inside rollChain now; locked
        // and switched-off chains keep theirs.
    }

public:

    void prepare(double sampleRate, int) override
    {
        sr_ = (float)sampleRate;
        const float scale = sr_ / 44100.0f;
        // Chain 1 keeps the original lengths exactly; chains 2/3 are
        // stretched/shrunk so the three tails decorrelate.
        const float chainScale[3] = { 1.0f, 1.13f, 0.87f };
        for (int n = 0; n < 3; ++n)
        {
            for (int ch = 0; ch < 2; ++ch)
            {
                for (int c = 0; c < kCombs; ++c)
                {
                    int len = (int)((kCombBase[c] + ch * 23) * scale * chainScale[n]);
                    comb_[n][ch][c].len = len < 16 ? 16 : (len > kMaxDelay ? kMaxDelay : len);
                }
                for (int a = 0; a < kAllpass; ++a)
                {
                    int len = (int)((kApBase[a] + ch * 17) * scale * chainScale[n]);
                    ap_[n][ch][a].len = len < 16 ? 16 : (len > kMaxDelay ? kMaxDelay : len);
                }
            }
        }
        // Duck shapes (v1.7.14, see header): Pump deep/long,
        // Smooth slow/gentle (unchanged), Tight short notch.
        Envelope pump; pump.setTimes(0.001f, 0.28f, sr_);
        duckAtk_[0] = pump.atk; duckRel_[0] = pump.rel;
        Envelope smooth; smooth.setTimes(0.004f, 0.34f, sr_);
        duckAtk_[1] = smooth.atk; duckRel_[1] = smooth.rel;
        Envelope tight; tight.setTimes(0.0003f, 0.045f, sr_);
        duckAtk_[2] = tight.atk; duckRel_[2] = tight.rel;
        compEnv_.setTimes(0.005f, 0.12f, sr_);
        // Sub Guard detector/gain ballistics: fast enough to catch
        // a swelling tail, slow enough not to pump with the beat.
        subGuardEnv_.setTimes(0.003f, 0.18f, sr_);
        subGuardAtk_ = 1.0f - std::exp(-1.0f / (0.005f * sr_));
        subGuardRel_ = 1.0f - std::exp(-1.0f / (0.35f * sr_));
        subGuardSmooth_ = 1.0f - std::exp(-1.0f / (0.02f * sr_));
        volume_.setTime(10.0f, sampleRate);
        volume_.snap(dbToGain(get(kLevel)));
        reset();
        syncDuckCurve();
    }

    void reset() override
    {
        for (int n = 0; n < 3; ++n)
        {
            for (int ch = 0; ch < 2; ++ch)
            {
                for (auto& c : comb_[n][ch]) c.clear();
                for (auto& a : ap_[n][ch]) a.clear();
                lp1_[n][ch] = lp2_[n][ch] = 0.0f;
                svf1_[n][ch] = svf2_[n][ch] = 0.0f;
                dlyLp_[n][ch] = 0.0f;
                std::memset(dly_[n][ch], 0, sizeof(dly_[n][ch]));
            }
            dlyPos_[n] = 0;
        }
        for (int n = 0; n < 3; ++n) duckEnv_[n].clear();
        compEnv_.clear();
        for (int ch = 0; ch < 2; ++ch)
        {
            subGuardHp_[ch].clear();
            subGuardLp_[ch].clear();
            subGuardExc_[ch] = 0.0f;
        }
        subGuardEnv_.clear();
        subGuardGain_ = 1.0f;
        subGuardAmt_ = get(kSubGuard) * 0.01f;
        // Duck link backstop: an old project whose CH1 Duck was
        // never re-set after load still syncs chains 2/3 here
        // (reset runs after state load, before processing).
        if (get(kDuckLinked) > 0.5f) copyDuckToChains();
        compGain_ = 1.0f;
        // Keep restored meter display values (like the wave rows
        // below): the v1.8.1 forced refresh writes meter_ back
        // into the parameters, so zeroing here would clobber a
        // state load's meter values before the host re-reads them.
        {
            static const int kMeterParam[7] = { kDryMeter, kTailMeter, kDuckMeter,
                                                kChainMeter0, kChainMeter0 + 1,
                                                kChainMeter0 + 2, kSubGuardMeter };
            for (int m = 0; m < 7; ++m) meter_[m] = get(kMeterParam[m]);
        }
        meterFrames_ = 0;
        for (int c = 0; c < 16; ++c)  // keep restored display values
        {
            waveDry_[c] = get(kWaveDry0 + c); waveTail_[c] = get(kWaveTail0 + c);
            for (int n = 0; n < 3; ++n) waveCh_[n][c] = get(kWaveCh0 + n * 16 + c);
        }
        waveAccDry_ = waveAccTail_ = 0.0f;
        waveAccCh_[0] = waveAccCh_[1] = waveAccCh_[2] = 0.0f;
        waveFrames_ = 0;
        // v1.8.1: reset runs after a program/state load (and on
        // resume). The display parameters were just overwritten
        // without host notification, so the sent caches no longer
        // describe what the UI shows: invalidate them and force
        // a full refresh on the next process block.
        for (int m = 0; m < 7; ++m) meterSent_[m] = -1.0f;
        for (int c = 0; c < 16; ++c)
        {
            waveDrySent_[c] = waveTailSent_[c] = -1.0f;
            for (int n = 0; n < 3; ++n) waveChSent_[n][c] = -1.0f;
        }
        bulkParamChanges_.store(0, std::memory_order_relaxed);
        refreshPending_.store(true, std::memory_order_relaxed);
        volume_.snap(dbToGain(get(kLevel)));
    }

    void process(mpc::ProcessContext& ctx) override
    {
        const float* inL = ctx.numInputs > 0 ? ctx.inputs[0] : nullptr;
        const float* inR = ctx.numInputs > 1 ? ctx.inputs[1] : inL;
        float* outL = ctx.outputs[0];
        float* outR = ctx.numOutputs > 1 ? ctx.outputs[1] : nullptr;
        if (!inL) { for (int i = 0; i < ctx.numFrames; ++i) { outL[i] = 0.0f; if (outR) outR[i] = 0.0f; } return; }

        // Reset momentary RANDOM/GENERATE switches (see above).
        for (int t = kGenerate; t <= kRandom3; ++t)
            if (get(t) > 0.5f) { setInternal(t, 0.0f); notifyHostParameterChanged(t); }

        // v1.8.1: forced refresh after a preset/program/state
        // burst, plus the 1 s periodic safety net (see header).
        if (refreshPending_.exchange(false, std::memory_order_relaxed))
            forceDisplayRefresh();
        bulkParamChanges_.store(0, std::memory_order_relaxed);
        refreshFrames_ += ctx.numFrames;
        if (refreshFrames_ >= (int)sr_)
        {
            refreshFrames_ = 0;
            periodicDisplayRefresh();
        }
        syncDuckCurve();  // curve display follows Duck % + Shape
        volume_.setTarget(dbToGain(get(kLevel)));
        // Per-chain Duck amount + Shape (v1.8.0). Chain 1 uses
        // the original Duck / Duck Shape parameters.
        const int duckIdx[3] = { kDuck, kChain2Duck, kChain3Duck };
        const int shapeIdx[3] = { kDuckShape, kChain2DuckShape,
                                  kChain3DuckShape };
        float duckAmt[3];
        int duckShape[3];
        for (int n = 0; n < 3; ++n)
        {
            duckAmt[n] = get(duckIdx[n]) * 0.01f;
            int sh = (int)(get(shapeIdx[n]) + 0.5f);
            duckShape[n] = sh < 0 ? 0 : (sh > 2 ? 2 : sh);
            duckEnv_[n].atk = duckAtk_[duckShape[n]];
            duckEnv_[n].rel = duckRel_[duckShape[n]];
        }
        const float punchGain = dbToGain(get(kPunchLevel));
        const float rumbleGain = dbToGain(get(kRumbleLevel));
        const float clipGainDb = get(kClipGain);
        const bool clipOn = clipGainDb > 0.01f;
        const float clipDrive = dbToGain(clipGainDb);
        const float clipCeil = dbToGain(get(kClipCeiling));
        // Sub Guard (v1.9.0): amount is smoothed per sample below;
        // filter coefficients follow the target amount once per
        // block (5 Hz at 1 %, 8 Hz at the 50 % default, 11 Hz at
        // 100 % - all below the audible rumble band, so the tail's
        // character is preserved while DC/subsonic energy goes).
        const float subGuardTarget = get(kSubGuard) * 0.01f;
        const float subGuardHz = 5.0f + 6.0f * subGuardTarget;
        for (int ch = 0; ch < 2; ++ch)
        {
            subGuardHp_[ch].setHz(subGuardHz, sr_);
            butterworth(subGuardLp_[ch], 120.0f, sr_, false);
        }
        const float subGuardLeak = std::exp(-6.2831853f * 12.0f / sr_);
        const float subGuardScale = 6.2831853f * 45.0f / sr_;

        if (ctx.transport.tempoValid && ctx.transport.bpm > 20.0 && ctx.transport.bpm < 400.0)
            bpm_ = (float)ctx.transport.bpm;
        struct ChainCoef { bool on; float amount, feedback, damp, lpCoeff, drive, driveGain, driveNorm;
                           int filter, driveMode, delayLen; float reso, svfG, svfK, delayAmt, delayFb; };
        const int amtIdx[3] = { kAmount, kChain2Amount, kChain3Amount };
        const int onIdx[3] = { kChain1On, kChain2On, kChain3On };
        ChainCoef cc[3];
        for (int n = 0; n < 3; ++n)
        {
            const float tail = get(amtIdx[n] + 1) * 0.01f;
            const float tone = get(amtIdx[n] + 2) * 0.01f;
            cc[n].on = get(onIdx[n]) > 0.5f;
            cc[n].amount = get(amtIdx[n]) * 0.01f;
            cc[n].feedback = 0.62f + tail * 0.32f;
            cc[n].damp = 0.45f - tail * 0.25f;
            const float cutoff = 60.0f * std::pow(7.5f, tone);
            cc[n].lpCoeff = 1.0f - std::exp(-6.2831853f * cutoff / sr_);
            cc[n].drive = get(amtIdx[n] + 3) * 0.01f;
            cc[n].driveGain = 1.0f + cc[n].drive * 6.0f;
            cc[n].driveNorm = 1.0f / fastTanh(cc[n].driveGain * 0.7f);
            const int mod = kChain1DelayDiv + n * 5;
            const int div = (int)(get(mod) + 0.5f);
            cc[n].delayAmt = get(mod + 1) * 0.01f;
            cc[n].delayFb = 0.25f + cc[n].delayAmt * 0.45f;
            cc[n].delayLen = 0;
            if (div > 0 && div < 7)
            {
                int len = (int)(kDelayBeats[div] * 60.0f / bpm_ * sr_);
                cc[n].delayLen = len < 16 ? 16 : (len > kDelayBuf - 1 ? kDelayBuf - 1 : len);
            }
            if (div != lastDiv_[n])  // no stale repeats at the old division
            {
                lastDiv_[n] = div;
                for (int ch = 0; ch < 2; ++ch)
                { std::memset(dly_[n][ch], 0, sizeof(dly_[n][ch])); dlyLp_[n][ch] = 0.0f; }
            }
            cc[n].filter = (int)(get(mod + 2) + 0.5f);
            cc[n].reso = get(mod + 3) * 0.01f;
            cc[n].svfG = std::tan(3.14159265f * cutoff / sr_);
            cc[n].svfK = 1.4142f * (1.0f - cc[n].reso) + 0.15f * cc[n].reso;
            cc[n].driveMode = (int)(get(mod + 4) + 0.5f);
            if (cc[n].on && !chainWasOn_[n])  // fresh start, no stale tail
                for (int ch = 0; ch < 2; ++ch)
                {
                    for (auto& c : comb_[n][ch]) c.clear();
                    for (auto& a : ap_[n][ch]) a.clear();
                    lp1_[n][ch] = lp2_[n][ch] = 0.0f;
                    svf1_[n][ch] = svf2_[n][ch] = 0.0f;
                    dlyLp_[n][ch] = 0.0f;
                    std::memset(dly_[n][ch], 0, sizeof(dly_[n][ch]));
                }
            chainWasOn_[n] = cc[n].on;
        }
        float dryPeak = 0.0f, tailPeak = 0.0f, duckPeak = 0.0f;
        float subGuardPeak = 0.0f;
        float chainPeak[3] = { 0.0f, 0.0f, 0.0f };

        for (int i = 0; i < ctx.numFrames; ++i)
        {
            const float dryL = inL[i];
            const float dryR = inR[i];
            const float mono = 0.5f * (dryL + dryR);

            float wet[2] = { 0.0f, 0.0f };
            float chainWet[3][2] = {};
            for (int n = 0; n < 3; ++n)
            {
                if (!cc[n].on) continue;  // off chains cost no CPU
                for (int ch = 0; ch < 2; ++ch)
                {
                    float sum = 0.0f;
                    for (int c = 0; c < kCombs; ++c)
                        sum += comb_[n][ch][c].process(mono * 0.25f, cc[n].feedback, cc[n].damp);
                    float v = sum * 0.25f;
                    for (int a = 0; a < kAllpass; ++a)
                        v = ap_[n][ch][a].process(v);
                    lp1_[n][ch] += cc[n].lpCoeff * (v - lp1_[n][ch]);
                    lp2_[n][ch] += cc[n].lpCoeff * (lp1_[n][ch] - lp2_[n][ch]);
                    // TPT state-variable filter, always running so its
                    // state is warm when type/resonance change; LP with
                    // resonance 0 keeps the original one-poles exactly.
                    const float g = cc[n].svfG, k = cc[n].svfK;
                    const float v3 = v - svf2_[n][ch];
                    const float v1 = (svf1_[n][ch] + g * v3) / (1.0f + g * (g + k));
                    const float v2 = svf2_[n][ch] + g * v1;
                    svf1_[n][ch] = 2.0f * v1 - svf1_[n][ch];
                    svf2_[n][ch] = 2.0f * v2 - svf2_[n][ch];
                    if (cc[n].filter == 1)      v = v - k * v1 - v2;          // HP
                    else if (cc[n].filter == 2) v = v1 * (0.7f + cc[n].reso); // BP
                    else if (cc[n].reso > 0.001f) v = v2;                     // LP+reso
                    else v = lp2_[n][ch];                                     // original
                    if (cc[n].drive > 0.01f)
                    {
                        const float x = v * cc[n].driveGain;
                        if (cc[n].driveMode == 1)       // hard clip
                            v = mpc::dsp::clamp(x * 1.5f, -1.0f, 1.0f) * 0.7f;
                        else if (cc[n].driveMode == 2)  // wavefold
                        {
                            float y = mpc::dsp::clamp(x, -4.0f, 4.0f);
                            while (y > 1.0f || y < -1.0f)
                                y = y > 1.0f ? 2.0f - y : -2.0f - y;
                            v = y * 0.7f;
                        }
                        else                            // soft (original)
                            v = fastTanh(x) * cc[n].driveNorm * 0.7f;
                    }
                    if (cc[n].delayLen > 0)
                    {
                        int rp = dlyPos_[n] - cc[n].delayLen;
                        if (rp < 0) rp += kDelayBuf;
                        const float delayed = dly_[n][ch][rp];
                        dlyLp_[n][ch] += 0.35f * (delayed - dlyLp_[n][ch]);  // darken repeats
                        dly_[n][ch][dlyPos_[n]] = v + dlyLp_[n][ch] * cc[n].delayFb;
                        v += delayed * cc[n].delayAmt * 0.8f;
                    }
                    chainWet[n][ch] = v * cc[n].amount * 1.6f;
                    // summed after per-chain ducking below
                }
            }

            for (int n = 0; n < 3; ++n)
                if (++dlyPos_[n] >= kDelayBuf) dlyPos_[n] = 0;
            // Per-chain duck gain: each chain's own envelope
            // follower (attack/release per its Duck Shape) and
            // depth curve. Depth curves (v1.7.14): Pump
            // depth^1.375 over a 280 ms release = deep bite, late
            // swell; Tight depth^1.75 over 45 ms = notch gone in
            // ~80 ms (the old sqrt stretched Tight to Pump's
            // timescale); Smooth S-curve, gentler bite.
            float duckGain[3];
            float grMax = 0.0f;
            for (int n = 0; n < 3; ++n)
            {
                const float env = duckEnv_[n].process(mono);
                float depth = (env - 0.08f) * 1.22f;
                depth = depth < 0.0f ? 0.0f : (depth > 1.0f ? 1.0f : depth);
                float duckMax = 0.95f;  // Pump
                if (duckShape[n] == 1)      // Smooth
                { depth = depth * depth * (3.0f - 2.0f * depth); duckMax = 0.85f; }
                else if (duckShape[n] == 2) // Tight
                { depth = depth * std::sqrt(depth) * std::sqrt(std::sqrt(depth)); duckMax = 0.98f; }
                else                        // Pump: depth^1.375, no pow()
                { depth = depth * std::sqrt(std::sqrt(depth)) * std::sqrt(std::sqrt(std::sqrt(depth))); }
                duckGain[n] = 1.0f - duckAmt[n] * duckMax * depth;
                // GR meter = deepest ducking among chains that are on
                if (cc[n].on && 1.0f - duckGain[n] > grMax)
                    grMax = 1.0f - duckGain[n];
                wet[0] += chainWet[n][0] * duckGain[n];
                wet[1] += chainWet[n][1] * duckGain[n];
            }

            // Sub Guard (v1.9.0) on the summed wet tail only,
            // after Rumble Level so raising that knob is guarded
            // too. The dry punch below is never filtered or
            // gain-reduced by it. At 0 % this is an exact bypass
            // (the pre-v1.9.0 sound); the amount is smoothed so
            // automating it cannot click.
            subGuardAmt_ += subGuardSmooth_
                            * (subGuardTarget - subGuardAmt_);
            float guardedWet[2] = { wet[0] * rumbleGain,
                                    wet[1] * rumbleGain };
            if (subGuardAmt_ > 0.0005f || subGuardGain_ < 0.9995f)
            {
                for (int ch = 0; ch < 2; ++ch)
                    guardedWet[ch] = subGuardHp_[ch].process(guardedWet[ch]);
                // Excursion estimate per channel (linked gain
                // below, so the stereo image cannot tilt): a
                // 120 Hz lowpass detector feeding a leaky
                // integrator normalised at 45 Hz - lower
                // frequencies count for more cone movement.
                float exc = 0.0f;
                for (int ch = 0; ch < 2; ++ch)
                {
                    const float low = subGuardLp_[ch].process(guardedWet[ch]);
                    subGuardExc_[ch] = subGuardExc_[ch] * subGuardLeak
                                       + low * subGuardScale;
                    if (std::fabs(subGuardExc_[ch]) < 1.0e-20f)
                        subGuardExc_[ch] = 0.0f;
                    exc = std::max(exc, std::fabs(subGuardExc_[ch]));
                }
                const float excEnv = subGuardEnv_.process(exc);
                // Threshold/strength from the knob (v1.9.3
                // recalibration; see header): at the 50 % default
                // the threshold is 0 dB excursion estimate, above
                // Orbit/Deep/Tight/Triple Stack kick-render peaks
                // (~0.27-0.84) so normal presets are not gain-
                // reduced at all, while Submarine (~1.22) and
                // stacked/hot settings are eased down. 100 %
                // lowers the threshold to -7.5 dB, where a hot
                // Orbit tail (~0.46-0.50) just engages and Deep
                // (~0.84) is clearly caught; near 0 % the high
                // threshold only catches accidents. Strength is
                // gentler than v1.9.0 so the lower threshold does
                // not turn the guard into an always-on compressor.
                const float thrDb = 7.5f - 15.0f * subGuardAmt_;
                const float thr = dbToGain(thrDb);
                const float strength = 0.20f + 0.30f * subGuardAmt_;
                float target = 1.0f;
                if (excEnv > thr)
                    // Soft rational ratio (no per-sample pow()):
                    // ~2 dB over -> ~1 dB back at the default,
                    // growing gently rather than hard-limiting.
                    target = 1.0f / (1.0f + strength
                                     * (excEnv / thr - 1.0f));
                target = std::max(target, 0.18f);  // never mute the tail
                const float gc = target < subGuardGain_
                                     ? subGuardAtk_ : subGuardRel_;
                subGuardGain_ += gc * (target - subGuardGain_);
                guardedWet[0] *= subGuardGain_;
                guardedWet[1] *= subGuardGain_;
            }
            else
            {
                // Fully bypassed: keep detector state clean so
                // re-enabling starts from silence, not a stale tail.
                for (int ch = 0; ch < 2; ++ch)
                {
                    subGuardHp_[ch].clear();
                    subGuardLp_[ch].clear();
                    subGuardExc_[ch] = 0.0f;
                }
                subGuardEnv_.clear();
                subGuardGain_ = 1.0f;
            }
            const float subGr = 1.0f - subGuardGain_;
            if (subGr > subGuardPeak) subGuardPeak = subGr;

            // Viz peaks are max(|L|,|R|), not |(L+R)/2|: the
            // per-chain rows are post-chain (on/amount/tail/tone/
            // drive/filter/delay all included, then duck + Rumble
            // level), and decorrelated stereo tails must not
            // cancel each other in the display. The ALL/tail row
            // is post-Sub-Guard, i.e. what actually leaves.
            const float ad = std::max(std::fabs(dryL), std::fabs(dryR));
            if (ad > dryPeak) dryPeak = ad;
            const float at = std::max(std::fabs(guardedWet[0]),
                                      std::fabs(guardedWet[1]));
            if (at > tailPeak) tailPeak = at;
            for (int n = 0; n < 3; ++n)
            {
                const float ac = std::max(std::fabs(chainWet[n][0]),
                                          std::fabs(chainWet[n][1]))
                                 * duckGain[n] * rumbleGain;
                if (ac > chainPeak[n]) chainPeak[n] = ac;
            }
            const float gr = grMax;
            if (gr > duckPeak) duckPeak = gr;
            float mixL = dryL * punchGain + guardedWet[0];
            float mixR = dryR * punchGain + guardedWet[1];

            const float det = compEnv_.process(0.5f * (mixL + mixR));
            const float thresh = 0.20f;
            float target = 1.0f;
            if (det > thresh)
                target = (thresh + (det - thresh) * 0.5f) / det;
            const float gc = target < compGain_ ? 0.02f : 0.002f;
            compGain_ += gc * (target - compGain_);

            const float g = volume_.process() * compGain_ * 1.12f;
            float oL = mixL * g;
            float oR = mixR * g;
            if (clipOn)  // soft clipper after the glue; bypassed at gain 0
            {
                oL = clipCeil * fastTanh(oL * clipDrive / clipCeil);
                oR = clipCeil * fastTanh(oR * clipDrive / clipCeil);
            }
            outL[i] = oL;
            if (outR) outR[i] = oR;
        }
        updateMeters(dryPeak, tailPeak, duckPeak, chainPeak,
                     subGuardPeak, ctx.numFrames);
        updateWave(dryPeak, tailPeak, chainPeak, ctx.numFrames,
                   ctx.transport.playing);
    }

    // Peak-hold with decay, pushed to the host at ~30 Hz (not per sample,
    // not even per block). Only notify when the value actually moved.
    void updateMeters(float dry, float tail, float gr,
                      const float chainPeak[3], float subGr, int frames)
    {
        const float decay = std::exp(-(float)frames / (0.25f * sr_));  // ~250 ms fall
        // SUB GR display scaling (v1.9.3): square root, so a
        // real 1 % gain reduction reads as 0.10 (about 22 px on
        // the 220 px BLEND meter) instead of an invisible 2 px.
        // Zero stays exactly zero; the audio gain is unchanged.
        const float peaks[7] = { dry, tail, gr,
                                 chainPeak[0], chainPeak[1], chainPeak[2],
                                 std::sqrt(std::max(0.0f, subGr)) };
        for (int m = 0; m < 7; ++m)
        {
            float v = meter_[m] * decay;
            meter_[m] = peaks[m] > v ? peaks[m] : v;
            if (peaks[m] < 0.001f && meter_[m] < 0.01f)
                meter_[m] = 0.0f;  // no stale residue after stop
            if (meter_[m] > 1.0f) meter_[m] = 1.0f;
        }
        meterFrames_ += frames;
        if (meterFrames_ < (int)(sr_ / 30.0f)) return;
        meterFrames_ = 0;
        static const int kMeterParam[7] = { kDryMeter, kTailMeter, kDuckMeter,
                                            kChainMeter0, kChainMeter0 + 1,
                                            kChainMeter0 + 2, kSubGuardMeter };
        for (int m = 0; m < 7; ++m)
        {
            if (std::fabs(meter_[m] - meterSent_[m]) > 0.005f)
            {
                meterSent_[m] = meter_[m];
                setNormalisedInternal(kMeterParam[m], meter_[m]);
                notifyHostParameterChanged(kMeterParam[m]);
            }
        }
    }

    // Scrolling peak history: one column per 1/16 beat (16 columns
    // = one beat, matching the "1 BEAT" visual strip). Rows: dry,
    // summed tail (ALL) and each chain. A column parameter is only
    // notified when it moved visibly, so the ~37 slices/s at
    // 138 BPM do not flood the host with 80 notifications each.
    void updateWave(float dry, float tail, const float chainPeak[3],
                    int frames, bool playing)
    {
        if (dry > waveAccDry_) waveAccDry_ = dry;
        if (tail > waveAccTail_) waveAccTail_ = tail;
        for (int n = 0; n < 3; ++n)
            if (chainPeak[n] > waveAccCh_[n]) waveAccCh_[n] = chainPeak[n];
        waveFrames_ += frames;
        const int slice = (int)(sr_ * 60.0f / bpm_ / 16.0f);
        if (waveFrames_ < slice) return;
        waveFrames_ = 0;
        // Silence (incl. transport stopped and the tail rung out):
        // fade every column smoothly to zero instead of freezing
        // the last beat, which left stale bars on the left after
        // playback stopped (v1.7.14; previously held by design).
        // Tau ~90 ms, faster when the transport is stopped.
        // Pad audition while stopped still shows: any dry/tail
        // signal above -60 dB takes the scrolling path below.
        if (waveAccDry_ < 0.001f && waveAccTail_ < 0.001f)
        {
            waveAccDry_ = waveAccTail_ = 0.0f;
            waveAccCh_[0] = waveAccCh_[1] = waveAccCh_[2] = 0.0f;
            const float sliceSec = (float)slice / sr_;
            const float fade = std::exp(-sliceSec / (playing ? 0.09f : 0.06f));
            auto fadeRow = [fade](float* row) {
                for (int c = 0; c < 16; ++c)
                {
                    row[c] *= fade;
                    if (row[c] < 0.01f) row[c] = 0.0f;
                }
            };
            fadeRow(waveDry_);
            fadeRow(waveTail_);
            for (int n = 0; n < 3; ++n) fadeRow(waveCh_[n]);
            auto pushFade = [this](int base, const float* row, float* sent) {
                for (int c = 0; c < 16; ++c)
                    if (std::fabs(row[c] - sent[c]) > 0.005f
                        || (row[c] == 0.0f && sent[c] != 0.0f))
                    {
                        sent[c] = row[c];
                        setNormalisedInternal(base + c, row[c]);
                        notifyHostParameterChanged(base + c);
                    }
            };
            pushFade(kWaveDry0, waveDry_, waveDrySent_);
            pushFade(kWaveTail0, waveTail_, waveTailSent_);
            for (int n = 0; n < 3; ++n)
                pushFade(kWaveCh0 + n * 16, waveCh_[n], waveChSent_[n]);
            return;
        }
        auto shiftRow = [](float* row, float acc) {
            for (int c = 0; c < 15; ++c) row[c] = row[c + 1];
            row[15] = acc > 1.0f ? 1.0f : acc;
        };
        shiftRow(waveDry_, waveAccDry_);
        shiftRow(waveTail_, waveAccTail_);
        for (int n = 0; n < 3; ++n) shiftRow(waveCh_[n], waveAccCh_[n]);
        waveAccDry_ = waveAccTail_ = 0.0f;
        waveAccCh_[0] = waveAccCh_[1] = waveAccCh_[2] = 0.0f;
        auto pushRow = [this](int base, const float* row, float* sent) {
            for (int c = 0; c < 16; ++c)
                if (std::fabs(row[c] - sent[c]) > 0.015f)
                {
                    sent[c] = row[c];
                    setNormalisedInternal(base + c, row[c]);
                    notifyHostParameterChanged(base + c);
                }
        };
        pushRow(kWaveDry0, waveDry_, waveDrySent_);
        pushRow(kWaveTail0, waveTail_, waveTailSent_);
        for (int n = 0; n < 3; ++n)
            pushRow(kWaveCh0 + n * 16, waveCh_[n], waveChSent_[n]);
    }
private:
    static mpc::PluginInfo makeInfo()
    {
        mpc::PluginInfo i;
        i.name = "Rumble";
        i.vendor = "CuckooParrot";
        i.uniqueId = MPC_FOURCC('C', 'M', 'u', 'r');
        i.isInstrument = false;
        i.numInputs = 2;
        i.numOutputs = 2;
        return i;
    }

    Comb comb_[3][2][kCombs];
    Allpass ap_[3][2][kAllpass];
    bool chainWasOn_[3] = { true, false, false };
    Envelope duckEnv_[3], compEnv_;
    bool linkCopying_ = false;  // guard: link copies must not unlink
    // v1.8.1 display-refresh bookkeeping (see header). Atomics:
    // parameterChanged can arrive on a host thread while process()
    // runs on the audio thread.
    std::atomic<int> internalWriteDepth_{0};
    std::atomic<int> bulkParamChanges_{0};
    std::atomic<bool> refreshPending_{false};
    int refreshFrames_ = 0;
    float duckAtk_[3] = { 0.01f, 0.01f, 0.01f };
    float duckRel_[3] = { 0.001f, 0.001f, 0.001f };
    Smoother volume_;
    float sr_ = 44100.0f;
    float lp1_[3][2] = {}, lp2_[3][2] = {};
    float svf1_[3][2] = {}, svf2_[3][2] = {};
    float dly_[3][2][kDelayBuf] = {};
    float dlyLp_[3][2] = {};
    int dlyPos_[3] = { 0, 0, 0 };
    int lastDiv_[3] = { 0, 0, 0 };
    float bpm_ = 138.0f;  // fallback until the host reports tempo
    float compGain_ = 1.0f;
    // Sub Guard state (v1.9.0).
    DcBlocker subGuardHp_[2];
    Biquad subGuardLp_[2];
    Envelope subGuardEnv_;
    float subGuardExc_[2] = { 0.0f, 0.0f };
    float subGuardGain_ = 1.0f, subGuardAmt_ = 0.5f;
    float subGuardAtk_ = 0.01f, subGuardRel_ = 0.001f;
    float subGuardSmooth_ = 0.01f;
    float meter_[7] = {}, meterSent_[7] = { -1, -1, -1, -1, -1, -1, -1 };
    int meterFrames_ = 0;
    float waveDry_[16] = {}, waveTail_[16] = {}, waveCh_[3][16] = {};
    float waveDrySent_[16] = {}, waveTailSent_[16] = {}, waveChSent_[3][16] = {};
    float waveAccDry_ = 0.0f, waveAccTail_ = 0.0f, waveAccCh_[3] = {};
    int waveFrames_ = 0;
    uint32_t rngState_ = 0x9E3779B9u;
    bool triggerPrev_[4] = { false, false, false, false };
};

MPC_PLUGIN_ENTRY(Rumble)
