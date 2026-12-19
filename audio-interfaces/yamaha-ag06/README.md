# Yamaha AG06 (and AG06MK2)

> 6-channel mixer that is also a class-compliant 24-bit/192 kHz USB interface, with hardware loopback and onboard DSP (~$180).

| | |
|---|---|
| Category | Analog mixer + USB audio interface hybrid |
| USB class | USB 2.0, class-compliant ✅ (AG06 listed working in eXtream SD database) |
| Resolution | 24-bit / 192 kHz ✅ |
| Inputs | 2× XLR/TRS combo mic inputs (+48 V, HPF), stereo line channels |
| Outputs | Main out, headphone out with level |
| Specials | **Loopback button** ✅, onboard DSP (comp/EQ/reverb) ✅, USB bus-powered ✅ |
| Power | USB bus (a power bank works) or included adapter |
| Revisions | AG06 (2014) and AG06MK2 (2022) |

## Role in the Tab A9+ rig

The "everything rig" option for vocal + instrument looping: two real mic preamps, channel
processing before the converter, and hardware loopback to capture combinations of live input
and playback. Bus-powered design means a power bank can run a gig — no wall power needed.

## Internal workings

An analog mixer front end (2 mic preamps with phantom and HPF, line channels) feeding a stereo
ADC; USB audio streams to the host. The DSP applies compression/EQ/reverb per channel in the
digital domain before conversion-to-USB. **Loopback** is a hardware routing feature: the host's
playback return can be summed into the USB send (and/or monitored), letting an app capture
"mic + tablet audio" as one stream without app-side mixing.

Signal path:
```
mic/line channels → preamps → DSP (comp/EQ/reverb) → stereo ADC → USB send → app
USB return ←→ loopback switch (hardware summing into USB send / monitor)
```

## Electronics components

- ❓ Yamaha D-PRE-class discrete mic preamps on the MK2 (published branding ✅, parts ❓).
- ❓ Stereo codec + USB controller; DSP block integrated in the interface silicon.
- ✅ Bus-powered operation (~500 mA class — a decent power bank or the tablet port will drive it).

## Known issues & failure modes

- 🔎 First-generation AG03/AG06 units commonly develop **USB connector solder-joint failures**
  after years of cable cycling — resoldering the socket is the standard repair. The MK2
  revision addresses several of these durability complaints ❓.
- 🔎 Pot crackle with age (standard contact cleaning).
- Loopback requires care in a looper: if loopback is on and the app plays its own output,
  you get self-feeding — route deliberately.

## Repair notes & service documentation

- ✅ Yamaha manuals/support at yamaha.com; MK2 has its own documentation set.
- 🔎 Standard repair: USB socket resolder, pot/jack replacement; board is accessible and
  conventional through-hole/SMD mix.

## Design decisions

- **Mixer-first, interface-second**: Yamaha built a stage-useful mixer and bolted on USB —
  the result handles gain staging, phantom, and monitoring in analog hardware, which is exactly
  what a live looping rig needs from a front end.
- **Hardware loopback button**: same pattern as the iRig Stream — put stream mixing in the
  device so host software stays simple.
- **Bus power**: deliberate portability decision; gig with a power bank.
- **DSP before conversion**: processed signal hits the recording path — for looping that means
  you record the sound you rehearsed.

## Tab A9+ integration notes

- Works from the tablet port on most units; if enumeration is flaky, use a powered hub or
  power bank (the AG06 accepts either).
- Keep the loopback switch off unless capturing playback+mic together.
