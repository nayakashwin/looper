# 5 — Axel F — Crazy Frog (Harold Faltermeyer)

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **0:38**
> **Demo:** [axel-f-demo.mp4](axel-f-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** 80s synth-funk / novelty Eurodance · **≈ BPM:** 126 · **Key:**
> *verify with `P`* · **Feel:** 4/4

The riff everyone under 30 knows from the ringing phone and the animated frog,
and everyone over 30 knows from *Beverly Hills Cop*. It's a fast single-note
synth line — the most "riff-y" thing in the set after the arpeggios. On the LPK25
it's a right-hand run of 16ths with a distinctive turn; at 126 BPM it's brisk but
playable.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/05-axel-f.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/05-axel-f.txt](../keys/05-axel-f.txt)

**LPK25 · right hand — the riff.** Key: **F minor**. The sequence (gtdb.org
transcription, approximate):

```
F  G# F  F  Bb F  Eb F | C  F  F  C# C  G# F | C  F  F  Eb C  G  F
```

*Approximate — verify by ear. Play it starting around **F4**; if any note exceeds
C5 (the LPK25 top), drop just that note an octave — the loop doesn't care. Fast
16ths; the "turn" (the C#–C–G#–F run) is where people rush.*

**LPK25 · left hand — bass.** **F** root with **Eb** approach notes (the
transcription's LH: F F Eb Eb …). The riff implies **Fm** and **Cm**.

**LPD8 pads (live over the loop).** 80s synth-funk: **pad 1** kick on 1 and the
"and" of 3; **pad 2** snare on 2 and 4; **pad 3** hat on 16ths (8ths is plenty);
**pad 4** open hat on the off-beats. Transport: **pad 6** rec/stop, **pad 7**
overdub, **pad 8** mute all.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 126 --click --lead-voice saw --pad-record
```

> **Lead voice:** `saw` — the Beverly Hills Cop synth-riff sound. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4**, **`K`**. First `SPACE` = downbeat. Bar ≈ 1.90 s.

## 2 · Key

The Axel F riff is minor-key and sits on a small set of notes. Play its opening
notes by ear, find the root on the LPK25, cycle **`P`** until the diatonic triads
fit. If you know the *Beverly Hills Cop* theme's root, that's it.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | the riff | LPK25 right hand, printed |
| 2 | bass | LPK25 left hand, recorded |
| 3 | beat | DRUMS editor |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. 80s pop-funk: kick on 1 and the "and" of 3, snare on 2 and
4, hats on 16ths for drive:

```
kick    K  ·  ·  ·  |  ·  ·  ·  K  |  ·  ·  ·  ·  |  ·  ·  ·  ·
snare   ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
hat     h  h  h  h  |  h  h  h  h  |  h  h  h  h  |  h  h  h  h
```

(Hats on every 16th is optional — 8ths (`h` on every other step) is plenty at
this tempo and leaves your hand free.)

## 5 · Bass

**`2` `SPACE`** → root notes on beats 1 and 3 (or a driving 8th-note root line —
the funk likes motion), sustained per chord → **`SPACE`**.

## 6 · Chords

The riff implies a minor vamp of two chords. **`TAB`** → CHORDS, key set, place
them one per bar — or skip; the riff is the harmony.

## 7 · Hook — LPK25

1. **`1` `SPACE`** → `REC`.
2. Right hand: the riff as written — fast 16ths, that distinctive turn near the
   end of each cycle. Play it cleanly once; don't chase speed on the first pass.
3. **`SPACE`** → loops.

The riff's speed is the difficulty. Practice it at half the click's pace first
(`K` off, play it slow and even), then record with the click on. The looper
doesn't care how you played it — only that it's on the grid.

## 8 · Pad work — LPD8

- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = drop.
- **This song loves fills:** pad 3/4 (hats) in a 16th-note run into the downbeat,
  pad 5 (clap) on beats 2 and 4. The Crazy Frog version is literally a novelty
  track about a ringing phone — a pad "ding" fill is on-brand.
- `--pad-record` to write fills into a take.

## 9 · Arrange & perform

- Print the riff → play it **live over the loop** (the Cyran move) → the loop
  becomes your safety net if you fumble.
- **`A`** drop: silence, one hat-pad run, **`A`** back in.
- Build: riff → +beat → +bass → +fills.

## 10 · Medley transition → 0:47 Jump

**`X`** → **`T` ×4** at ≈112 → **`K`**. Tempo drops slightly (126 → 112); re-tap.

## 11 · Capture & tips

- **`E`** per track → `takes/`.
- **This song's tip:** the riff's turn is where people rush. Isolate it: play the
  last two beats of the riff alone, loop-style, until it's even. Then re-record
  the whole thing — `C` clears the track, two seconds lost, clean take gained.
- At 126 BPM a bar is under 2 s — if your take stops mid-bar, the `enters in
  0.6s` wait on the track row is normal; it's waiting for the bar line, not
  broken.
