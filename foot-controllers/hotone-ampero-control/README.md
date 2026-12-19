# Hotone Ampero Control

> Compact 4-footswitch Bluetooth MIDI controller with USB and 5-pin MIDI (~$70). Recommended BT foot controller for the Tab A9+ — keeps the tablet's only USB port free for the audio interface.

| | |
|---|---|
| Category | Programmable MIDI foot controller |
| Switches | 4 footswitches, each can send up to **16 MIDI messages** by different actions (32 in A/B groups) ✅ |
| Banks | 100 banks (each stores 4 footswitch configs + 2 CTRL/EXP jack settings) ✅ |
| MIDI transport | Bluetooth MIDI ✅, USB MIDI ✅, 5-pin MIDI IN + OUT/THRU ✅ |
| Expansion | 2× TRS CTRL/EXP jacks (momentary footswitches or expression pedals ≤10 kΩ) ✅ |
| Display | 3-digit LED (status/messages) — editing via mobile app ✅ |
| Power | 9–18 V DC center-negative (9 V adapter included) or 5 V USB bus, max 100 mA ✅ |
| Bluetooth range | ≤5 m ✅ |
| Size / weight | 258.5 × 55.5 × 49 mm, 440 g ✅ |
| Editor | Ampero Control app (iOS / Android) ✅ |

## Role in the Tab A9+ rig

Hands-free looper control over Bluetooth LE MIDI (record/stop/layer/undo mapped to Loopify or
our own app) while the tablet's USB-C port stays dedicated to the audio interface. Two TRS jacks
let you add expression control (e.g. looper volume) or more switches later.

## Internal workings

An MCU executing a bank/message engine: each footswitch press/hold/release can emit a stacked
list of MIDI messages (PC, CC, Note On/Off and more) to any combination of the three transports
(BT, USB, DIN). Configurations live in 100 onboard banks, edited via the phone app and stored on
the device — **standalone operation after setup, no app needed at runtime** ✅ (explicit FAQ).
The MIDI OUT jack doubles as THRU: anything received on MIDI IN, USB or BT is forwarded to DIN
— except Bluetooth-received messages, which are **not** transferred (documented limit) ✅.

Signal/control path:
```
footswitch press → message engine (bank/action table) → Bluetooth LE MIDI → tablet looper
                                                      → USB MIDI / MIDI OUT-THRU (parallel)
TRS CTRL/EXP jacks → same engine (CC or extra switches)
```

## Electronics components

- ❓ MCU-based design (Hotone does not publish parts); 3-digit 7-segment LED module; relay-free
  switching (pure MIDI device — no audio path).
- ✅ TRS jacks for external pedals; USB port used for power + USB MIDI + config.

## Known issues & failure modes

- ✅ **Bluetooth is one paired device at a time** and BT-received MIDI is not THRU'd to DIN.
- ✅ BT range is short (≤5 m spec) — fine on a pedalboard, marginal across a room.
- 🔎 BLE MIDI requires app support on Android (Android has native BLE MIDI since 6.0, but apps
  must implement it — Loopify does).
- 🔎 Editing requires the phone app (only a 3-digit LED on the unit) — initial setup is app-bound.
- 🔎 No user-serviceable switch modules documented; standard pedal construction otherwise.

## Repair notes & service documentation

- ✅ Owner's manual, online manual, and firmware via hotone.com support pages; Android app on
  Google Play.
- Metal chassis, conventional construction; switch replacement is standard pedal repair.

## Design decisions

- **Bluetooth + USB + DIN in one cheap box**: the BT path is the reason to pick this for a
  one-port tablet — a deliberate design fit for mobile rigs.
- **Config-on-device**: app edits, device stores — runtime independence from phones (gig
  resilience).
- **Message stacking (16 per switch, 32 with A/B groups)**: flexibility aimed at controlling
  multi-effects units; for a looper it means one foot can do e.g. REC + count-in CC + LED update.
- **No display to speak of**: cost engineering; the phone is the display.
- **9–18 V input**: pedalboard-PSU-friendly — another sign the design targets existing pedal
  rigs.

## Tab A9+ integration notes

- Pair once, then map switches in the looper app (Loopify: MIDI mapping screen).
- Keep the device within ~5 m; disable battery optimization for the looper app so BLE MIDI
  events aren't delayed.
