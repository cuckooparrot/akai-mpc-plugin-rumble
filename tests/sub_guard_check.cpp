// Sub Guard regression check (v1.9.3 recalibration).
//
// Loads the native Rumble build, feeds a 138 BPM kick (pitch drop
// 155 -> 45 Hz, one hit per beat) at realistic peak levels, and
// asserts the guard behaviour Shu could not see on hardware with
// the v1.9.0 calibration:
//   * silence stays silent, meter exactly 0;
//   * normal presets at the 50 % default are not gain-reduced
//     (meter 0, RMS within 0.1 dB of the 0 % bypass);
//   * 100 % visibly engages on Orbit/Deep and more on an
//     excessive setting; 50 % catches the excessive setting;
//   * the SUB GR meter parameter (138) rises while playing and
//     falls back after the input stops;
//   * 0 % is deterministic (repeat render sample-identical) with
//     meter 0; all output finite; parameter count/order tail
//     (137 Sub Guard, 138 Sub Guard Meter) unchanged.
//
// Build/run (from the SDK root, after tools/build.py):
//   g++ -std=c++17 -O2 -o /tmp/sub_guard_check \
//       plugins/Rumble/tests/sub_guard_check.cpp -ldl
//   /tmp/sub_guard_check plugins/Rumble/build/native/rumble.so
//
// The minimal VST2 ABI structs below are the publicly documented
// binary layout, duplicated so the test is self-contained.

#include <dlfcn.h>
#include <cmath>
#include <cstdio>
#include <cstring>
#include <string>
#include <vector>
#include <algorithm>
#include <cstdint>

typedef intptr_t VstIntPtr;
typedef int32_t VstInt32;
struct AEffect;
typedef VstIntPtr (*HostCb)(AEffect*, VstInt32, VstInt32, VstIntPtr, void*, float);
typedef VstIntPtr (*Dispatcher)(AEffect*, VstInt32, VstInt32, VstIntPtr, void*, float);
typedef void (*Process)(AEffect*, float**, float**, VstInt32);
typedef void (*SetParam)(AEffect*, VstInt32, float);
typedef float (*GetParam)(AEffect*, VstInt32);
struct AEffect {
    VstInt32 magic; Dispatcher dispatcher; Process process;
    SetParam setParameter; GetParam getParameter;
    VstInt32 numPrograms, numParams, numInputs, numOutputs, flags;
    VstIntPtr resvd1, resvd2; VstInt32 initialDelay, realQualities, offQualities;
    float ioRatio; void* object; void* user; VstInt32 uniqueID, version;
    Process processReplacing; void* processDoubleReplacing; char future[56];
};
struct VstTimeInfo {
    double samplePos, sampleRate, nanoSeconds, ppqPos, tempo;
    double barStartPos, cycleStartPos, cycleEndPos;
    VstInt32 timeSigNumerator, timeSigDenominator, smpteOffset;
    VstInt32 smpteFrameRate, samplesToNextClock, flags;
};
enum { effOpen=0, effClose=1, effSetProgram=2, effGetParamName=8,
       effSetSampleRate=10, effSetBlockSize=11, effMainsChanged=12,
       effString2Parameter=27 };
