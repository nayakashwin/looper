# Boss GT-1

> Boss's compact multi-FX with USB audio interface function (~$220). Works on Android, with one documented composite-USB quirk.

| | |
|---|---|
| Category | Guitar multi-effects processor + USB interface |
| USB class | Composite USB device: **audio + MIDI** interfaces ✅ |
| USB audio | 44.1 kHz family ✅ |
| Inputs | 1× 1/4" instrument in |
| Outputs | 1/4" L/Mono out, headphone out |
| Controls | 2 footswitches + built-in expression pedal, small LCD |
| Power | 4× AA batteries or Boss PSA PSU |
| Android status | Working ✅ — with a documented caveat (below) |

## Role in the Tab A9+ rig

An alternative to the Zoom units from the Boss ecosystem: same DSP-first pattern (Boss processes,
tablet records). Documented working on Android with a specific integration lesson for our own
looper app (below).

## Internal workings

Boss DSP engine running patch chains; USB exposes **two interfaces at once** (audio streaming +
USB MIDI for editor/pedal control). Android sees a composite device; apps using Android's USB
audio stack must not claim the MIDI interface blindly.

Signal path: same topology as [Zoom G3x](../zoom-g3x/README.md).

## The documented Android quirk ✅

The eXtream SD database notes: *"GT-1: Requires disabling USB MIDI in the Audio Evolution Mobile
settings."* Interpretation for us:

- Android's USB audio support and `android.media.midi` both want to talk to the device; some
  apps (or the OS enumeration) mis-handle composite audio+MIDI devices.
- **Design rule for our own looper app**: when opening a USB device, enumerate interfaces and
  claim **only the audio interface**, leaving MIDI interfaces alone unless MIDI support is
  explicitly enabled. Make this a setting, exactly as Audio Evolution did.

## Electronics components

- 🔎 Boss/Roland custom DSP (unpublished parts); composite USB controller logic.
- ❓ Analog expression pedal pot assembly — the known mechanical wear item on this family.

## Known issues & failure modes

- 🔎 Expression pedal calibration drift (fixable in service menus).
- ✅ Composite USB device behavior on Android (above).
- 🔎 Deep menu diving on a small display — usability rather than reliability.
- Battery operation sags under interface use; use the PSA PSU for looper duty.

## Repair notes & service documentation

- Boss/Roland official manuals + support documents (boss.info → support) ✅.
- Roland service network; no official service manual published.

## Design decisions

- **Composite audio+MIDI USB** so one cable serves recording and editor software on PCs —
  cheap on PC, but it created the Android quirk documented above. A textbook case of a
  PC-first design decision leaking into Android.
- **DSP-first** like all entries in this class — real-time path stays off the tablet.
- Two footswitches only: stage-footprint economy; expects an external controller (Boss FS
  family, or our BT MIDI pedal) for deeper control.

## Tab A9+ integration notes

- PSU-powered; connect before launching the looper.
- If the app offers it, disable USB MIDI for this device (or in our own app: claim audio only).
