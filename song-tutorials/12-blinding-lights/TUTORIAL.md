# 12 — Blinding Lights — The Weeknd

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **1:56**
> **Demo:** [blinding-lights-demo.mp4](blinding-lights-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** 80s-influenced synth-pop · **≈ BPM:** 171 (certain) · **Key:**
> minor (*verify with `P`*; commonly transcribed around F♯/F minor) · **Feel:**
> 4/4

The tempo monster of the set. 171 BPM with a fast 80s-style synth arpeggio riff —
the most physically demanding hook here. The looper's grid handles it fine (a bar
is ≈1.40 s), but your hands need a strategy: **play the riff as broken chords or
simplified 8ths, not full 16th-note arpeggios**, unless your wrists are made of
teflon.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/12-blinding-lights.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/12-blinding-lights.txt](../keys/12-blinding-lights.txt)

**LPK25 · right hand — the riff.** The letter transcription (easyletternotes) is
in **C minor** — if your ear lands on F♯/F minor (the other common transcription),
transpose everything below to that root; the shapes are what matter:

- Chorus ("ooh I'm blinded by the lights"): **Bb4 F4 F4 F4 G4 F4 Eb4 Eb4 C4 Eb4
  C4**
- Verse: **C4 Bb4 C4 Bb4 C4 …** (the oscillation under the words)

*Approximate — verify by ear. At 171 BPM, play the 16ths as relaxed 8ths if your
hands need it — the groove survives; the riff doesn't have to be perfect.*

**LPK25 · left hand — bass.** Root on beat 1, one per bar. The transcription is
in C minor, so **C** is the starting point; if your ear says F♯/F minor, use that
root instead.

**LPD8 pads (live over the loop).** 80s synth-pop: **pad 1** kick on 1 and 3;
**pad 2** snare on 2 and 4; **pad 3** hat on 8ths; **pad 4** open hat on the
off-beats. Transport: **pad 6** rec/stop, **pad 7** overdub, **pad 8** mute all.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 171 --click --lead-voice saw --pad-record
```

> **Lead voice:** `saw` — the 80s synth-pop of The Weeknd's track. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4**, **`K`**. First `SPACE` = downbeat. Bar ≈ 1.40 s — the shortest
bars in the medley. Record in one pass; there's no time to think mid-take.

## 2 · Key

Cycle **`P`** until the minor triads fit. The riff is a minor-key arpeggio —
play its first notes by ear, find the root, set the key. If it sounds "too
bright," you're a degree off.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | the riff | LPK25 right hand, printed (simplified) |
| 2 | bass | LPK25 left hand, recorded |
| 3 | beat | DRUMS editor |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. 80s synth-pop:

```
kick    K  ·  ·  ·  |  ·  ·  ·  ·  |  K  ·  ·  ·  |  ·  ·  ·  ·
snare   ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
hat     h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·
```

Kick on 1 and 3, snare on 2 and 4, hats on 8ths. At 171 BPM the 8th-note hats
are already fast — keep the pattern simple and let the tempo do the work.

## 5 · Bass

**`2` `SPACE`** → root on beats 1 and 3, sustained. The riff is busy; the bass
should be a pedal. One firm note per bar.

## 6 · Chords

**`TAB`** → CHORDS, key set. The song rides a minor-key loop — place the implied
degrees one per bar (i – VI – III – VII or similar; verify by ear). Or skip —
the riff is the harmony.

## 7 · Hook — LPK25 (the hard part)

The riff is a **fast synth arpeggio**. Strategy, in order of difficulty:

1. **Simplified (recommended):** play the arpeggio's chord tones as **broken
   chords on 8ths** — half the notes, same harmony. At 171 BPM this is playable
   and still reads as "Blinding Lights."
2. **Full arpeggio:** if your wrists are fast, play the real 16th-note figure.
   Practice it at half tempo first (click off, slow and even), then record with
   the click on.
3. **Print it:** **`1` `SPACE`** → play → **`SPACE`**. One pass. If you fumble,
   `C` and re-record — at this tempo, fixing mid-take is impossible.

Velocity: accent the arpeggio's first note each cycle; the riff has a pulse.

## 8 · Pad work — LPD8

- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = drop.
- Fills: pad 4 (open hat) on the off-beats (matching the hats), pad 1 (kick)
  quadrupling into the drop.
- `--pad-record` for written fills.

## 9 · Arrange & perform

- Build: riff → +beat → +bass. Three layers, no more — at 171 BPM, density is
  mud.
- **`A`** drop: silence, one bar, **`A`** back in. The tempo makes the drop hit
  harder than any other song in the set.
- The Cyran move: print the riff, then **mute it (`1` `M`)** and play it live —
  the loop is your safety net.

## 10 · Medley transition → 2:06 HUMBLE.

**`X`** → **`T` ×4** at ≈150 → **`K`**. Tempo drops (171 → 150) and the style
flips to trap. Tap fresh — and let your hands recover; 171 leaves a residue.

## 11 · Capture & tips

- **`E`** per track → `takes/`.
- **This song's tip:** 171 BPM is 2.85 beats per second. If your take lands
  `off-grid`, you rushed the stop — the looper rounds to whole bars, and at this
  tempo a half-bar error is very audible. Re-record.
- **Hand care:** this is the one song where you should *not* play the full
  arpeggio live for the whole medley. Simplify, print, and save your wrists for
  the Tarantella (song 16), which is worse.
