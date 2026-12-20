# 4 — Take On Me — a-ha

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **0:30**
> **Demo:** [take-on-me-demo.mp4](take-on-me-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** 80s synth-pop · **≈ BPM:** 85 · **Key:** *verify with `P`* — the
> synth riff is arpeggiated; find its root by ear · **Feel:** 4/4

The style flip after the hip-hop block: from sparse boom-bap to a bright
arpeggiated synth riff at a slower tempo. The Take On Me hook is a fast
broken-chord figure — on the LPK25 it's a right-hand arpeggio that never stops
moving. At 85 BPM the 16ths are comfortable; this is the first "flow state" riff
of the set.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/04-take-on-me.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/04-take-on-me.txt](../keys/04-take-on-me.txt)

**LPK25 · right hand — the arpeggio riff.** A-major territory. The common letter
transcription (muzikum), kept in the LPK25's range — if your source sits an
octave higher, drop the whole figure:

```
F#4 F#4 D4 B3 | B3 E4 E4 E4 | G#4 G#4 A4 B4 | A4 A4 A4 E4 D4
F#4 F#4 E4    | F#4 F#4 E4 E4        (repeat)
```

*Approximate — common transcription; even 16ths, flowing, no pedal (the lead
voice releases per key — that's your 80s gate). If any note exceeds C5, drop the
figure an octave; it sits better under the bass anyway.*

**LPK25 · left hand — bass.** Hold **A**, then move to **E** (tuneluma) — root
and fifth under the arpeggio. The implied progression: **F#m – D – A – E**.

**LPD8 pads (live over the loop).** 80s pop: **pad 1** kick on 1 and 3; **pad 2**
snare on 2 and 4; **pad 3** hat on 8ths; **pad 4** open hat on the off-beats for
the gated feel. Transport: **pad 6** rec/stop, **pad 7** overdub, **pad 8** mute
all.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 85 --click --lead-voice saw --pad-record
```

> **Lead voice:** `saw` — the 80s synth-pop lead of the original. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4**, **`K`**. First `SPACE` = downbeat. Bar ≈ 2.82 s — the longest bars
in the medley so far; let the click settle before you play.

## 2 · Key

The riff is an arpeggio, so its "key" is whatever root the arpeggio outlines.
Play the riff's first note by ear on the LPK25, then cycle **`P`** in the CHORDS
editor until the diatonic triads under `1`–`7` sit under it comfortably. If the
song sounds major-bright, you're in the right neighborhood.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | the arpeggio riff | LPK25 right hand, printed |
| 2 | bass roots | LPK25 left hand, recorded |
| 3 | beat | DRUMS editor |
| 4 | (optional) chords/pads | CHORDS editor or LPK25 |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. Classic 80s pop: kick on 1 and 3, snare on 2 and 4, hats on
8ths (gated-snare feel — the looper's snare has its own decay, just place it):

```
kick    K  ·  ·  ·  |  ·  ·  ·  ·  |  K  ·  ·  ·  |  ·  ·  ·  ·
snare   ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
hat     h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·
```

## 5 · Bass

**`2` `SPACE`** → play the chord roots on beats 1 and 3, one per chord change,
sustained → **`SPACE`**. If the progression changes every bar, one root per bar
is fine; the arpeggio implies the motion.

## 6 · Chords

**`TAB`** → CHORDS, key set with `P`. 80s pop runs on the four-chord loop —
**I – V – vi – IV** = `1` `5` `6` `4`, one per bar. Place them on the downbeats
of four bars; they hold until the next chord. Or play full voicings two-handed
into track 4 while the arpeggio loops on track 1.

## 7 · Hook — LPK25

The arpeggio is the whole game:

1. **`1` `SPACE`** → `REC`.
2. Right hand: the broken-chord figure, up and down, even 16ths. Keep the wrist
   loose — it's a flow, not notes.
3. **`SPACE`** → loops.

The lead voice releases per key (no sustain pedal), so the arpeggio naturally
gets its "computer" 80s gate from your finger lifting. If it smears, you're
holding too long — lift earlier.

## 8 · Pad work — LPD8

- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = drop.
- Fills: pad 4 (open hat) on the last beat of every 4th bar; pad 5 (clap) on
  beats 2 and 4 for the chorus lift.
- `--pad-record` if you want the fills written into a take.

## 9 · Arrange & perform

- Print the arpeggio, then play it **live over the loop** for the performance
  version — the flow never gets old when it's fresh.
- **`A`** drop: silence, arpeggio alone (unmuted track 1), **`A`** back in with
  the full mix.
- Build: arpeggio → +beat → +bass → +chords. Each overdub walks an instrument in.

## 10 · Medley transition → 0:38 Axel F

**`X`** → **`T` ×4** at ≈126 → **`K`**. Tempo jumps 85 → 126 — the biggest jump
in the set. Tap it fresh; the arpeggio's afterglow is not a tempo reference.

## 11 · Capture & tips

- **`E`** per track → `takes/`.
- **This song's tip:** at 85 BPM the grid is slow enough that a rushed arpeggio
  is obvious. Build with `K` on and watch the beat view — the inverted playhead
  moves at the song's pace, not yours.
- If the arpeggio's top notes fall off the LPK25 (it tops out at C5), drop the
  whole figure an octave — the loop doesn't care, and it sits better under the
  bass anyway.
