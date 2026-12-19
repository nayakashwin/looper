# IK Multimedia iRig UA

> Android-specific guitar interface with on-dongle DSP — designed to sidestep Android audio latency entirely.

| | |
|---|---|
| Category | Guitar interface + hardware effect processor |
| USB class | USB audio, class-compliant passthrough ✅ |
| Inputs | 1× 1/4" instrument input |
| Outputs | 1/8" headphone out |
| Special | Effects (AmpliTube UA processing) run **on the dongle's DSP**, not on Android |
| Power | Bus-powered over USB |
| Android status | Working ✅ — eXtream SD note: "needs a recent Android device, otherwise there can be problems with a delay in starting recording" |

## Role in the Tab A9+ rig

The architectural answer to Android latency: the amp/FX processing happens **inside the dongle**,
so what you hear through its headphone output is instantaneous regardless of tablet load. The
tablet receives the processed signal over USB audio and the looper records it. Conceptually the
same pattern as using a Zoom multi-FX as the interface — Android becomes a recorder/UI, not the
real-time signal path.

## Internal workings

The dongle contains a dedicated DSP that executes the AmpliTube UA signal chain (amp sims, FX)
at real time. USB audio streaming carries the (optionally processed) signal to the host; the
headphone output taps the processed path, so monitoring latency is the DSP's, not Android's.
Generic (non-IK) apps see a standard USB audio device.

Signal path:
```
1/4" in → Hi-Z buffer → DSP (amp/FX chain) → DAC → headphone out  ← zero-latency monitoring
                                  └→ USB audio → tablet looper (records processed tone)
```

## Electronics components

- ❓ Integrated DSP/audio chip — IK does not publish the part; the product is explicitly
  marketed as containing its own processor, so this is a DSP-capable SoC or codec+DSP pair.
- ❓ Hi-Z instrument input buffer, headphone amplifier stage.
- ✅ Captive cable with device-specific plug (original is micro-USB generation — USB-C tablets
  need an OTG adapter chain).

## Known issues & failure modes

- ✅ Older Android devices: delayed start of recording (eXtream SD note). The Tab A9+
  (Snapdragon 695, modern USB-C stack) is on the "recent" side.
- 🔎 Adapter-chain fragility on USB-C devices (captive micro-USB cable → OTG adapters).
- Latency-free monitoring applies **inside the IK processing path**; used as a plain interface,
  it is an ordinary USB device with the usual Android round-trip latency.
- Bundled AmpliTube UA is required to use the dongle's DSP; third-party apps get audio only.

## Repair notes & service documentation

- IK support portal (ikmultimedia.com). No published service manual; the captive cable is again
  the most likely mechanical failure point.
- The electronics are densely packed; repair is effectively cable/connector surgery.

## Design decisions

- **Offload DSP to hardware**: the defining decision. IK judged (correctly, circa 2014) that
  Android audio latency could not be fixed by apps, so they moved the real-time path out of
  Android. This is the cleanest example in this library of "design around the platform's
  weakness."
- **Captive cable**: plug-and-play simplicity on the phones/tablets of its era, at the cost of
  long-term mechanical durability.
- **Generic USB audio passthrough** kept, so the device outlives the bundled app ecosystem.

## Tab A9+ integration notes

- Use a micro-USB → USB-C OTG adapter chain (or the current-generation iRig hardware with
  native USB-C) and connect before launching the looper.
- For looping: record the USB input in the looper app while monitoring via the dongle's
  headphone output — do not route live monitoring through the tablet.
