# Behringer U-Phoria UMC202HD

> 2×2 24-bit/192 kHz interface with "MIDAS designed" preamps (~$60). Best budget interface with a real direct-monitor switch.

| | |
|---|---|
| Category | USB 2.0 audio interface + MIDI |
| USB class | USB 2.0, class-compliant ("no driver needed") ✅ |
| Resolution | 24-bit / 192 kHz ✅ |
| Inputs | 2× XLR/TRS combo (Mic/Line/Inst), +48 V phantom |
| Outputs | TRS line out ×2, headphone out with dedicated level |
| Extras | Hardware **direct monitoring switch**, 5-pin MIDI IN/OUT |
| Power | Bus-powered |
| Android status | Listed as working (UMC202HD) in the eXtream SD database ✅ |

## Role in the Tab A9+ rig

The "serious" budget interface: proper mic preamps for vocal looping, instrument mode for guitar,
and — critically for a looper — a **hardware direct-monitor switch** that routes input straight
to the outputs, bypassing tablet latency. MIDI DIN in/out is a bonus path for future controllers.

## Internal workings

Analog front end: two "MIDAS-designed" mic preamps (Behringer's parent Music Tribe owns Midas,
so this is in-house branding ✅), relay-switched phantom power ❓, combo jacks with automatic
mic/line/instrument gain stages. Conversion: a high-resolution stereo codec fed by the op-amp
front end. USB 2.0 audio class with an additional MIDI streaming interface (composite USB device).
The direct-monitor switch is pure analog: it mixes input to output before the converter path
matters, so monitoring is latency-free.

Signal path:
```
combo in → MIDAS preamp (op-amp stack + discrete front end 🔎) → codec ADC → USB (audio interface)
                                                                         ↘ (composite: MIDI interface)
direct monitor switch → [analog input mix] → line out / headphone amp
```

## Electronics components

- 🔎 **MIDAS preamp = op-amp stack with discrete front end**, "aiming at musicality rather than
  hifi" — confirmed by diyAudio measurement thread participants who opened the unit.
- ❓ Main codec: high-res stereo audio codec, part number unpublished; measured converter
  performance is respectable for the class.
- ❓ Relay-switched +48 V phantom; analog direct-monitor mixing stage.

## Known issues & failure modes

- 🔎 Phantom power raises the noise floor noticeably on some units.
- 🔎 Unit runs warm in normal operation.
- 🔎 Occasional USB dropouts on cheap/unpowered hubs (power budget of a tablet port).
- Composite USB (audio + MIDI): apps that naively claim the whole device can misbehave on
  Android — a looper app should claim only the audio interface (or handle both).
- 192 kHz marketing spec is irrelevant for looping; 48 kHz is the sane operating point.

## Repair notes & service documentation

- Music Tribe service network (behringer.com → support). Schematics have historically been
  shared by Music Tribe on request; unit opens with standard screws.
- Common repairs: jack/pot replacement, USB socket resolder.

## Design decisions

- **Class-compliant-first**: the headline "no driver needed" is what makes it Android-usable at
  all — Behringer chose USB audio class over a Windows-driver-locked design.
- **Direct-monitor switch** is the single most looper-relevant design feature on a budget
  interface: it exists to kill monitoring latency, exactly the problem a tablet looper has.
- **MIDAS badge**: real in-house op-amp design, but primarily brand leverage (Music Tribe owns
  Midas).
- **Composite audio+MIDI device** to double as a MIDI interface for free — tradeoff is Android
  app compatibility complexity.
- 192 kHz spec is a marketing checkbox; internally nothing about looping needs it.

## Tab A9+ integration notes

- Works directly from the tablet port in most cases ✅; if you see dropouts or the unit doesn't
  enumerate, use a powered hub (≥500 mA).
- Set the input to "Inst" for guitar; engage direct monitoring and set tablet output to
  headphones/monitors.
