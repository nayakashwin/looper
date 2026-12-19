# Shure MVi

> Compact mic interface with on-device DSP (EQ/compressor/limiter) that runs standalone (~$170). The vocal-looper front end that keeps its sound without an app.

| | |
|---|---|
| Category | Digital mic/instrument interface with hardware DSP |
| USB class | USB audio class-compliant ✅ |
| Resolution | Up to 24-bit / 48 kHz ✅ (family spec — check revision) |
| Inputs | 1× XLR/TRS combo (mic, +48 V, Hi-Z instrument) |
| Outputs | 1/8" headphone/monitor out with level |
| DSP | 5-band EQ, compressor, limiter, high-pass filter — **runs in hardware**, configured via ShurePlus MOTIV app, settings persist on device ✅ |
| Connectivity | Captive Lightning cable (iOS) + USB path for computers/tablets 🔎 |
| Android status | Class-compliant device → usable as standard USB audio ✅ (MOTIV app availability on Android ❓) |

## Role in the Tab A9+ rig

Vocal looping with professional voicing that does not depend on the tablet: the compressor/EQ/
limiter chain executes in the interface, so the looper records the polished sound and the DSP
survives app changes, crashes, and platform quirks. Monitoring via its headphone output.

## Internal workings

Analog front end (combo input with phantom and Hi-Z mode) into an ADC feeding the onboard DSP
block; the processed stream goes over USB audio. The MOTIV app (iOS/Android/computer) writes
DSP parameters to the device — it is a configuration surface, not a runtime dependency. A
capacitive touch panel on the unit handles gain/mute/monitor level.

Signal path:
```
combo in → preamp (+48V / Hi-Z) → ADC → hardware DSP (EQ/comp/limiter/HPF) → USB → looper app
                                     └→ DAC → headphone out (monitor processed sound)
MOTIV app → writes DSP params → device flash (persists standalone)
```

## Electronics components

- ❓ Shure-internal DSP + codec solution (unpublished parts).
- ✅ Capacitive touch gain panel (the physical control surface).
- 🔎 Captive Lightning cable is the mechanical weak point; the USB path requires the right
  adapter generation for USB-C tablets — check what's included before purchase.

## Known issues & failure modes

- 🔎 Headphone output runs low-volume with high-impedance headphones.
- 🔎 Gain steps are coarse (touch-panel stepped control).
- 🔎 Captive Lightning cable strain failures (the classic IK-style failure, but Shure's).
- ❓ MOTIV app Android support is limited compared to iOS — plan to configure once via any
  computer/iOS device and let the settings persist.

## Repair notes & service documentation

- ✅ Shure product docs/support at shure.com; Shure service network is established.
- No published service manual; enclosure is glued/captive-cable construction — repairs are
  service-center territory.

## Design decisions

- **DSP in hardware, app as config tool**: the defining decision. Settings persist on the
  device, so the "sound" is portable across hosts — the same philosophy as iRig UA and Zoom
  units (real-time path off the tablet), executed for voice.
- **Touch panel instead of pots**: fewer mechanical parts (reliability win) but coarse steps
  (usability loss).
- **Dual-connector strategy** (Lightning + USB) aimed at the iOS decade; on modern Android
  tablets the USB path + adapters is the route.

## Tab A9+ integration notes

- Use the USB path with a suitable adapter; connect before launching the looper.
- Configure DSP once (via app on any platform), then treat the MVi as a standalone front end.
- Monitor from the MVi's headphone output — the looper records the DSP'd signal.
