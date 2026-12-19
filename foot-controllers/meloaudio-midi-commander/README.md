# MeloAudio MIDI Commander

> Budget 2-switch + 2-expression USB MIDI controller (~$70), STM32-based with an active custom-firmware scene. Functional, but vendor support has effectively ended — the community keeps it alive.

| | |
|---|---|
| Category | USB MIDI foot controller |
| Switches | 2 footswitches |
| Expression | **2× expression pedal inputs** (rare at this price) ✅ |
| Transport | USB MIDI (class-compliant, USB-powered) ✅ |
| MCU | **STM32** family — confirmed by its DFU firmware update path (ST DfuSe, STSW-STM32080) ✅ |
| Custom firmware | Open-source project: https://github.com/harvie256/midi-commander-custom ✅ |
| Vendor status | 🔎 MeloAudio support/firmware hosting has largely stopped — firmware files vanish from their site (Fractal Audio forum reports) |
| Android status | Standard USB MIDI device → works with Android's `android.media.midi` ✅ |

## Role in the Tab A9+ rig

The budget wired option. Two switches cover REC/STOP; the two expression inputs are the unique
selling point (loop volume, effect wet/dry under your foot). On the single-port Tab A9+ it
 competes with the audio interface for USB — pair it with a powered hub, or treat it as the
 hub-less second device when the interface has its own power path.

## Internal workings

An STM32 MCU scans the switches and ADC-reads the two expression jacks, emitting USB MIDI
(CCs for expression, notes/CCs/PCs for switches) configured via its desktop/config tool or
MIDI-learn on the host. Firmware updates go through the **ST DFU bootloader** (DfuSe), which is
what confirms the ST Microcontroller inside ✅ and what makes the open-source firmware possible:
the community project rewrites the behavior (e.g. proper page/bank switching for scene
controllers) and flashes via the same DFU mechanism.

Control path:
```
footswitch / expression ADC → STM32 scan engine → USB MIDI → tablet (Android USB host)
DFU bootloader → firmware update path (ST DfuSe tool or community DFU binaries)
```

## Electronics components

- ✅ STM32 MCU (DFU/DfuSe update path).
- ❓ Standard tact switches, two 1/4" expression jacks with ADC input conditioning.
- ❓ USB-powered only (no battery/DC input at this price point).

## Known issues & failure modes

- ✅/🔎 **Early-batch firmware lacks DFU mode** — some units cannot take firmware updates
  without first flashing a bootloader-capable image (community debugging on vguitarforums).
- 🔎 **Vendor abandonment**: meloaudio.com stopped hosting firmware/tools; users pass files
  around on forums. Buying this device means committing to the community ecosystem.
- 🔎 DfuSe tooling is flaky on Windows 10 (maintainer's own report).
- 🔎 Build quality: cheaper switches/encoders than the premium brands; expression polarity
  mismatches with some pedals.
- No Bluetooth, no DIN MIDI — USB-only transport.

## Repair notes & service documentation

- ✅ Community firmware repo doubles as the living documentation (DFU instructions included).
- Manual preserved by third parties (manuals.plus mirror).
- Electronics are standard STM32 + parts — genuinely repairable/hackable; a bricked unit is
  usually recoverable via DFU if the bootloader is present.

## Design decisions

- **STM32 + DFU**: ST's standard, documented update path — accidental gift to the community,
  enabling open firmware after the vendor walked away.
- **2 expression inputs**: the differentiator at this price; targets players with pedal-based
  control habits (e.g. Helix/Fractal users wanted continuous control, not just switches).
- **USB-only, bus-powered**: zero-config on PCs; on tablets it collides with the one-port
  reality — a design blind spot for Android rigs.
- Cost-driven plastics/hardware; support model assumed a vendor lifespan that didn't materialize.

## Tab A9+ integration notes

- Via a powered USB hub alongside the audio interface, or alone when no interface is needed.
- For reliability, consider the community firmware for better page handling.
- If wireless operation matters, prefer the [Ampero Control](../hotone-ampero-control/README.md)
  or [FS-1-WL](../boss-fs-1-wl/README.md) — this device ties up the tablet's port.
