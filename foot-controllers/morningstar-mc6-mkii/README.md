# Morningstar MC6 MKII (family: MC8, MC6 Pro)

> Premium programmable MIDI foot controller (~$250 MC6 MKII; MC8 ~$350). The most capable control surface in this library, with USB-host and Bluetooth-dongle wireless options.

| | |
|---|---|
| Category | Programmable MIDI foot controller |
| Switches | 6 (MC6 MKII) / 8 (MC8) with per-switch LEDs ✅ |
| Displays | Small OLED on MKII ❓ / larger OLED on MC8 ❓ / color display on MC6 Pro ❓ — verify per unit |
| Transport | USB (device **and host** modes ✅), 5-pin MIDI I/O, Bluetooth via plugged-in dongle ✅ |
| USB host | Can host USB MIDI devices directly (keyboards, other controllers) ✅ |
| Phone connection | Two documented ways ✅ (Morningstar help center): (1) USB OTG adapter to the phone (Android), (2) Bluetooth MIDI dongle plugged into the controller |
| Expression | 2× expression jacks ✅ |
| Firmware | Actively developed; help center at help.morningstar.io ✅ |
| Android status | Works via USB OTG (Android USB MIDI) or BT MIDI dongle ✅ |

## Role in the Tab A9+ rig

The "control everything" tier: deep looper control (banks/pages → many loop actions per preset),
plus it can host the USB-MIDI pedal you already own via its USB host port, or go wireless via a
BT MIDI dongle so the tablet keeps its USB port for audio. Overkill for simple REC/STOP —
choose it if the looper becomes a full performance instrument.

## Internal workings

An MCU message engine with a page/bank model: each switch can hold stacks of MIDI messages
(PC, CC, note, program + timing behaviors), pages re-map all switches, banks switch page sets.
Configuration via Morningstar's editor (web/desktop), stored onboard. The distinguishing
hardware feature is **USB host mode**: the controller's USB port can act as a host for other
MIDI devices, aggregating them — or host a Bluetooth MIDI dongle (e.g. WIDI-class) to cut the
cable to the tablet ✅.

Control path:
```
switch/EXP → page/bank message engine → USB (device mode) → tablet
                                      → USB (host mode) → connected MIDI devices / BT dongle
                                      → 5-pin DIN I/O
```

## Electronics components

- ❓ MCU + USB host-capable controller (Morningstar unpublished parts; USB host role implies a
  controller with OTG/host support ✅ implication).
- ✅ Aluminum chassis, per-switch RGB LEDs ❓, OLED ❓ (verify per model).

## Known issues & failure modes

- ✅ Firmware-driven regressions happen during active development — e.g. the documented
  v3.12 firmware issue where controller-generated **MIDI clock times out** (Morningstar help
  article, Nov 2024). Policy: pin known-good firmware versions for gigging rigs; read release
  notes before updating.
- 🔎 BT-dongle wireless adds a pairing/setup layer and dongle cost (it is a dongle-based
  design, not native BT — unlike Ampero Control / FS-1-WL).
- 🔎 Complexity is the main "failure mode": misconfigured pages/banks are the common support
  topic on their help center.

## Repair notes & service documentation

- ✅ Extensive official documentation: help.morningstar.io knowledge base, firmware downloads,
  editor software. Morningstar is noted for responsive support.
- Metal-chassis construction; standard pedal repairs otherwise.

## Design decisions

- **Editor-first, minimal onboard UI**: deep functionality lives in the web/desktop editor;
  the pedal executes stored banks. Keeps hardware cost down while enabling near-arbitrary
  message logic.
- **USB host mode**: the strategic decision — one controller can aggregate other USB MIDI gear
  on stage, or carry the wireless dongle itself, so the *host device* (our tablet) never needs
  two USB roles.
- **Dongle-BT instead of native BT**: preserves the USB port's host capability and firmware
  simplicity at the cost of a dongle SKU — a deliberate tradeoff against competitors with
  built-in BLE.
- **Message stacking + pages**: turns 6 switches into effectively unlimited actions — designed
  for controlling whole rigs, not single effects; the learning curve is the price.

## Tab A9+ integration notes

- Simplest: USB OTG adapter → but that occupies the tablet port; use only when audio comes
  from a self-powered interface on a hub, or choose the dongle route.
- Recommended: BT MIDI dongle in the controller → tablet over Bluetooth; interface keeps USB-C.
- Pin firmware versions; verify MIDI clock behavior after any update.
