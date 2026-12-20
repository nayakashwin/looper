# 18 — Organ Donor — DJ Shadow

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **3:03**
> **Demo:** [organ-donor-demo.mp4](organ-donor-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** trip-hop / instrumental hip-hop · **≈ BPM:** 92 · **Key:** B♭-area
> (the source — Moroder's "Tears" — is B♭ major; the hook feels minor-ish —
> *verify with `P`*) · **Feel:** 4/4, laid-back

The closer. The famous "dun dun dun... dun dun" organ-ish hook over a dusty
breakbeat — the song that ends the video (and the set) with a slow, dark,
inevitable feel. On the LPK25 it's a sparse, low hook (a few notes, repeated)
over a slow breakbeat. At ≈92 BPM it's the calmest tempo in the back half —
the perfect place to end: minimal, moody, and over before you know it.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/18-organ-donor.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/18-organ-donor.txt](../keys/18-organ-donor.txt)

**LPK25 · right hand — the hook.** The hook is ~8 notes from Giorgio Moroder's
"Tears" (1972), flipped and re-sequenced (WhoSampled/Spectrum); the source is in
**B♭ major**, but the figure is voiced dark. No reliable letter transcription
exists, so here's an **ear skeleton**:

1. Find the root by ear — start at **B♭** (the source's key) and cycle `P` until
   the triads fit.
2. Play the hook **low** (C3–B♭3 region), repeated, with the "dun dun dun… dun
   dun" rhythm: a three-note cycle, then a two-note answer.
3. Copy the exact pitches from the record — ~8 notes total; write them down as
   you find them.

*Ear skeleton — no sourced transcription exists; the contour (low, repeated,
three-plus-two) is the reliable part.*

**LPK25 · left hand — bass.** The sub root under the hook (section 5): one long
low note per bar — **B♭** if your ear lands there, otherwise the hook's root.

**LPD8 pads (live over the loop).** Dusty breakbeat: **pad 1** kick on 1 and the
"and" of 3; **pad 2** snare on 2 and 4; **pad 3** hat on 8ths. Fills: minimal —
**pad 4** open hat once per two bars. Transport: **pad 6** rec/stop, **pad 7**
overdub, **pad 8** mute all.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 92 --click --lead-voice organ --pad-record
```

> **Lead voice:** `organ` — the DJ Shadow organ hook. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4** at ≈92, **`K`**. First `SPACE` = downbeat. Bar ≈ 2.61 s — long,
slow bars; let the click settle, don't rush.

## 2 · Key

Cycle **`P`** until the minor triads fit the hook. The Organ Donor hook is dark
and minor — play its first notes by ear, find the root, set the key. The hook
is usually one or two chords; find them. If it sounds "too bright," you're a
degree off.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | the hook | LPK25, printed |
| 2 | bass (sub root) | LPK25 left hand, recorded |
| 3 | the breakbeat | DRUMS editor |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. The Organ Donor beat is a **dusty breakbeat** — slow,
laid-back, slightly swung. Trip-hop drums are sparse and heavy:

```
kick    K  ·  ·  ·  |  ·  ·  ·  ·  |  ·  ·  K  ·  |  ·  ·  ·  ·
snare   ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
hat     h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·
```

Kick on 1 and the "and" of 3, snare on 2 and 4, hats on 8ths. The breakbeat's
feel is *lazy* — place the steps, then listen: if it sounds too straight, move
the snare a hair late (you can't nudge steps in the editor, so play it
loose by ear when auditioning with `SPACE`). Trip-hop is the genre where
"sloppy" is a feature.

## 5 · Bass

**`2` `SPACE`** → the sub root: one long sustained low note per bar (or per two
bars), following the hook's root. Trip-hop bass is a glide, not a line — hold
it. Low on the LPK25 (C3 region), firm velocity. The bass is the floor; the
hook is the ceiling.

## 6 · Chords

The hook is the harmony. **`TAB`** → CHORDS, key set, place the minor chord(s)
on the downbeats if you want them held (organ-ish pad bed); or play the hook
two-handed into track 1 (more faithful — the hook is percussive, not sustained).
If you use the editor, the sustained chords sound organ-like, which is *on
brand* for this song (the hook is literally an organ-ish synth).

## 7 · Hook — LPK25

The hook is **sparse, low, and repeated** — the "dun dun dun... dun dun" figure:

1. **`1` `SPACE`** → `REC`.
2. Right hand (or both): the hook — a few notes, repeated, low and dark. Play
   it exactly as many times as it appears in one bar (or two).
3. **`SPACE`** → loops.

Velocity: the hook is moody — medium velocity, not hard. Lean into the first
note of each cycle, soften the rest. The repetition *is* the hook; don't
embellish it.

## 8 · Pad work — LPD8

- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = drop.
- Fills: minimal — pad 1 (kick) softening into the downbeat, pad 4 (open hat)
  once per two bars. Restraint is the arrangement (trip-hop is the genre of
  empty space).
- `--pad-record` if you want the fills written in.

## 9 · Arrange & perform (the closer)

- Build: hook → +beat → +bass. Three layers, no more — at 92 BPM, density is
  mud.
- **The drop:** **`A`** (silence) → one bar of hook alone (mute the beat, `3`
  `M`) → **`A`** back in with everything. The slow tempo makes the drop hit
  like a slow punch.
- **End the set:** the Organ Donor hook is the perfect closer — it's repetitive,
  dark, and fades naturally. Let the loop run, mute the beat (`3` `M`) for the
  last pass, let the hook ring out alone, then `X` to silence. That's the
  "lights out" ending.

## 10 · Medley transition → end of set

This is the last song. After the final pass: **`X`** (clear all) → silence.
Or let the hook loop fade naturally (mute the beat, let it ring, then `X`).

## 11 · Capture & tips

- **`E`** per track → `takes/`.
- **This song's tip:** the breakbeat's lazy feel is the difficulty — place the
  steps, then listen. If it sounds too straight, it's not trip-hop. Audition
  with `SPACE` and adjust by ear (you can't nudge steps, but you can re-place
  them: `Z` to clear, re-type).
- **Hand care:** this is the easiest hook in the back half — sparse, slow,
  repeated. After the Tarantella and Entertainer, this is your recovery song.
  Play it loose, let the loop carry you, and end the set on a slow, dark note.