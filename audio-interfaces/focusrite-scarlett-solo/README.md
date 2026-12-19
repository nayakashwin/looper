# Focusrite Scarlett Solo (3rd gen)

> Quality mic/instrument interface (~$120). Excellent preamps and direct monitoring — but power-hungry, usually needing a powered hub on a tablet.

| | |
|---|---|
| Category | 2-in/2-out USB audio interface |
| USB class | USB 2.0, class-compliant ✅ (works without drivers on Android) |
| Resolution | 24-bit / 192 kHz ✅ |
| Inputs | 1× XLR/TRS combo (mic, +48 V, "Air" mode) + 1× 1/4" instrument |
| Outputs | 2× TRS line out, headphone out with level |
| Special | Hardware **direct monitoring switch** ✅ |
| Power | Bus-powered, ~500 mA 🔎 |
| Android status | Family listed as working in eXtream SD database; Solo and 2i2 flagged: "consumes a lot of power, may need a powered USB hub" ✅ |

## Role in the Tab A9+ rig

The quality option for vocal + guitar looping. Air-mode preamp and clean converters outclass the
budget Behringers; the direct-monitor switch keeps live monitoring out of the tablet's latency
path. The catch is power: a tablet port often can't supply it — budget for a powered hub.

## Internal workings

Two analog front ends: a mic preamp with an "Air" voicing circuit (analog boost/shelf claimed to
reference the ISA preamp character ✅ marketing) and a dedicated instrument input stage. A
stereo codec handles conversion; USB 2.0 audio class streams to/from the host. Direct monitoring
is analog mixing at the output stage, switchable per design.

Signal path:
```
XLR in → mic pre (+48V, Air circuit) ─┐
1/4" in → instrument stage ───────────┴→ stereo ADC → USB → app
direct monitor switch → analog mix of inputs → line out / headphone amp
```

## Electronics components

- ❓ High-resolution stereo codec (Focusrite does not publish the part).
- ❓ Discrete mic preamp front end + "Air" analog voicing stage.
- 🔎 Community teardowns show a single main board with standard pots/jacks; repair-friendly
  compared to dongle-class devices.

## Known issues & failure modes

- 🔎 **Random audio cutouts/dropouts** reported by users (e.g. r/Focusrite threads) — often
  USB power or hub-related; on Android tablets this maps directly to the power-budget problem.
- 🔎 Early 3rd-gen units had noise complaints addressed by firmware updates ❓ — update
  firmware via Focusrite Control on a PC before deploying.
- ✅ Needs powered hub on tablets (eXtream SD note).
- 🔎 USB-B socket wear after repeated cable cycles.

## Repair notes & service documentation

- ✅ Official user guides/downloads at focusrite.com/downloads and support.focusrite.com.
- 🔎 Community teardowns/iFixit-style guides exist; disassembly is straightforward (screws,
  single board); pots and jacks are standard parts.

## Design decisions

- **Class-compliant USB 2.0**: Focusrite chose cross-platform compatibility (iOS/Android/Linux),
  which is precisely why it's usable on the Tab A9+.
- **Air mode**: an analog voicing circuit as a differentiator — marketing-led, harmless.
- **Direct monitoring switch**: same looper-critical pattern as Behringer — live monitoring
  never waits on the host.
- **Power budget prioritizes preamp quality**: the tradeoff that forces a powered hub on
  tablets. Solo = preamp quality over bus-power frugality.

## Tab A9+ integration notes

- Plan a **powered USB hub** (≥500 mA rating on the wall adapter) between tablet and interface.
- Connect before launching the app; engage direct monitoring; tablet output to headphones/monitors.
