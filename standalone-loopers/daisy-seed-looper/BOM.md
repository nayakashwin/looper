# BOM — Daisy Seed standalone looper (practice build)

All prices in **USD**, US sourcing. ❓ These are street-price estimates, **not quoted from a live
retailer this session** — Electro-Smith returned HTTP 429 on every attempt and Mouser timed out.
The Daisy Seed is the one number that moves the total; confirm it first.

**Good news for a US build:** Electro-Smith is based in Ann Arbor, Michigan, so the Seed ships
domestically — no import duty, no international freight. 🔎

## Core

| Item | Part | Qty | ~$ | Source | Notes |
|---|---|---|---|---|---|
| Main module | **Electro-Smith Daisy Seed** | 1 | **55** | electro-smith.com (US, MI) | STM32H743 + 8 MB SDRAM + 64 MB QSPI + microSD + AK4551 🔎 |
| Output stage | **MAX98357A** I2S Class D | 1 | **10** | Adafruit #3020 / Amazon | filterless, 5 V, gain pin-selectable 🔎 |
| Speaker | **8 Ω guitar speaker, 6.5–8"** | 1 | **25–45** | Parts Express, Weber, Jensen | sensitivity ≥98 dB/W/m matters more than rating |
| SD card | name-brand **A1, 32 GB** | 1 | **8** | Amazon | treat as removable/optional media |

## Analog front end

| Item | Part | Qty | ~$ | Notes |
|---|---|---|---|---|
| Input jack | 1/4" TS switching jack (Switchcraft/Rean) | 1 | 4 | switching contact = mute-on-plug-in |
| Preamp | NE5532 / OPA2134 dual op-amp | 1 | 3 | ❓ or a JFET input stage for higher Z |
| Input load | 1 M Ω resistor | 1 | — | sets pickup loading |
| Bias/protection | TVS/ESD clamp, 2× 100 nF block, bias network | — | 3 | ❓ values depend on rail topology |
| Pots | 4× rotary encoder with push | 4 | 10 | loop level, dry/wet, master, menu |

## Power

| Item | Part | Qty | ~$ | Notes |
|---|---|---|---|---|
| Option A | USB power bank, 10–20 kWh | 1 | 18 | simplest; 8–15 h runtime |
| Option B | 2× 18650 + holder + boost to 5 V | 1 | 16 | integrated; add protection IC |
| LDO / filtering | 5 V low-noise LDO + ferrite beads | — | 4 | split analog and Class-D returns |

## UI & misc

| Item | Part | Qty | ~$ | Notes |
|---|---|---|---|---|
| Display | 128×64 OLED (SSD1306, I2C) | 1 | 7 | loop count / bars / snippet names |
| Footswitch | latching or momentary + opto debounce | 1 | 6 | ❓ consider a big arcade-style switch |
| LEDs | 3× (rec / play / overdub) | 3 | 1 | |
| Enclosure | wood or 3D-printed, gasketed speaker chamber | 1 | 25 | isolation is not optional |
| Hardware | SWD header, wiring, star-ground point | — | 6 | |

## Totals

| Group | ~$ |
|---|---|
| Core (Seed 55, speaker 35, SD 8, amp 10) | **108** |
| UI & misc (enclosure 25, encoders 10, OLED 7, footswitch 6, hardware 6, LEDs 1) | **55** |
| Power (battery 17, LDO + beads 4) | **21** |
| Analog front end (jack 4, op-amp 3, passives 3) | **10** |
| **Total, integrated battery** | **~$195** |
| **Total, USB power bank you already own** | **~$175** |

Speaker choice is the widest spread in the table — a $25 Parts Express driver vs a $45+
Weber/Jensen branded one. Both are 8 Ω; you are buying sensitivity and build, not power.

### Cheapest credible build — ~$130

Cut in this order; each step is reversible later.

| Cut | Saves | Cost |
|---|---|---|
| Enclosure: project box instead of a gasketed cab | −18 | still needs care with feedback isolation |
| Drop the OLED; 3 LEDs + one encoder for menus | −7 | usable but cramped |
| 2 encoders instead of 4 (loop level + master only) | −5 | dry/wet fixed in firmware |
| USB power bank you already own | −17 | |
| Skip the SD card initially — 64 MB QSPI holds ~6.3 min | −8 | snippets only, no long tracks |
| Cheapest 8 Ω driver that meets ≥98 dB/W/m | −10 | do **not** go below that sensitivity |

**Do not cut the core** (Seed + speaker + preamp + amp, ~$103). That is the part that determines
whether it works and whether it sounds like an amp.

### Bench-build first — ~$98

Seed 55 + MAX98357A 10 + speaker 25 + SD 8 = **$98**. Jumper-wire it before cutting any enclosure
or ordering a PCB. That validates the SAI2 question, the SD write discipline, and the loop engine
for the price of an afternoon.

## The 8 Ω / 4 Ω tradeoff — decide before ordering

The MAX98357A is a 5 V part, so load impedance sets the power:

| Load | Power out 🔎 | SPL @ 1 m with a 100 dB/W/m driver |
|---|---|---|
| **8 Ω** | ~1.4 W | ~101 dB |
| **4 Ω** | ~3 W | ~105 dB |

Guitar speakers are conventionally 8 Ω, but at 5 V that costs you about half the available
power. Options, in order of preference:

1. **4 Ω guitar speaker** if you can find one — full 3 W, ~4 dB louder, still a real cab voice.
2. **8 Ω speaker, accept ~1.4 W.** ~101 dB at 1 m is still louder than an acoustic guitar and
   plenty for practice. Cleanest, matches convention.
3. 8 Ω with a boost to a higher rail — **rejected**: that is the road back to LC filters,
   heatsinking and layout pain, i.e. the thing the 3 W decision existed to avoid.

Note the 4 dB difference is small; do not chase it at the cost of the single-rail design.

## Deliberately not in this BOM

- **No cab sim / IR stage** — the guitar speaker does the voicing.
- **No LC output filter** — only needed above PVDD 14 V (verified on the TAS5805M datasheet;
  the MAX98357A is filterless by design at 5 V).
- **No external 24-bit codec** — accept the AK4551's 16-bit and dither instead. See
  [BOM-alt-wm8978.md](BOM-alt-wm8978.md) for why the WM8978 is not a better output stage.
- **No TPA3116** — that is an analog-input amp; using it would put an analog run from the codec
  into a Class-D stage inside a switching-supply box, which is how you get hum.

## Related

- [README.md](README.md) — main design, signal chain, buffer math
- [BOM-alt-wm8978.md](BOM-alt-wm8978.md) — rejected alternative, corrected against the datasheet
- [wiring.md](wiring.md) — signal-chain wiring and buffer sizes