enum { audioMasterVersion=1, audioMasterGetTime=7 };
static VstTimeInfo ti{};
static VstIntPtr hostcb(AEffect*, VstInt32 op, VstInt32, VstIntPtr, void*, float) {
    if (op == audioMasterVersion) return 2400;
    if (op == audioMasterGetTime) {
        ti.sampleRate = 44100; ti.tempo = 138;
        ti.timeSigNumerator = 4; ti.timeSigDenominator = 4;
        ti.flags = (1<<1)|(1<<9)|(1<<10)|(1<<11)|(1<<13); // playing+ppq+tempo+bars+sig
        return (VstIntPtr)&ti;
    }
    return 0;
}
typedef AEffect* (*MainFn)(HostCb);
static MainFn mainfn;
static int failures = 0;
static void check(bool ok, const std::string& what) {
    std::printf("%s %s\n", ok ? "PASS" : "FAIL", what.c_str());
    if (!ok) failures++;
}
static void setPlain(AEffect* e, int idx, double v) {
    char b[64]; std::snprintf(b, sizeof b, "%.9g", v);
    e->dispatcher(e, effString2Parameter, idx, 0, b, 0);
}
struct Result {
    double rms = 0, peak = 0, meterMax = 0, meterEnd = 0;
    bool finite = true;
    std::vector<float> audio;
};
// program: built-in preset index; inPeak: kick peak (0 = silence);
// sets: plain parameter values; tailSilenceSec: extra silent input
// after the 8 s kick loop (meter fall check); keepAudio: store PCM.
static Result run(int program, float inPeak,
                  std::vector<std::pair<int,double>> sets,
                  double tailSilenceSec = 0, bool keepAudio = false) {
    AEffect* e = mainfn(hostcb);
    e->dispatcher(e, effOpen, 0, 0, nullptr, 0);
    e->dispatcher(e, effSetSampleRate, 0, 0, nullptr, 44100);
    e->dispatcher(e, effSetBlockSize, 0, 128, nullptr, 0);
    e->dispatcher(e, effSetProgram, 0, program, nullptr, 0);
    for (auto& s : sets) setPlain(e, s.first, s.second);
    e->dispatcher(e, effMainsChanged, 0, 1, nullptr, 0);
    const int sr = 44100, block = 128;
    const int frames = sr * 8 + (int)(tailSilenceSec * sr);
    std::vector<float> inL(block), inR(block), outL(block), outR(block);
    float* ins[2] = {inL.data(), inR.data()};
    float* outs[2] = {outL.data(), outR.data()};
    Result r; double sums = 0; long long count = 0;
    const double beat = 60.0 / 138.0;
    for (int pos = 0; pos < frames; pos += block) {
        for (int i = 0; i < block; i++) {
            double t = (pos + i) / (double)sr;
            double v = 0;
            if (t < 8.0 && inPeak > 0) {
                double k = std::fmod(t, beat);
                if (k < 0.5) {
                    double f = 45 + 110 * std::exp(-k * 30);
                    v = inPeak * std::sin(2 * M_PI * f * k) * std::exp(-k * 7);
                }
            }
            inL[i] = inR[i] = (float)v;
        }
        e->processReplacing(e, ins, outs, block);
        r.meterMax = std::max(r.meterMax, (double)e->getParameter(e, 138));
        for (int i = 0; i < block; i++)
            for (float x : {outL[i], outR[i]}) {
                if (!std::isfinite(x)) r.finite = false;
                if (pos < sr * 8) { sums += (double)x * x; count++; }
                r.peak = std::max(r.peak, (double)std::fabs(x));
                if (keepAudio) r.audio.push_back(x);
            }
    }
    r.rms = std::sqrt(sums / count);
    r.meterEnd = e->getParameter(e, 138);
    e->dispatcher(e, effMainsChanged, 0, 0, nullptr, 0);
    e->dispatcher(e, effClose, 0, 0, nullptr, 0);
    return r;
}
static double db(double a, double b) { return 20 * std::log10(a / b); }

