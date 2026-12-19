# Zoom G5 / G5n

> The larger Zoom multi-effects sibling — more switches, more effects, same "pedal-as-interface" architecture.

| | |
|---|---|
| Category | Guitar multi-effects processor + USB interface |
| Variants | G5 (classic, 2013) and G5n (2017, current generation) — **different devices**, check which you buy |
| USB class | USB audio, class-compliant ✅ ("G5" listed as working in the eXtream SD database) |
| Inputs | 1× 1/4" instrument in |
| Outputs | 1/4" L/R out, headphone out |
| Controls | Footswitch bank + stomp switches, built-in expression pedal, large LCD |
| Power | PSU or batteries |
| Android status | Working ✅ (eXtream SD list) |

## Role in the Tab A9+ rig

Same winning pattern as the [G3x](../zoom-g3x/README.md): DSP processes guitar in the pedal,
tablet records the result. Choose the G5x over the G3x if you need more simultaneous stomp
switches (more looper control surfaces on the pedal itself) or the deeper effect library.

## Internal workings

Identical architecture to the G3x generation: Zoom DSP engine with patch chains, USB audio
streaming mode overlaid on the standalone processor. The G5n expands the DSP footprint and
effect count and adds more routing flexibility; its USB audio mode is the same streaming
concept ❓ (advertised HiRes-capable in some firmware — verify on your unit).

Signal path: see [G3x](../zoom-g3x/README.md) — same topology.

## Electronics components

- 🔎 Zoom in-house DSP + converters (not published at part level).
- ❓ Larger LCD module; more switch matrix; same class of analog expression pedal pot.

## Known issues & failure modes

- 🔎 Same aging profile as the G3x family: footswitches and encoders are the wear items,
  battery door, screen connector.
- ❓ G5n's HiRes USB modes vary by firmware — pin down 44.1/48 kHz behavior before relying on it
  on Android.
- 🔎 Bigger unit = heavier PSU draw; bus-powering a G5x from a tablet is not reliable — use its
  own PSU (which also removes it from the tablet's power budget, good for stability).

## Repair notes & service documentation

- Official owner's manuals on zoomcorp.com ✅; service manuals only via third-party
  compilations 🔎.
- Repairs: standard tact switches, pot cleaning, LCD reseat — same procedures as G3x.

## Design decisions

- Same **DSP-first, interface-bolt-on** decision tree as the G3x (see that doc).
- **More hardware switches**: the G5x treats stomp control as a first-class surface — directly
  useful for a looper (dedicated REC/STOP/UNDO feet) without any external MIDI controller.
- Self-powered design keeps the tablet's single USB port for data only — a deliberate win in
  bus-powered mobile rigs.

## Tab A9+ integration notes

- Power the unit from its own PSU.
- Treat it as input+output device in the looper app; monitor from the pedal.
- If you also want a foot controller for the looper app itself, pair a Bluetooth MIDI pedal
  (see [foot controllers](../../foot-controllers/)) so the tablet's USB port stays free.
