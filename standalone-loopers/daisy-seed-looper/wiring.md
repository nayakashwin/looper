# Wiring & buffer budget — Daisy Seed practice looper

Signal-name level, not pin numbers. ❓ The Daisy Seed pinout page has moved off the GitHub wiki
and the store was unreachable (HTTP 429) when this was written — map these to the header from the
current datasheet before wiring.

## I2S bus 1 — codec (AK4551, onboard the Seed)

Already routed on the module. Nothing to wire except the analog front end into the codec's line
input.

```
Seed SAI1 ──── AK4551 (onboard)
                   ▲
                   │ line-level analog
        preamp out ┘
```

Front end into the codec input:

```
1/4" TS jack ──┬── 1 MΩ to gnd ──┬── ESD clamp ──┬── 100 nF block ──► preamp +40 dB ──► 100 nF ──► codec line in
               │                 │                                                     │
            shield              bias to mid-rail                                    HP 60 Hz
        (tip→sleeve short on unplug mutes the input)
```

- **1 M Ω** input load — passive pickups voice correctly; lower values rob high end.
- **HP at ~60 Hz** — mains hum and stage thump, before the gain stage where it would saturate.
- Keep the preamp within the codec's input swing; set gain so a hot humbucker peak just
  reaches full scale, and leave headroom for the overdub accumulator.

## I2S bus 2 — output amplifier

❓ Assumes a second SAI is broken out on the Seed header. **Verify this first** — the whole
output stage depends on it. If it is not available, either share SAI1 with a second codec time
slot (TDM) or move to a codec with a speaker driver built in.

```
Seed SAI2            MAX98357A
  SCK  ───────────────► LRC/sync  (check module's expected format: 16-bit, 44.1 kHz)
  WS   ───────────────► BCLK
  SD   ───────────────► DIN
  GND  ───────────────► GND      (single star point, see grounding)
                       IN1/IN2 ──► tied low (mono / BTL config)
                       GAIN0/1 ──► fixed resistors or a pot: 9/12/15/18 dB
                       SHDN     ──► MCU GPIO  (hardware mute: kills feedback during
                                             record-monitor, and gives a click-free stop)
                       OUT±     ──► speaker, 8 or 4 Ω
```

- **No LC filter** at 5 V — a ferrite bead on the module's supply is sufficient.
- **No MCLK needed** into the module (I2S in, no master clock) — one fewer line and one fewer
  clock-domain radiating next to the input stage.
- Use **SHDN as a hardware mute** rather than software gain ramps where you can; it is the
  cleanest way to avoid the pop when a loop stops.

## Power

```
5 V supply ──┬── ferrite bead ──► MAX98357A VDD  (Class D, noisy)
             ├── ferrite bead ──► Seed VDD
             └── low-noise LDO ─► preamp rail    (analog, clean)

Grounds: single star point near the supply input.
  Class-D return ──┐
  Seed return    ──┼──► STAR ──► supply negative
  Analog return  ──┘   (do not daisy-chain the speaker return through the analog ground)
```

The Class-D stage's return current must not share a trace with the preamp's. This is the most
common source of "why does it buzz when the amp is connected" in builds like this.

## Buffer budget

At 44.1 kHz / stereo / 16-bit = **176,400 B/s**.

| Buffer | Size | Duration | Purpose |
|---|---|---|---|
| Audio callback | 2 × 64 samples | 2.9 ms | in→out latency target |
| SD write ring | 32 kB | **181 ms** | absorbs card stalls — see below |
| Loop pool (SDRAM) | ~7 MB | **~40 s** | live loop layers + overdub accumulator |
| QSPI snippet bank | 64 MB | **~6.3 min** | persistent snippets, XIP playback |

**The SD ring must be ≥100 ms.** Consumer SD cards stall 50–200 ms on internal block management.
181 ms of buffer means a worst-case stall is absorbed without an audible dropout, and it is the
difference between a looper that works and one that clicks on every overdub.

Remaining SDRAM after buffers goes to FX taps and the overdub accumulator — budget the
accumulator explicitly, since overdubbing multiplies the live buffers rather than reusing one.

## Storage layout

```
QSPI NOR (64 MB)
  └─ flat snippet table, fixed-size slots, no filesystem
     → playback is XIP: no seek, no mount, no card dependency

SD card
  └─ preallocated contiguous files, or raw LBA sectors (skip FAT for the loop path)
     → writes are fixed 64 kB blocks, never a byte stream
```

Treat the SD card as **optional media**: the box must boot, play snippets, and loop with no card
inserted. Only long multitrack sessions require it.
