# 11 — Yeah! — Usher (feat. Lil Jon & Ludacris)

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **1:52**
> **Demo:** [yeah-demo.mp4](yeah-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** crunk / hip-hop pop · **≈ BPM:** 105 · **Key:** *verify with `P`* ·
> **Feel:** 4/4

The crunk anthem — the synth stab riff and the clap-heavy beat that defined
2004. On the LPK25: the hook is a punchy synth stab (short, accented, rhythmic),
and the **LPD8's clap pad is the song** — crunk is claps. This is the most
pad-forward tutorial in the set.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/11-yeah.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/11-yeah.txt](../keys/11-yeah.txt)

**LPK25 · right hand — the stab riff.** G-minor territory. The opening figure
(roovemusic, as written): **D5 A#4 D5 A#4 D5 A#4 A5 Bb5** — that's above the
LPK25's C5 top, so play it an octave down:

```
D4  A#3  D4  A#3  D4  A#3  A4  Bb4
```

The riff oscillates around **D–Eb** — if your ear hears Eb where the tab says D,
slide the whole figure a semitone. *Approximate — short, accented, punchy stabs;
the rhythm is the point, not the exact pitches.*

**LPK25 · left hand — bass/chords.** **G** root, one per bar. The harmony circles
around G minor with Ab/Eb color chords (sources list Ab–G–Eb–Cm–Gm — verify by
ear; the bass barely moves).

**LPD8 pads (live over the loop).** Crunk is claps: **pad 5** clap on 2 and 4
(loud — this is the hook); **pad 1** kick on 1 and 3 (plus the "and" of 4 for the
crunk stutter); **pad 2** snare doubling the clap on 2 and 4. Transport:
**pad 6** rec/stop, **pad 7** overdub, **pad 8** mute all.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 105 --click --lead-voice saw --pad-record
```

> **Lead voice:** `saw` — the synth-brass hook of the Usher track. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4**, **`K`**. First `SPACE` = downbeat. Bar ≈ 2.29 s.

## 2 · Key

Cycle **`P`** until the triads fit the stab riff. Crunk hooks are minor and
punchy — play the stab's root by ear, set the key. The riff is usually two chords
alternating; find both.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | the stab riff | LPK25, printed |
| 2 | bass | LPK25 left hand, recorded |
| 3 | beat | DRUMS editor |
| — | claps | **LPD8 pad 5, live** (the crunk layer) |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. Crunk beat — kick pattern + snare, and **leave the claps
to the pads** (that's the performance layer):

```
kick    K  ·  ·  ·  |  ·  ·  K  ·  |  K  ·  ·  ·  |  ·  K  ·  ·
snare   ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
hat     h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·
```

The syncopated kick (including the "and" of 4) is the crunk lurch. Snare on 2
and 4. Hats on 8ths.

## 5 · Bass

**`2` `SPACE`** → root on beats 1 and 3, or a syncopated root line matching the
kick. Crunk bass is bouncy — match the kick's lurch.

## 6 · Chords

The stab riff is the harmony. **`TAB`** → CHORDS, key set, place the two stab
chords one per bar if you want them held; or play the stabs two-handed into
track 1 (more faithful — crunk stabs are percussive, not sustained).

## 7 · Hook — LPK25

The stab riff is **short, punchy, rhythmic**:

1. **`1` `SPACE`** → `REC`.
2. Right hand (or both): the stab figure — short accents, not sustained chords.
   Lift between stabs (the lead voice releases per key).
3. **`SPACE`** → loops.

Velocity is everything here: crunk stabs are *hit*, not played. Lean into the
downbeats, soften the pickups.

## 8 · Pad work — LPD8 (this song's instrument)

- **Pad 5 (clap) on beats 2 and 4** — live, every bar. That's the crunk.
- Pad 5 double-time into section changes (a clap "roll" into the drop).
- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = drop.
- `--pad-record` is on: print the clap groove into a track, or play the claps
  live as a *performance* layer — your call.

## 9 · Arrange & perform

- Build: stabs → +beat → +bass → +live claps. The claps are the last layer and
  the loudest.
- **`A`** drop: silence, clap-pad build (pad 5 fast), **`A`** back in — the
  "yeah!" moment.
- Mute the stabs (`1` `M`) and let beat + claps + bass carry a verse bar; unmute
  for the chorus.

## 10 · Medley transition → 1:56 Blinding Lights

**`X`** → **`T` ×4** at ≈171 → **`K`**. The biggest tempo jump in the set (105 →
171). Tap it fresh — and see the next tutorial for surviving 171.

## 11 · Capture & tips

- **`E`** per track → `takes/`.
- **This song's tip:** the claps are live by default — that's correct for crunk.
  The groove (DRUMS editor) is the machine; the claps (pad 5) are you. Don't
  record the claps unless you want a fixed performance.
- Stab technique: play from the fingers, lift immediately. Held stabs = smear.
  Short stabs = crunk.
