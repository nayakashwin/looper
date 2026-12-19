# Daisy Seed standalone looper (practice build)

> Self-contained looper with a built-in 3 W amp and a real guitar speaker. No tablet, no host,
> no USB audio dependency. Guitar in one side, sound out the front.

| | |
|---|---|
| Category | Standalone DIY looper — MCU + codec + storage + output stage in one box |
| Core | **Electro-Smith Daisy Seed** — STM32H743, Cortex-M7 @ 480 MHz 🔎 |
| Live loop RAM | **8 MB SDRAM** onboard → ~48 s stereo 44.1/16 ✅ (see buffer math) |
| Snippet library | **64 MB QSPI NOR** onboard → ~6.3 min stereo, non-volatile, no card needed 🔎 |
| Long tracks | **microSD socket** onboard, native SDMMC (4-bit) 🔎 |
| Codec | onboard **AK4551, 16-bit** 🔎 — line level, needs an instrument preamp in front |
| Output stage | **MAX98357A**, I2S Class D, 3 W mono into 4 Ω / ~1.4 W into 8 Ω 🔎 |
| Speaker | real 8 Ω guitar speaker, high sensitivity (≥98 dB/W/m) |
| Power | single **5 V** rail — USB power bank or 2× 18650 + boost |
| Build cost | **~$195** (or ~$130 stripped down, ~$98 bench-only) — see [BOM.md](BOM.md) |

## Role

The whole rig. Guitar goes in, loops are recorded, stored, mixed and played back by this box,
and it drives its own speaker. Nothing else is required to play.

