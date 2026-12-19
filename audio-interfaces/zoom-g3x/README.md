# Zoom G3x / G3Xn

> Guitar multi-effects with built-in expression pedal that doubles as a USB audio interface (~$200). **The recommended front-end for the clean live rig** — the pedal processes the guitar, the tablet only records.

| | |
|---|---|
| Category | Guitar multi-effects processor + USB interface |
| USB class | USB audio, class-compliant ✅ (listed as "G3x" working in the eXtream SD database) |
| USB audio | Stereo, fixed rate (44.1 kHz family) ❓ — check your firmware/spec sheet; adequate for looping |
| Inputs | 1× 1/4" instrument in |
| Outputs | 1/4" L/R out, dedicated headphone out with level |
| Controls | 3 footswitches, large touchscreen LCD, built-in expression pedal |
| Power | 4× AA batteries or Zoom AD-16 PSU (9 V) |
| Android note | eXtream SD: "Only does simultaneous playback & recording … on some Android models (fast/recent)" — the Tab A9+ qualifies |

## Role in the Tab A9+ rig

**The design pattern that wins on Android:** all real-time guitar processing (amp, cab, effects)
happens in the pedal's DSP. You monitor through the pedal's headphone out with **zero tablet
latency**, and the tablet receives the finished tone over USB for the looper to record. The
tablet's latency stops mattering for live playing entirely.

## Internal workings

A self-contained DSP effect engine (Zoom's in-house DSP + converter hardware 🔎) that also
exposes a USB audio streaming mode. Patch engine runs effects as a chain per patch; the
interface function streams the processed stereo mix to the host while the pedal keeps operating
standalone. Footswitches scroll/engage blocks; the touchscreen edits; the expression pedal is an
analog pot read by the DSP.

Signal path:
```
1/4" in → Zoom ADC → DSP effect chain (patch) → Zoom DAC → 1/4" L/R out
                                        │                    └→ headphone amp
                                        └→ USB audio stream → tablet looper
```

## Electronics components

- 🔎 Zoom in-house DSP engine + codec hardware (Zoom publishes "ZOOM AD/DA" branding, not
  part numbers).
- ❓ Resistive/capacitive touch panel (G3x introduced the large touchscreen; later G3Xn keeps it).
- 🔎 Footswitch assemblies are sealed tact switches under plastic caps — the known wear item
  (see repair channel videos of G3Xn switch refurbishment).
- ❓ Analog expression pedal: rotary pot with quadrant cam.

## Known issues & failure modes

- 🔎 **Footswitch failures with age** — the most documented repair; switches get intermittent
  and need cleaning/replacement.
- 🔎 Encoder/scroll wear and touchscreen responsiveness degradation.
- ✅ USB audio rate is fixed (44.1 kHz family) — fine for looping, no HiRes mode.
- 🔎 Battery door/latch fragility; heavy PSU dependence for gigging reliability.
- Simultaneous USB playback+record is model/firmware sensitive — on the Tab A9+ verify both
  directions before a performance.

## Repair notes & service documentation

- ✅ Official manuals on zoomcorp.com (e.g. `zoomcorp.com/media/documents/G3_OperationManual_English.pdf`
  family of documents; G3x has its own manual page).
- 🔎 Third-party service-manual compilations circulate (e.g. ultimateservicemanuals.com) —
  Zoom does not publish service manuals officially.
- 🔎 Common repairs: footswitch replacement (standard tact switches), pot cleaning on the
  expression pedal, screen connector reseating.

## Design decisions

- **DSP-first architecture**: the effect engine is the product; the USB interface is a bolt-on
  streaming mode. For our rig this is exactly right — real-time path never touches Android.
- **Interface mode added to an FX pedal** rather than selling a separate interface: one box on
  stage, one PSU, one ground reference.
- **Touchscreen for editing, footswitches for performing** — separates UI mode from live mode,
  at the cost of two aging-sensitive component classes (screen + switches).
- **Fixed 44.1 kHz USB rate**: simplifies the USB stack; harmless for looping since it matches
  the tablet's typical running rate.

## Tab A9+ integration notes

- Power the pedal from PSU (not batteries) when acting as an interface for long sessions.
- Connect before launching the looper; select the pedal as input **and** output in the app
  (eXtream SD requirement: device must do both directions).
- Monitor from the pedal's headphone jack; let the tablet's output go to the looper recording
  chain only.
