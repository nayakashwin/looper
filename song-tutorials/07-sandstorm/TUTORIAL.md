# 7 — Sandstorm — Darude

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **0:54**
> **Demo:** [sandstorm-demo.mp4](sandstorm-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** trance · **BPM:** 136 (one of the few certain ones) · **Key:** E
> minor (Hooktheory/HDpiano — confident) · **Feel:** 4/4, four-on-the-floor

The trance classic, and the first song in the set where the **beat is the hook as
much as the melody**. The Sandstorm melody is a repeating two-bar synth line in
E minor over a relentless four-on-the-floor kick. On the LPK25: right hand plays
the melody, the DRUMS editor owns the groove, and the whole thing locks to the
grid harder than any other song here.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/07-sandstorm.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/07-sandstorm.txt](../keys/07-sandstorm.txt)

**LPK25 · right hand — the melody.** Key: **E minor**. The main riff is a
repeated-note figure by design — the famous "dee dee dee dee":

```
E4 E4 E4 E4 E4 E4 E4 E4 | E4 E4 E4 E4 E4 E4 F4 E4   (turn at the end)
```

The breakdown holds the highest note (**B4**) for four beats, then descends in
16ths. *Approximate — the repeated-E + turn is the recognizable part (HDpiano and
recordernotes both describe it as a repeated-note riff); the exact turns are by
ear. Even 16ths, medium velocity. Hooktheory logs the melody range as **A4–E5** —
if the record sits higher than this figure, shift it up; A4–E5 still fits on the
LPK25.*

**LPK25 · left hand — chords/bass.** The progression (Hooktheory, **exact**):
**Em – Am7 – G – D – Em – Am – Em – D7sus2**, one per bar, ×2. Voicings
(Amosdoll): Em = E–G–B, C = G–C–E (2nd inv), G = G–B–D, D = D–F#–A, Am = A–C–E.
Bass: **E** — sustained per bar, or a driving 8th-note E root line (the trance
signature).

**LPD8 pads (live over the loop).** Four-on-the-floor: **pad 1** kick on every
beat; **pad 5** clap on 2 and 4; **pad 4** open hat on every off-beat (the "and")
— that off-beat open hat is the trance signature. Builds: pad 1 ×4 into a section
change, pad 2 fast for a snare roll. Transport: **pad 6** rec/stop, **pad 7**
overdub, **pad 8** mute all.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 136 --click --lead-voice saw --pad-record
```

> **Lead voice:** `saw` — the Darude trance lead. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4**, **`K`**. First `SPACE` = downbeat. Bar ≈ 1.76 s — short bars, so
record the melody in one clean pass.

## 2 · Key

**E minor.** Set it: **`TAB`** → CHORDS → **`P`** until the key readout says E
(and the triads fit). If you're tapping tempo instead, just play the melody's
first note and confirm it's an E by ear.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | the melody | LPK25 right hand, printed |
| 2 | bass (root 8ths or sustained E) | LPK25 left hand, recorded |
| 3 | the groove | DRUMS editor |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. Four-on-the-floor trance:

```
kick    K  ·  ·  ·  |  K  ·  ·  ·  |  K  ·  ·  ·  |  K  ·  ·  ·
clap    ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
ohat    ·  ·  o  ·  |  ·  ·  o  ·  |  ·  ·  o  ·  |  ·  ·  o  ·
```

Kick on every beat, clap/snare on 2 and 4, **open hat on every off-beat** (the
"and") — that off-beat open hat is the trance signature. `o` on steps 3, 7, 11,
15.

## 5 · Bass

Two options, both good:

- **Sustained:** **`2` `SPACE`**, one E per bar, low (E3), firm velocity.
- **Driving:** 8th-note E root line (the classic trance bass) — play E on every
  other 16th step. More energy, more fingers.

## 6 · Chords

The melody is diatonic in E minor — the CHORDS editor in key E (`P`) will fit
under it. If you want a pad bed: **`TAB`** → CHORDS, place the i – iv – III – VII
degrees (in E minor: `1` `4` `3` `7`) one per bar, sustained. Optional — the
melody + groove is already full.

## 7 · Hook — LPK25

The Sandstorm melody is a **repeating two-bar line** — the "dee dee dee dam"
figure:

1. **`1` `SPACE`** → `REC`.
2. Right hand: the melody, even rhythm, medium velocity. It's repetitive by
   design — play it twice around if the loop needs two bars.
3. **`SPACE`** → loops.

The melody is the most hummable in the set. If you can sing it, sing it while
playing — if you sing it wrong, the loop will teach you.

## 8 · Pad work — LPD8

- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = drop.
- **Trance fills:** pad 4 (open hat) is already in the groove — use pads 1–3 for
  builds: kick quadrupling (pad 1 ×4) into a section change, snare roll (pad 2
  fast) into the drop.
- `--pad-record` to write builds into a take.

## 9 · Arrange & perform

- The trance arrangement is **build and drop**: groove + melody → mute the
  melody (`1` `M`) for a bar of pure groove (the "breakdown") → unmute → full.
- **`A`** drop: silence everything, one kick-pad build, **`A`** back in on the
  downbeat — the most satisfying drop in the medley.
- Dynamics by accumulation: groove → +melody → +bass → +fills.

## 10 · Medley transition → 1:02 Better Off Alone

**`X`** → **`T` ×4** at ≈140 → **`K`**. Tempo barely moves (136 → 140) but the
style shifts from trance to Eurodance — re-tap anyway; the grid rewards precision.

## 11 · Capture & tips

- **`E`** per track → `takes/`.
- **This song's tip:** 136 BPM with four-on-the-floor is metronome territory —
  keep `K` on while building and let the click be your teacher. If the melody
  lands `off-grid`, you rushed the stop; re-record, don't nudge.
- The off-beat open hats + kick on every beat is the hardest groove to *play
  live* on pads in this set — if your hand tires, let the DRUMS editor carry it
  and use pads only for builds.
