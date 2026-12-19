# Behringer Guitar Link UCG102

> Cheapest proven guitar-to-Android interface (~$35). Reference device for the "budget" Tab A9+ looper rig.

| | |
|---|---|
| Category | USB audio interface (guitar) |
| USB class | USB 1.1 full-speed, class-compliant (no driver) |
| Resolution | 16-bit / 48 kHz ✅ |
| Inputs | 1× 1/4" Hi-Z instrument input |
| Outputs | 1/8" headphone/monitor out with level knob, RCA line outs ✅ |
| Power | Bus-powered over USB |
| Android status | Listed as working in the eXtream SD Android compatibility database ✅ |

## Role in the Tab A9+ rig

In: guitar → tablet looper. Out: monitor/phones. Its **hardware pass-through of the dry guitar
signal to the phones output** means zero-latency monitoring without tablet involvement — the
looper records while you hear yourself immediately.

## Internal workings

Single-chip design: the entire interface is one USB audio codec chip plus a Hi-Z input buffer.
No dedicated DSP, no recording engine, no software mixer. The analog guitar signal is buffered,
gain-staged by the single knob, converted by the on-chip ADC, and streamed isochronously over
USB 1.1; the DAC side runs the monitor/phones path simultaneously.

Signal path:
```
1/4" Hi-Z in → FET buffer → gain pot → codec ADC → USB out
USB in → codec DAC → RCA line out
         └→ headphone amp → 1/8" out (dry guitar always present = zero-latency monitoring)
```

## Electronics components

- ❓ One-chip USB audio codec (C-Media CM10x-family class part — typical for this price class;
  Behringer does not publish the BOM)
- ❓ Discrete FET input buffer for the Hi-Z instrument input
- ❓ Headphone amp stage (often integrated in the codec on such designs)
- ✅ Captive fixed USB cable (no socket — cost-driven)

## Known issues & failure modes

- 🔎 **Captive USB cable failure** is the classic death: conductor fatigue at the strain relief.
  Unit is otherwise fine; repair = splice a new cable or fit a USB socket.
- 🔎 **Ground-loop hum** via the RCA outputs when feeding cheap powered monitors.
- 🔎 **Coarse/noisy gain pot**; audible hiss with high-gain amp sims (cheap ADC noise floor
  at 16-bit).
- ✅ USB 1.1 ceiling: 16-bit/48 kHz only. Perfectly adequate for looping, not for audiophile use.
- No microphone/phantom power input — guitar/bass only.

## Repair notes & service documentation

- Access: unscrew bottom cover; board is small and single-layer around the codec ❓.
- Common repairs: USB cable splice/resolder, 9 mm pot replacement, 1/8" jack resolder.
- Manual: Behringer product page → Downloads (behringer.com). Behringer/Music Tribe support
  responds to schematic requests; service-centre list on behringer.com.

## Design decisions

- **Single-chip BOM** to hit the price point; everything that could be integrated was.
- **Captive cable** saves a connector but makes the cable the dominant failure point.
- **Always-on dry monitoring** instead of a direct-monitor switch — the "Guitar Link" concept:
  you always hear yourself instantly, regardless of tablet latency.
- **USB 1.1 instead of 2.0** — sufficient bandwidth for one Hi-Z mono channel, cheaper silicon.
- Bundled Guitar Rig LE software historically justified the product's existence on PCs; on
  Android the class-compliant behavior is what makes it valuable.

## Tab A9+ integration notes

- Connect **before** starting the looper app.
- Bus-powered draw is low ✅ — works directly from the tablet's port; no hub needed unless
  combining with a USB-MIDI pedal.
