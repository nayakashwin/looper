# 2 — The Real Slim Shady — Eminem

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **0:10**
> **Demo:** [slim-shady-demo.mp4](slim-shady-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** hip-hop / comedy rap · **≈ BPM:** 104 · **Key:** minor (*verify with
> `P`*) · **Feel:** 4/4

Ten seconds of video, one job: land the most recognizable piano-adjacent hook of
2000. The song's intro riff is a minor-key piano/vocal figure everyone knows —
on the LPK25 it's a short, staccato right-hand line over a boom-bap beat.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/02-the-real-slim-shady.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/02-the-real-slim-shady.txt](../keys/02-the-real-slim-shady.txt)

**LPK25 · right hand — the riff.** Key: **C minor** (ChordU: Cm G Fm Eb Ab F Bb).
The hook (approximate, from a theory-breakdown transcript):

- Two staccato notes: **C4 – Eb4** (same pitches as the bass — the "dun dun" open).
- Then an arpeggio up: **G4 – Ab4 – C5**.
- Down: **Ab4 – G4 – Ab4**, ending in a quick trill on the top note.
- The stab under it: C minor in 2nd inversion — **G3 – C4 – Eb4** together.

*Approximate — contour sourced; verify the trill and exact rhythm by ear.*

**LPK25 · left hand — bass.** **C** root on beat 1 (C2/C3); the stab's **G** bass
under the inversion.

**LPD8 pads (live over the loop).** Boom-bap: **pad 1** kick on 1 and 3 (plus a
pickup on the "and" of 4); **pad 2** snare on 2 and 4; **pad 3** hat on 8ths.
Transport: **pad 6** rec/stop, **pad 7** overdub, **pad 8** mute all.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 104 --click --lead-voice piano --pad-record
```

> **Lead voice:** `piano` — the dry piano tone of the beat. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4** in time, **`K`** for the click. First `SPACE` = downbeat.

## 2 · Key

Cycle **`P`** until the triads fit. This hook is minor and sits mostly on two
chords — find the root by ear on the LPK25, then set the key to it. If you can
sing the riff, sing the first note and play it back; that's your root.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | the riff | LPK25 right hand, printed |
| 2 | bass root | LPK25 left hand, recorded |
| 3 | beat | DRUMS editor |
| 4 | (optional) vocal | live only |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. Straight boom-bap, no frills:

```
kick    K  ·  ·  ·  |  ·  ·  ·  ·  |  ·  ·  K  ·  |  ·  ·  ·  ·
snare   ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
hat     h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·
```

Keystrokes: cursor to step 1 → `k`; step 7 → `k` (the "and" of 2… actually step 10
is the "and" of 3 — use the grid above); steps 5 and 13 → `s`; hats on every
second step. `SPACE` auditions, `Z` clears a step, `X` clears the whole kit.

## 5 · Bass

**`2` `SPACE`** → play the root low (C3–E3) on beats 1 and 3, sustained →
**`SPACE`**. One note per bar is enough; the beat carries the motion.

## 6 · Chords

Optional. If the riff implies a vamp, **`TAB`** → CHORDS, set the key, place the
two chords one per bar. Otherwise skip — the riff *is* the harmony here.

## 7 · Hook — LPK25

The riff is **short and staccato** — the opposite of In Da Club's sparse stabs.

1. **`1` `SPACE`** → `REC`.
2. Play the riff with the right hand, staccato (lift between notes — the lead
   voice releases per key, there's no sustain pedal).
3. **`SPACE`** → loops.

If your first pass is sloppy, **`C`** to clear and re-record — at 104 BPM a bar is
≈2.3 s, so a bad take costs you two seconds, not a minute.

## 8 · Pad work — LPD8

- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = mute-all (your drop).
- Fills: pad 2 (snare) on the last beat of every second bar; pad 5 (clap) doubling
  the snare for a harder backbeat.
- `--pad-record` is on — fills played while a track records are written into the take.

## 9 · Arrange & perform

- Sparse: riff + hats. Full: +kick/snare +bass.
- **`A`** for the drop — silence a bar, pad fill, **`A`** back in on the downbeat.
- The Cyran move: after printing the riff, **mute track 1 (`1` `M`)** and play
  the riff live over the beat — the hook as performance, fresh every pass.

## 10 · Medley transition → 0:18 Still D.R.E.

**`X`** → **`T` ×4** at ≈93 → **`K`** → next hook. Tempo drops here; re-tap,
don't reuse.

## 11 · Capture & tips

- **`E`** per track → `takes/`.
- **This song's tip:** the riff is easy to rush at 104. Build with the click on
  (`K`) and watch the beat view (`B` is on by default) — the inverted playhead
  shows you exactly where you are in the bar. If the take lands `off-grid`, you
  stopped more than a block late; re-record rather than fight it.
- Staccato technique: play from the fingers, lift immediately. Held keys ring
  until release — that's how you get the riff's bounce instead of a smear.