Design intent is **practice volume**, not band volume. That single choice is what makes the
build tractable: a 5 V rail means no high-voltage domain, no LC output filter, no heatsink,
and a power bank instead of a mains brick. See [Why 3 W is the load-bearing decision](#why-3-w-is-the-load-bearing-decision).

## Signal chain

```
1/4" TS instrument in (tip shorted to sleeve on jack)
   │
   ├─ 1 MΩ input load + ESD clamp
   ├─ JFET / low-noise op-amp preamp, ~+40 dB, HP @ 60 Hz
   │
   ▼
AK4551 ADC (on Seed) ──► SAI1 ──► STM32H743
                                       │
                    ┌──────────────────┴──────────────────┐
                    │  ring buffers in 8 MB SDRAM         │
                    │  loop layers, overdub mix, FX taps  │
                    └──────────┬───────────────┬──────────┘
                               │               │
                     QSPI NOR 64 MB        SDMMC 4-bit
                     snippets              long multitrack
                               │               │
                    dry/wet mix + master ──────┘
                               │
                             SAI2 ──► MAX98357A ──► 8 Ω guitar speaker
                               └──► (SAI1 DAC) ──► headphone/line out
```

Keep the amp on a **second I2S port** so the codec's own DAC stays free for a headphone/monitor
jack. ❓ Verify SAI2 is broken out on your Seed revision's header before laying out the board —
this is the one Seed assumption this design depends on and it is unverified.

## Key specifications

| Parameter | Value | Basis |
|---|---|---|
| Sample rate | 44.1 kHz fixed | ✅ SD write budget, see below |
| Bit depth | 16-bit in the loop path | ✅ codec is 16-bit (AK4551) 🔎 |
| Data rate | 176,400 B/s stereo | ✅ 44100 × 2 ch × 2 B |
| Max loop memory | ~48 s stereo in SDRAM | ✅ 8 MB ÷ 176.4 kB/s |
| Snippet library | ~6.3 min stereo in QSPI | ✅ 64 MB ÷ 10.58 MB/min |
| Track library | SD card size ÷ 10.58 MB/min | ✅ 32 GB ≈ 50 min |
| Input impedance | 1 M Ω | ✅ standard for passive pickups |
| Input noise target | < 5 µV equivalent at the jack | design target |
| Latency, in→out | < 3 ms (2 × 64-sample blocks) | design target |

## Internal workings

**Loop engine.** Each loop is a pair of circular buffers in SDRAM (record head, playback head)
plus a separate overdub accumulator. Recording never touches the card in real time — the SD
writer is a *consumer* of the same ring, drained in the background. That separation is what
makes an SD card usable at all in a live path.

**Storage split, and why both tiers exist.**
- **QSPI NOR (64 MB)** holds the snippet bank. It is memory-mapped via XIP, so a snippet starts
  playing with no filesystem traversal and no card spin-up. A performance survives a dead,
  missing, or corrupt card.
- **SD card** holds long multitrack sessions that do not fit in 64 MB.
- Snippets are the primary interface for a practice box; the card is overflow.

**SD write discipline** — the part that kills DIY loopers:
- Preallocate a **contiguous** file, or bypass FAT entirely and write raw LBA sectors.
- Write **fixed-size blocks** (e.g. 64 kB), never a byte stream.
- Keep **≥100 ms of ring buffer** (≈18 kB stereo) between the audio engine and the SD writer, so
  a 50–200 ms card stall is invisible to the signal path.
- Use the **4-bit SDMMC**, not a 1-bit SPI adapter — you need simultaneous record + playback.
- Cards are the failure mode: prefer a name-brand A1 card, and treat the card as removable media
  that may be absent.

**DSP budget.** 480 MHz M7 with hardware FPU. A 44.1 kHz stereo loop plus a handful of effects
(2–4 delays, EQ, a cab IR if ever needed) is comfortably inside budget; the headroom concern is
memory bandwidth to SDRAM, not core clock.

## Electronics components

- 🔎 STM32H743 + 8 MB SDRAM + 64 MB QSPI NOR + microSD + AK4551 codec — all on the Seed module.
  Electro-Smith's store returned HTTP 429 and their wiki has moved off GitHub, so these
  module specs are from prior knowledge, **not re-verified against a datasheet in this session**.
  Confirm against the current datasheet before ordering a custom PCB.
- ❓ Instrument preamp: JFET input stage or low-noise op-amp (e.g. NE5532/OPA2134 class),
  1 M Ω input, ~+40 dB, DC-blocking + HP at ~60 Hz.
- 🔎 MAX98357A I2S Class D module — filterless, I2S in, gain set by GAIN0/GAIN1 pins
  (9/12/15/18 dB), shutdown pin usable as a hardware mute.
- ❓ 8 Ω guitar speaker, 2–4", high sensitivity. Sensitivity matters more than watts here.
- ❓ 5 V supply: USB power bank, or 2× 18650 + boost converter to a clean 5 V.
- ❓ Rotary encoders (4) + footswitch/opto-sensor + OLED for the UI.

## Known issues & failure modes

- **Acoustic feedback / howl.** A built-in amp next to the input is a microphone-in-a-box.
  Mitigate physically (speaker on a gasketed chamber, jack on the opposite face, no shared
  panel) and electrically (HP filter, and never monitor the loop you are currently recording).
- **Speaker voicing.** A raw guitar signal into a full-range driver sounds fizzy. This design
  uses a **real guitar speaker** so the cone does the voicing and the DSP stays dry — that is
  also why no cab sim is in the chain.
- **16-bit codec ceiling.** The AK4551 is 16-bit; loop self-overdubbing accumulates quantisation
  and noise floor over many layers. Dither the overdub mix, and cap overdub depth in firmware.
- **SD stalls** — see write discipline above. This is the #1 reported cause of DIY looper glitches.
- **Ground loops / hum** — avoided by the 5 V single-rail choice; do not add a 12/24 V domain
  later without re-doing the star ground.
- ❓ **SAI2 availability** on the Seed header is unverified and the design assumes it.
- 🔎 Electro-Smith has moved their site (electro-smith.com → daisy.audio, GitHub wiki archived
  Aug 2026). Documentation is in flux; pin a local copy of the datasheet.

## Repair notes & service documentation

- Module-based build → faults are almost always in the discrete front end or the wiring, not
  the Seed. Test by injecting line-level into the codec and bypassing the preamp.
- MAX98357A modules are cheap and socketed if you choose — swap-test the output stage first
  when there is no sound.
- Firmware updates over SWD (ST-Link) or the Seed's DFU/bootloader path.
- Keep a local copy of the Daisy datasheet and DaisyDuino/ODAC examples — the upstream wiki
  has already moved once.

## Design decisions

**Why 3 W is the load-bearing decision.** Choosing practice power removes the hardest parts of
the build: no PVDD >14 V means no LC output filter (a ferrite bead suffices), no heatsink, no
high-voltage layout rules, and a power bank instead of a mains brick. Against a **high-sensitivity
guitar speaker**, 3 W is genuinely loud — a 100 dB/W/m driver at 3 W is ~105 dB SPL at 1 m,
which is already uncomfortable indoors. Watts are the wrong knob; sensitivity is the right one.

**Why a real guitar speaker instead of full-range + cab sim.** It moves voicing out of the DSP
and into the cone, so the firmware has no IR to get right and the input path can stay raw.
Cost: weight and enclosure volume. If the box ever needs to be small, revisit this and add an
IR before the amp stage.

**Why QSPI NOR *and* SD, not just SD.** Snippets must be instant and must survive a bad card.
QSPI is memory-mapped and has no filesystem, so snippet playback has no seek and no failure
mode shared with the card.

**Why the Daisy Seed over a Teensy 4.1.** Teensy 4.1 has more clock (600 MHz M7, verified) and
up to 16 MB PSRAM, but it has **8 MB onboard flash = ~45 s** of library, so it is fully dependent
on the SD card being present and healthy, and you must design the codec and its analog front end
yourself. The Seed ships with codec + SDRAM + QSPI + SD already correct. For a standalone box,
the memory/codec integration is worth more than the extra 25% clock.

**Why not ESP32-S3 / RP2350.** 520 KB RAM is ~1.5 s of stereo — cannot hold loop layers *and*
absorb an SD write stall. No native 4-bit SDMMC on RP2350, weak analog I/O, and no headroom for
overdub mixing. Wrong class of part for this job.

**Why 16-bit in the loop path.** Not a preference — the onboard codec is 16-bit. Going to 24-bit
means an external codec (e.g. WM8978/ES8388/PCM3060 family) and re-doing the clocking. Accept
16-bit and dither.

## Related

- [BOM.md](BOM.md) — parts list with prices (default: AK4551 onboard + MAX98357A)
- [BOM-alt-wm8978.md](BOM-alt-wm8978.md) — WM8978 alternative, **corrected against the
  datasheet**: it has no Class D stage, ~0.5 W clean into 8 Ω only, and it does **not**
  reduce the I2S port count on a Seed. Kept as a worked comparison, not a recommendation.
- [wiring.md](wiring.md) — signal-chain wiring and buffer sizes
