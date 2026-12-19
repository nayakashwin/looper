# Boss FS-1-WL

> Wireless 3-switch foot controller with dual Bluetooth channels and an HID mode (~$100). The most integration-friendly controller for software that isn't MIDI-aware.

| | |
|---|---|
| Category | Wireless foot controller (Bluetooth + USB + TRS MIDI) |
| Switches | 3 rugged, quiet (non-click) footswitches ✅ |
| Bluetooth | **Two channels**: "INSTRUMENT" (Boss/Roland gear) + "Smartphone/PC" ✅ |
| Modes | Rear switch: **MIDI mode** (PC/CC) vs **HID mode** (keyboard commands; 3 onboard setups) ✅ |
| USB | USB-B port, class-compliant USB MIDI input device — **HID not supported over USB** ✅ |
| Wired MIDI | 3.5 mm TRS MIDI OUT (Boss BMIDI cables) ✅ |
| Expansion | CTL 1/2 jacks (FS-5U/FS-6/FS-7 external switches) + EXP jack (expression pedal) ✅ |
| Power | 2× AAA alkaline, ~14 h @ 65 mA ✅; optional Boss PSA adapter ✅ |
| Editor | FS-1-WL Editor (Android/iOS/Windows/macOS), current firmware 1.10b ✅ |
| Size / weight | 207 × 77 × 32 mm, 258 g ✅ |

## Role in the Tab A9+ rig

Two independent ways to drive a looper app without touching the tablet's USB port:
1. **MIDI mode over Bluetooth LE** → apps with MIDI learn (Loopify, our app via `android.media.midi`).
2. **HID mode** → the tablet sees a Bluetooth **keyboard**; any app that supports key bindings
   can be controlled, no MIDI code required. Useful fallback for apps without MIDI support and
   for general tablet control (page turning, media keys).

## Internal workings

An MCU scan engine reading the 3 internal switches plus the 2 CTL and 1 EXP jacks, then emitting
either HID keyboard reports or MIDI messages (PC/CC) on the selected transport. The two BT
radios/channels separate instrument ecosystems (Boss amp/MFX pairing) from generic
phone/computer pairing ✅. Mode selection is a physical rear switch — the device boots into a
known personality; HID mode carries 3 switchable onboard setups, MIDI mode stores custom
PC/CC assignments made in the editor ✅.

Control path:
```
switch/EXP press → scan engine → mode selector → HID keyboard reports → BT (Smartphone/PC)
                                              → MIDI PC/CC         → BT LE / USB MIDI / TRS MIDI OUT
```

## Electronics components

- ❓ MCU + dual-channel Bluetooth module (Roland unpublished parts).
- ✅ 3.5 mm TRS MIDI OUT jack (Boss's 1/8" MIDI standard), USB-B for wired MIDI.
- ✅ AAA battery compartment — deliberately not Li-ion (see design decisions).

## Known issues & failure modes

- ✅ HID does **not** work over USB — USB is MIDI-only; tablet must be Bluetooth for HID use.
- ✅ BLE MIDI requires app support in MIDI mode.
- 🔎 AAA battery logistics: 14 h runtime means spares for long sessions; PSA adapter removes
  the concern but adds a cable.
- 🔎 Two BT channels can confuse pairing workflows (pairing with the wrong channel) — a
  one-time setup annoyance.
- 🔎 BLE MIDI latency is typically ~10–20 ms — irrelevant for loop control, not for instrument
  triggering.

## Repair notes & service documentation

- ✅ Owner's manual, connection guides (incl. ME-90/GX-100/GT-1000/WM-1), editor manual, and
  system program (v1.10b) all at boss.info → FS-1-WL → support/downloads.
- Standard Boss build quality; switch modules are the only realistic wear items.

## Design decisions

- **Dual Bluetooth channels**: Boss gear pairs via the INSTRUMENT channel without disturbing a
  phone/computer link — one pedal serves two ecosystems simultaneously.
- **HID mode**: the standout decision. By implementing a Bluetooth keyboard personality, the
  pedal controls *any* software, MIDI-aware or not — a hedge against the MIDI-app support
  lottery on mobile.
- **Quiet switches**: explicitly marketed ("no click noises") for studio/lesson contexts —
  a departure from classic Boss clicky latching switches.
- **AAA over Li-ion**: instant availability mid-gig, no charging dependency, no aging battery
  inside a long-lived pedal (tradeoff: recurring cost, waste).
- **TRS MIDI (3.5 mm)** instead of 5-pin: footprint economy; requires Boss BMIDI adapter cables.

## Tab A9+ integration notes

- Preferred path: pair over BT LE MIDI in MIDI mode; map CC/notes in the looper app.
- If the app lacks MIDI, switch to HID mode and bind keyboard keys.
- USB works too, but on the Tab A9+ the port should stay with the audio interface — this pedal's
  value is being wireless.
