# Steinberg UR12

> Yamaha-designed minimal USB-C interface with a D-PRE Class-A preamp (~$120). Solid converters, deliberately stripped features.

| | |
|---|---|
| Category | 2-in/2-out USB audio interface |
| USB class | Class-compliant ✅ (UR12 listed working in eXtream SD database) |
| Resolution | 24-bit / 192 kHz ✅ |
| Inputs | 1× XLR/TRS combo (mic/line, +48 V) + 1× 1/4" Hi-Z instrument |
| Outputs | RCA line out — **no headphone jack** ✅ |
| MIDI | None (UR22C adds it) |
| Power | Bus-powered |
| Android status | Working ✅ |

## Role in the Tab A9+ rig

A clean two-input front end (mic + guitar simultaneously — good for vocal + guitar looping) with
respected preamps. Two caveats shape its use: no headphone output (monitoring must happen
elsewhere — tablet out to phones/monitors, accepting tablet latency, or an external monitor
path), and no direct-monitor hardware mix ❓ (the UR22 has the mix knob; UR12 omits it — verify
on your revision).

## Internal workings

Two independent analog front ends (D-PRE discrete Class-A preamp on the combo input ✅
branding, Hi-Z stage on the instrument jack) into a stereo codec, USB class audio out. RCA
line outputs only. Minimal control surface: input gains, phantom, output level.

Signal path:
```
XLR combo → D-PRE preamp ─┐
1/4" Hi-Z ────────────────┴→ stereo ADC → USB → app
USB → DAC → RCA line out
```

## Electronics components

- ✅ D-PRE preamp branding (Yamaha-designed discrete Class-A circuit ❓ part level).
- ❓ Stereo high-res codec (unpublished).
- ✅ RCA-only output stage — cost/design simplification.

## Known issues & failure modes

- ✅ **No headphone output** — the defining limitation; budget for external monitoring.
- ❓ No hardware direct-monitor mix on this model (unlike UR22) — live monitoring goes through
  the host unless you use an external monitor path; with Android's latency this matters.
- 🔎 Bus power is modest-draw ✅ — usually fine direct from the Tab A9+.

## Repair notes & service documentation

- ✅ Steinberg manuals/downloads at steinberg.net; Yamaha hardware service network.
- Conventional construction; jack/pot repairs are standard.

## Design decisions

- **Deliberate de-featured sibling of the UR22**: remove headphone amp, MIDI, DSP mix knob →
  lower cost, smaller case, and the exact two things a vocal+guitar looper needs (two good
  preamps). The tradeoff lands squarely on monitoring, which is the one thing Android looping
  is sensitive to — a questionable cut for *this* use case.
- **D-PRE branding**: Yamaha's real discrete preamp design, shared across the UR line.
- **Class-compliant**: cross-platform usable, including Android — Steinberg targets mobile
  recording workflows explicitly.

## Tab A9+ integration notes

- Works direct from the tablet port.
- For live monitoring, plan a hardware path: powered monitors from the RCA outs, or headphones
  from a small mixer/monitor box — do not rely on tablet-based monitoring for live input.
