# IK Multimedia iRig Stream

> Compact stereo line/mic interface with hardware loopback (~$100). The general-purpose sibling of the iRig UA.

| | |
|---|---|
| Category | Compact USB audio interface (line/mic) |
| USB class | USB audio class-compliant ✅ |
| Resolution | 24-bit ❓ (specify revision: Stream / Stream Solo / Stream Pro differ) |
| Inputs | 3.5 mm stereo/mono input with input-level switch (mic / line / instrument ranges) |
| Outputs | 1/8" headphone out with level |
| Special | **Hardware loopback**: mixes host playback with the input ✅ |
| Power | Bus-powered |
| Android status | Working on Android (IK supports Android explicitly; not in the eXtream SD table but class-compliant) 🔎 |

## Role in the Tab A9+ rig

Better for **vocals, keyboards, mixers and playback capture** than for raw guitar. The loopback
feature is the standout: it can mix the tablet's own playback with the external input before it
reaches the app — useful for a looper that should capture both a backing source and live input.

## Internal workings

A small stereo ADC with selectable analog input ranges, a headphone DAC/amp, and a routing
matrix that implements loopback in hardware: host playback can be summed onto the USB return
path. No DSP beyond level/loopback routing.

Signal path:
```
3.5mm in → range switch (mic/line/inst) → stereo ADC → USB → app
USB host playback → loopback mixer ────────────↗ (hardware summing)
loopback mixer → DAC → headphone out (monitor everything)
```

## Electronics components

- ❓ Stereo USB audio codec (IK unpublished), analog range-switching network, headphone amp.
- ✅ USB-C connector on current revisions (older micro-USB/Lightning-adapter revisions exist —
  check the revision before buying for the Tab A9+).

## Known issues & failure modes

- 🔎 Revision confusion: Solo/Pro/standard differ in resolution, channels, and connector —
  many "doesn't work" reports are wrong-revision purchases.
- 🔎 Low-level monitoring from the headphone out with high-impedance headphones.
- No phantom power — condenser mics need an external preamp/battery box.

## Repair notes & service documentation

- IK support portal; no published service manual. Plastic shell; repairs limited to
  cable/connector work on revisions with captive cabling.

## Design decisions

- **Hardware loopback** is the design signature: rather than forcing an app to mix streams,
  IK put a summing stage in the interface. This keeps the host app simple and latency behavior
  predictable.
- **Input range switch instead of mic preamp**: one analog front end covers mic/line/instrument
  at consumer cost, at the expense of phantom power and pro gain staging.
- **Tiny form factor** — designed for mobile rigs, powered entirely by the host.

## Tab A9+ integration notes

- Buy the **USB-C revision** for direct connection to the tablet.
- Enable loopback only when you actually want host audio mixed in — otherwise the looper will
  receive its own playback (self-feeding loop).
