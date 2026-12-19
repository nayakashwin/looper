# Looper Hardware Reference Library

Documentation of external devices for a **Samsung Galaxy Tab A9+** (SM-X210, Snapdragon 695,
Android 13+, one USB-C port) used as the host for a live looper application.

The `standalone-loopers/` entries are the exception: they document a **host-free** build that
records, stores, amplifies and outputs on its own, with no tablet involved.

Two setups are the reference configurations this library supports:

1. **Budget:** Behringer Guitar Link UCG102 + MeloAudio MIDI Commander (powered USB hub)
2. **Clean live rig:** Zoom G3x/G5 as interface + FX, Hotone Ampero Control or Boss FS-1-WL on Bluetooth

## Folder layout

```
audio-interfaces/
  behringer-guitar-link-ucg102/   USB 1.1 guitar interface, ~$35
  behringer-umc202hd/             2x2 24-bit/192k, MIDAS preamps, ~$60
  ik-irig-ua/                     Android-specific guitar interface with on-device DSP
  ik-irig-stream/                 Compact stereo line/mic interface with loopback
  zoom-g3x/                       Multi-FX pedal doubling as USB interface (recommended)
  zoom-g5/                        Larger multi-FX sibling
  boss-gt-1/                      Boss compact multi-FX with USB audio
  focusrite-scarlett-solo/        2x3 quality interface (needs powered hub)
  yamaha-ag06/                    Mixer + interface hybrid with loopback
  steinberg-ur12/                 D-PRE preamp interface (no phones out)
  shure-mvi/                      Mic interface with on-device DSP
foot-controllers/
  hotone-ampero-control/          4-switch BT + USB + DIN MIDI controller (~$70)
  boss-fs-1-wl/                   3-switch BT LE MIDI + HID controller (~$100)
  meloaudio-midi-commander/       2 switches + 2 expression inputs, STM32, ~$70
  morningstar-mc6-mkii/           6-switch premium controller (MC8 sibling), ~$250
standalone-loopers/
  daisy-seed-looper/              host-free looper with built-in amp + guitar speaker
                                  (Daisy Seed / STM32H743 — README + BOM + alt BOM + wiring)
```

`images/` holds the card illustrations used by `device-comparison.html`:
12 official product photos (sourced from manufacturer/retailer product pages,
© respective owners) + 3 hand-drawn SVGs for devices whose photos could not
be fetched (iRig UA, Shure MVi, MeloAudio MIDI Commander).
```

## Device documentation template

Every device README documents:

- **Role** in the Tab A9+ looper rig
- **Key specifications**
- **Internal workings** — signal path and how the device actually functions
- **Electronics components** — known/inferred chips and building blocks
- **Android / Tab A9+ integration** — verified Android behavior
- **Known issues & failure modes**
- **Repair notes & service documentation** — manuals, teardowns, common fixes
- **Design decisions** — why it was built this way, and the tradeoffs

## Confidence legend

| Mark | Meaning |
|---|---|
| ✅ | Verified: official spec sheets, manuals, or the eXtream SD Android compatibility database |
| 🔎 | Reported: user forums, repair channels, community measurements |
| ❓ | Inferred: not published by the manufacturer, reasonable engineering inference — verify before relying on it |

## Key Android facts that drive all device choices

- The Tab A9+ is a **USB-C Snapdragon device** → per the eXtream SD compatibility database,
  almost all USB-C Android devices work with class-compliant USB audio
  (the problem children are Huawei/Honor and UNISOC-chipset devices, e.g. the older Tab A8 —
  the Tab A9+ is *not* affected). Source:
  https://www.extreamsd.com/index.php/technology/usb-audio-driver
- **One USB-C port.** An interface and a USB-MIDI pedal cannot both be used without a powered
  USB hub. Bluetooth LE MIDI controllers leave the port free — that is why they are preferred.
- **Plug devices in before launching the looper app** — USB detection is unreliable otherwise.
- **Disable battery optimization** for the audio app; background apps get throttled and can
  drop USB audio.
- Composite USB devices (audio + MIDI, e.g. Boss GT-1) can require the app to ignore their
  MIDI interface on Android — relevant both for choosing apps and for designing our own app.

## Canonical sources

- Android USB audio compatibility database (eXtream SD):
  https://www.extreamsd.com/index.php/technology/usb-audio-driver
- Loopify – Live Looper (USB + MIDI looper app used as the benchmark):
  https://zuidsoft.com/loopify-app/
- BOSS FS-1-WL product/specs: https://www.boss.info/us/products/fs-1-wl/
- Hotone Ampero Control product/specs: https://www.hotone.com/products/controlers/Ampero%20Control
- Morningstar help center: https://help.morningstar.io/
- MeloAudio MIDI Commander custom firmware: https://github.com/harvie256/midi-commander-custom
