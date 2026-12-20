# 6 — Jump — Van Halen

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **0:47**
> **Demo:** [jump-demo.mp4](jump-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** 80s arena rock / synth-rock · **≈ BPM:** 112 · **Key:** C major
> (MusicRadar's riff roundup; some transcriptions say C minor — *verify with `P`*) · **Feel:** 4/4

The most recognizable synth intro in rock: that rising arpeggio figure before
the chord stabs. On the LPK25 it's a two-part move — the arpeggio intro (right
hand, flowing) and the chord stabs (both hands, punchy). At 112 BPM the arpeggio
is at a comfortable gallop.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/06-jump.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/06-jump.txt](../keys/06-jump.txt)

**LPK25 · right hand — the riff.** The single-note riff (MusicRadar, approximate):

```
D  E  C  C  D  D  E  C  A  G  G
```

The chord stabs under it (also MusicRadar): **G, C (2nd inv), F, F, G, G, C, F,
F, C, Gsus4** — triads, punchy, both hands. *Approximate — verify by ear; if your
ear says minor, trust the ear and slide the figure.*

**LPK25 · left hand — bass.** Root on beat 1 of each bar (pedal-ish root under
the stabs) — follow the triad roots (**C, G, F**).

**LPD8 pads (live over the loop).** Arena: **pad 1** kick on 1 and the "and" of 2;
**pad 2** snare on 2 and 4; **pad 3** hat on 8ths; **pad 4** open hat on beat 4.
Transport: **pad 6** rec/stop, **pad 7** overdub, **pad 8** mute all.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 112 --click --lead-voice saw --pad-record
```

> **Lead voice:** `saw` — the Van Halen synth-brass hook. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4**, **`K`**. First `SPACE` = downbeat. Bar ≈ 2.14 s.

## 2 · Key

The intro arpeggio outlines the tonic chord. Play its first notes by ear, find
the root, cycle **`P`** until the triads fit. MusicRadar's riff roundup puts it in
**C major**; some transcriptions say C minor — if your ear lands elsewhere, trust
the ear.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | arpeggio intro + stabs | LPK25, printed |
| 2 | bass | LPK25 left hand, recorded |
| 3 | beat | DRUMS editor |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. 80s arena: big kick pattern, snare on 2 and 4, hats on 8ths.
The gated-snare boom is the looper's snare decay — place it and let it ring:

```
kick    K  ·  ·  ·  |  ·  ·  K  ·  |  K  ·  ·  ·  |  ·  ·  ·  ·
snare   ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
hat     h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·
```

## 5 · Bass

**`2` `SPACE`** → root on beat 1 of each bar, sustained (the song's bass is a
pedal-ish root under the stabs) → **`SPACE`**.

## 6 · Chords

The stabs are single minor chords hit in unison. **`TAB`** → CHORDS, key set,
place the tonic triad (`1`) on the downbeats where the stabs land — or play the
stabs two-handed into track 1, which is more faithful.

## 7 · Hook — LPK25

Two moves, one loop:

1. **`1` `SPACE`** → `REC`.
2. **The arpeggio:** right hand, the rising figure, flowing 16ths — this is the
   intro everyone hums.
3. **The stabs:** both hands, short and punchy, on the beats where the song hits.
4. **`SPACE`** → loops.

If you only have time for one move in the medley slot, play the **arpeggio** —
it's the part everyone knows. Stabs can be a live overdub later (**`1` `SPACE`**
→ `OVERDUB` → stabs → `SPACE`).

## 8 · Pad work — LPD8

- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = drop.
- Fills: pad 1 (kick) quadrupling into the downbeat (arena build), pad 4 (open
  hat) on beat 4 of every bar.
- `--pad-record` for written fills.

## 9 · Arrange & perform

- Print arpeggio → live stabs over it → **`A`** drop with a kick-pad build →
  **`A`** back in for the "chorus" (stabs + full mix).
- The arena move: mute everything (**`A`**), let the arpeggio loop alone for a
  bar (unmute track 1), then slam the full mix back.

## 10 · Medley transition → 0:54 Sandstorm

**`X`** → **`T` ×4** at 136 → **`K`**. Tempo jumps 112 → 136 and the style flips
to trance. Tap fresh.

## 11 · Capture & tips

- **`E`** per track → `takes/`.
- **This song's tip:** the arpeggio's rising figure wants momentum — play it from
  the wrist, not the fingers, and let the last note of each cycle "lean" into the
  downbeat. Velocity: accent the cycle's first note.
- If the stabs smear (notes ringing into each other), lift your hands between
  stabs — the lead voice releases per key, so silence is your finger lifting.
