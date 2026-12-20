# 13 — HUMBLE. — Kendrick Lamar

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **2:06**
> **Demo:** [humble-demo.mp4](humble-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** trap · **≈ BPM:** 150 (half-time feel = 75) · **Key:** minor
> (*verify with `P`*) · **Feel:** 4/4, half-time

The trap anthem — an aggressive piano/horn riff over a half-time beat with
skittering hats. On the LPK25: the hook is a punchy minor riff (stabs, not
arpeggios), and the **DRUMS editor's trap pattern is the hard part** — snare on
3, hats on 16ths with rolls. The looper's 16-step grid is exactly a trap bar, so
this one programs cleanly.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/13-humble.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/13-humble.txt](../keys/13-humble.txt)

**LPK25 · right hand — the riff.** Two chords only — Eb minor and Ab minor
(Splice) — one aggressive figure (approximate):

```
Eb4  Eb4  Eb4  Eb4  Ab4  Ab4  Eb4  Eb4
```

*Approximate — the repeated-note + two-note turn is the recognizable shape;
verify the exact rhythm by ear. Staccato, accented, no sustain — trap piano is
percussive.*

**LPK25 · left hand — bass.** **Eb** root (or Ab under the Abm bar), one per bar,
low. The harmony never leaves the Ebm/Abm pair — that's the whole song.

**LPD8 pads (live over the loop).** Trap, half-time: **pad 1** kick on 1 and the
"and" of 3 (plus rolls); **pad 2** snare on 3 only (half-time feel); **pad 3**
hat on 16ths with rolls on the "a" of 4. Transport: **pad 6** rec/stop,
**pad 7** overdub, **pad 8** mute all.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 150 --click --lead-voice piano --pad-record
```

> **Lead voice:** `piano` — the dry, dark piano of the beat. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4**, **`K`**. First `SPACE` = downbeat. Bar ≈ 1.60 s. Note: the *feel*
is half-time (75), but the grid runs at 150 — the snare lands on beat 3, which
is the half-time backbeat.

## 2 · Key

Cycle **`P`** until the minor triads fit the riff. Trap hooks are dark and minor
— play the riff's root by ear, set the key. The riff is usually one or two chords;
find them.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | the riff | LPK25, printed |
| 2 | bass (808-style) | LPK25 left hand, recorded |
| 3 | trap beat | DRUMS editor |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. Trap, half-time:

```
kick    K  ·  ·  ·  |  ·  ·  ·  K  |  ·  K  ·  ·  |  ·  ·  ·  ·
clap    ·  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·
hat     h  h  h  h  |  h  h  h  h  |  h  h  h  h  |  h  h  h  h
```

**Snare/clap on beat 3 only** (step 9 — the half-time backbeat), kick syncopated
(1, the "and" of 2, and the "a" of 3), hats on every 16th. For hat rolls, step
back to a hat step and press `h` repeatedly — each press re-triggers the voice
(one-shot), which reads as a roll.

## 5 · Bass

**`2` `SPACE`** → the 808 root: one long sustained low note per bar (or per two
bars), following the riff's root. Trap bass is a glide, not a line — hold it.
Low on the LPK25 (C3 region), firm velocity.

## 6 · Chords

The riff is the harmony. **`TAB`** → CHORDS, key set, place the minor chord(s)
on the downbeats if you want them held; or play the riff two-handed into track 1
(more faithful — trap riffs are percussive).

## 7 · Hook — LPK25

The riff is **punchy and minor** — stabs and short figures, not flow:

1. **`1` `SPACE`** → `REC`.
2. Right hand: the riff, accented, staccato. Lift between notes (no sustain
   pedal — the lead voice releases per key).
3. **`SPACE`** → loops.

Velocity: trap is about attitude — hit the downbeats hard, soften the pickups.

## 8 · Pad work — LPD8

- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = drop.
- **Pad 5 (clap)** doubling the snare on beat 3 — live, for the half-time slam.
- Pad 1 (kick) for syncopated 808 accents.
- `--pad-record` for written fills.

## 9 · Arrange & perform

- Build: riff → +beat → +bass → +live clap on 3. The clap-on-3 is the trap slam.
- **`A`** drop: silence, kick-pad build, **`A`** back in — the "HUMBLE" moment.
- Mute the riff (`1` `M`) for a verse bar (beat + bass only), unmute for the
  hook.

## 10 · Medley transition → 2:19 Blue (Da Ba Dee)

**`X`** → **`T` ×4** at ≈99 → **`K`**. Tempo drops hard (150 → 99) and the style
flips to Eurodance. Tap fresh.

## 11 · Capture & tips

- **`E`** per track → `takes/`.
- **This song's tip:** the half-time feel trips people up — the grid is 150, but
  your hand should feel like 75. Keep `K` on while building; the click's
  downbeat accent (every bar) is your anchor, and the snare-on-3 is the groove.
- Hat rolls: re-press `h` on the same step for a roll, or spread `h` across
  adjacent steps. The one-shot decay makes it read as a trap roll naturally.