int main(int argc, char** argv) {
    if (argc < 2) { std::fprintf(stderr, "usage: %s <rumble.so>\n", argv[0]); return 2; }
    void* h = dlopen(argv[1], RTLD_NOW);
    if (!h) { std::fprintf(stderr, "%s\n", dlerror()); return 2; }
    mainfn = (MainFn)dlsym(h, "VSTPluginMain");
    if (!mainfn) { std::fprintf(stderr, "no VSTPluginMain\n"); return 2; }

    // Parameter count/order tail unchanged (state compatibility).
    {
        AEffect* e = mainfn(hostcb);
        char name[64] = {0};
        e->dispatcher(e, effGetParamName, 137, 0, name, 0);
        bool ok137 = std::strcmp(name, "Sub Guard") == 0;
        std::memset(name, 0, sizeof name);
        e->dispatcher(e, effGetParamName, 138, 0, name, 0);
        check(e->numParams == 139 && ok137 &&
              std::strcmp(name, "Sub Guard Meter") == 0,
              "139 params, 137=Sub Guard, 138=Sub Guard Meter");
        e->dispatcher(e, effClose, 0, 0, nullptr, 0);
    }

    Result sil = run(1, 0.0f, {{137, 100}});
    check(sil.finite && sil.peak == 0 && sil.meterMax == 0,
          "silence: exact zero out, meter 0 at guard 100");

    // Orbit (0) / Deep (1) / Triple Stack (3), kick peak 0.5:
    // 50 % transparent, 100 % visibly engages (Orbit/Deep).
    for (int prog : {0, 1, 3}) {
        Result g0 = run(prog, 0.5f, {{137, 0}});
        Result g50 = run(prog, 0.5f, {{137, 50}});
        Result g100 = run(prog, 0.5f, {{137, 100}});
        char buf[160];
        std::snprintf(buf, sizeof buf,
            "program %d guard50 transparent (meter %.3f, RMS %+.2f dB vs bypass)",
            prog, g50.meterMax, db(g50.rms, g0.rms));
        check(g50.finite && g50.meterMax == 0 &&
              std::fabs(db(g50.rms, g0.rms)) < 0.1, buf);
        if (prog != 3) {
            std::snprintf(buf, sizeof buf,
                "program %d guard100 engages (meter %.3f, RMS %+.2f dB vs bypass)",
                prog, g100.meterMax, db(g100.rms, g0.rms));
            check(g100.finite && g100.meterMax > 0.1 &&
                  db(g100.rms, g0.rms) < -0.1, buf);
        }
    }

    // Clearly excessive but plausible live setting: Deep with
    // Amount 90, Duck 20, Rumble +3 dB, kick peak 0.8.
    std::vector<std::pair<int,double>> hot = {{1,90},{5,20},{44,3}};
    auto withGuard = [&](int g) {
        auto s = hot; s.push_back({137, g}); return run(1, 0.8f, s);
    };
    Result h0 = withGuard(0), h50 = withGuard(50), h100 = withGuard(100);
    char buf[192];
    std::snprintf(buf, sizeof buf,
        "excessive Deep guard50 catches (meter %.3f, RMS %+.2f dB)",
        h50.meterMax, db(h50.rms, h0.rms));
    check(h50.finite && h50.meterMax > 0.35 && db(h50.rms, h0.rms) < -0.5, buf);
    std::snprintf(buf, sizeof buf,
        "excessive Deep guard100 catches more (meter %.3f > %.3f, RMS %+.2f dB)",
        h100.meterMax, h50.meterMax, db(h100.rms, h0.rms));
    check(h100.finite && h100.meterMax > h50.meterMax &&
          db(h100.rms, h0.rms) < db(h50.rms, h0.rms) - 0.5, buf);

    // Meter falls after the input stops.
    auto s = hot; s.push_back({137, 100});
    Result fall = run(1, 0.8f, s, 2.0);
    std::snprintf(buf, sizeof buf,
        "meter rises then falls (max %.3f, after 2 s silence %.3f)",
        fall.meterMax, fall.meterEnd);
    check(fall.meterMax > 0.5 && fall.meterEnd < 0.15 * fall.meterMax, buf);

    // 0 % bypass: meter 0 and repeat render sample-identical.
    Result b1 = run(1, 0.8f, {{137, 0}}, 0, true);
    Result b2 = run(1, 0.8f, {{137, 0}}, 0, true);
    check(b1.finite && b1.meterMax == 0 && b1.audio == b2.audio,
          "guard 0: meter 0, deterministic exact-bypass render");

    std::printf("Result: %s (%d failures)\n",
                failures ? "FAIL" : "PASS", failures);
    return failures ? 1 : 0;
}
