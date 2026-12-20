# 8 — Better Off Alone — Alice Deejay

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **1:02**
> **Demo:** [better-off-alone-demo.mp4](better-off-alone-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** Eurodance / trance-pop · **≈ BPM:** 140 · **Key:** *verify with `P`*
> (minor, euphoric) · **Feel:** 4/4, four-on-the-floor

The euphoric trance-pop anthem — the piano-ish riff that hits you in the chest.
Directly after Sandstorm in the video, same tempo neighborhood, same groove
family, but the melody is brighter and more "hand's in the air." On the LPK25:
right hand on the riff, four-on-the-floor underneath, and the drop is your
`A`-mute button.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/08-better-off-alone.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/08-better-off-alone.txt](../keys/08-better-off-alone.txt)

**LPK25 · right hand — the riff.** The common kalimba transcription (approximate):

```
C° C° A C° C° B G G° G° E°   (repeat)
```

(`°` = one octave below the same letter without the mark — read it as
**C3 C3 A3 C3 C3 B3 G3 G3 G3 E3** if middle C is C4 on your LPK25; shift the
whole figure up an octave if it sits too low.)

*Approximate — verify by ear. Published in B major at ≈138 BPM (musicnotes); the
tab above is in C — transpose to whatever `P` lands on. Even, bright, staccato —
the euphoric "hands in the air" attack.*

**LPK25 · left hand — bass.** Root on beat 1, one per bar, following the riff's
harmony. It circles around one tonic — find the root by ear, then hold it low.

**LPD8 pads (live over the loop).** Four-on-the-floor: **pad 1** kick on every
beat; **pad 5** clap on 2 and 4; **pad 4** open hat on every off-beat. For the
breakdown: **pad 8** mute all, then bring the kick back in for the drop.
Transport: **pad 6** rec/stop, **pad 7** overdub.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 140 --click --lead-voice saw --pad-record
```

> **Lead voice:** `saw` — the eurodance lead of the original. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4**, **`K`**. First `SPACE` = downbeat. Bar ≈ 1.71 s.

## 2 · Key

Cycle **`P`** until the minor triads fit the riff's brightness. The riff is
euphoric-minor — if it sounds "sad," you're a degree off. Play the riff's first
note by ear, set the root, confirm with the CHORDS editor.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | the riff | LPK25 right hand, printed |
| 2 | bass | LPK25 left hand, recorded |
| 3 | groove | DRUMS editor |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. Eurodance four-on-the-floor with claps:

```
kick    K  ·  ·  ·  |  K  ·  ·  ·  |  K  ·  ·  ·  |  K  ·  ·  ·
clap    ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
hat     h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·
```

Kick every beat, clap on 2 and 4, closed hats on 8ths (swap some for open hats —
`o` — on the off-beats if you want the trance lift).

## 5 · Bass

**`2` `SPACE`** → root on beats 1 and 3, or sustained root per bar. Eurodance
bass is simple and deep — one firm note per bar is faithful.

## 6 · Chords

**`TAB`** → CHORDS, key set. The riff's implied progression is a minor-key loop
(i – VI – III – VII or similar). Place the degrees one per bar if you want a pad
bed; or let the riff carry the harmony alone.

## 7 · Hook — LPK25

The riff is **bright, repeated, and singable**:

1. **`1` `SPACE`** → `REC`.
2. Right hand: the riff, even 8ths/16ths, medium-high velocity (it's a euphoric
   hook — play it like you mean it).
3. **`SPACE`** → loops.

If the riff is two bars, play it twice around before stopping. The looper rounds
to whole bars, so a half-bar overshoot becomes silence at the loop's end — where
a tail belongs.

## 8 · Pad work — LPD8

- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = drop (the star of this song).
- Fills: pad 5 (clap) doubling the backbeat, pad 4 (open hat) on the last off-beat
  of each bar.
- `--pad-record` for written fills.

## 9 · Arrange & perform

- **The drop is the song.** Build: groove + riff → **`A`** (silence) for a bar →
  pad 1 kick build → **`A`** back in on the downbeat with everything. That's the
  Alice Deejay moment.
- Mute the riff (`1` `M`) for the "breakdown" bar, unmute for the drop — muted
  tracks keep running, so they re-enter *in time*.
- Dynamics: sparse → full → silence → full. The silence is the loudest part.

## 10 · Medley transition → 1:23 Every Time We Touch

**`X`** → **`T` ×4** at ≈142 → **`K`**. Tempo is nearly identical (140 → 142) —
but re-tap anyway; the grid anchors to your first `SPACE`, and a fresh tap keeps
the next song's takes clean.

## 11 · Capture & tips

- **`E`** per track → `takes/`.
- **This song's tip:** 140 BPM four-on-the-floor is fast bars (1.71 s). Record
  the riff in **one pass** — don't try to fix it mid-take. Bad pass? `C`, breathe,
  re-record.
- The euphoric feel comes from velocity: play the riff's high notes slightly
  harder than the low ones. The lead voice is velocity-scaled — use it.
