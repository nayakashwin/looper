# 3 — Still D.R.E. — Dr. Dre

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **0:18**
> **Demo:** [still-dre-demo.mp4](still-dre-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** West-coast hip-hop · **≈ BPM:** 93 · **Key:** E minor — the riff is
> an Em7 arpeggio (*verify with `P`*) · **Feel:** 4/4, half-time feel

The most piano-forward track in the hip-hop block: the Still D.R.E. riff is a
descending minor-key vamp played on the keyboard, not a vocal line. Two hands,
low and ominous. This is the one where the LPK25's velocity sensitivity does the
most expressive work — lean into the downbeats.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/03-still-dre.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/03-still-dre.txt](../keys/03-still-dre.txt)

**LPK25 · right hand — the riff.** Key: **E minor**. Two versions circulate
(instrumentinsight); the first matches the record's whining piano:

- **Version A (use this):** **E4 – G4 – B4 – D5 – E5 – G5 – E5 – D5** — an Em7
  arpeggio, smooth and looping. *D5/E5/G5 sit at or past the LPK25's C5 top, so
  play it one octave down instead: **E3 – G3 – B3 – D4 – E4 – G4 – E4 – D4** —
  fits cleanly and sounds low and ominous, which is the point.*
- **Version B (the descending one, also circulating):** **E4 – D4 – C4 – B3 –
  A3 – G3 – F#3 – E3**, twice.

*Approximate — both are transcriptions; A is the one that fits the Em7 harmony.
Verify by ear; the riff loops continuously.*

**LPK25 · left hand — bass/chords.** **E** root, or the progression the source
describes: **Em – Am – Bm**, one per bar, low and sustained.

**LPD8 pads (live over the loop).** West-coast, half-time feel: **pad 1** kick on
1 and 3 (soft); **pad 2** snare on 2 and 4; **pad 3** hat on 8ths with **pad 4**
open hat on the "and" of 4. Transport: **pad 6** rec/stop, **pad 7** overdub,
**pad 8** mute all.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 93 --click --lead-voice ep --pad-record
```

> **Lead voice:** `ep` — the Rhodes-ish electric piano of the Dr. Dre hook. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4**, **`K`**. First `SPACE` = downbeat. At 93 BPM a bar ≈ 2.58 s.

## 2 · Key

Cycle **`P`** until the minor triads fit the vamp. The riff walks down a minor
scale figure — play its first note by ear, find it on the LPK25, set the key root
to it. D minor is the common transcription; if your ear says otherwise, the ear
wins.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | the piano vamp | LPK25 both hands, printed |
| 2 | (optional) sub root | LPK25 left hand, recorded |
| 3 | beat | DRUMS editor |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. The Still D.R.E. beat is famously **sparse** — kick, a
single snare feel, almost nothing else. Half-time shape:

```
kick    K  ·  ·  ·  |  ·  ·  ·  ·  |  ·  ·  ·  ·  |  ·  ·  ·  ·
snare   ·  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·
hat     ·  ·  h  ·  |  ·  ·  h  ·  |  ·  ·  h  ·  |  ·  ·  h  ·
```

Kick on 1 only, snare on 3 (the half-time backbeat), sparse hats. That emptiness
is the point — don't fill it. `SPACE` to audition each step as you write it.

## 5 · Bass

Optional — the piano vamp owns the low end here. If you want weight: **`2`
`SPACE`**, one sustained root per bar on beats 1–2, soft velocity.

## 6 · Chords

The vamp is a minor-key loop — often just two chords. **`TAB`** → CHORDS, key
set, place them one per bar if you want the editor to hold them; or play them
two-handed into track 1 (section 7), which is how the song actually feels.

## 7 · Hook — LPK25

This is a **two-handed** hook:

1. **`1` `SPACE`** → `REC`.
2. Left hand: the low root/bass notes of the vamp. Right hand: the descending
   minor figure on top.
3. Play it exactly once around (the vamp is 1–2 bars), then **`SPACE`**.
4. Velocity is the expression: accent the first note of each pass, soften the
   tail. The lead voice is velocity-scaled — hit harder, hear louder, in the
   recording too.

If the vamp is longer than one bar, record two bars: start `REC`, play through,
stop on the bar line. The looper rounds to whole bars either way.

## 8 · Pad work — LPD8

- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = drop.
- Fills are minimal by design: pad 1 (kick) softening into the downbeat, pad 4
  (open hat) once per two bars. Restraint is the arrangement.

## 9 · Arrange & perform

- Print the vamp, then **mute it (`1` `M`)** and play it live — the Dre move is
  the vamp sitting under everything, so live re-playing it fresh each pass keeps
  it alive.
- **`A`** drop before the medley's next song: silence, one kick pad hit, **`A`**
  back in.
- Dynamics: vamp alone → +beat → +live re-play. Three layers, no more.

## 10 · Medley transition → 0:30 Take On Me

**`X`** → **`T` ×4** at ≈85 → **`K`**. This is the biggest tempo drop in the set
(93 → 85) and the biggest style flip — tap it fresh, don't estimate.

## 11 · Capture & tips

- **`E`** per track → `takes/`.
- **This song's tip:** the vamp's descending line is easy to smear — notes ring
  until you release the key (sustain pedal is ignored by the lead voice). Lift
  each finger as the next note sounds if you want the staccato West-coast bite,
  or hold for the sustained version. Decide which before you press `REC`.
- If the loop sounds thin, it's not the looper — the LPK25's piano tone is a
  synth piano. Add `--lead 1.3` at launch if you want it bigger (affects what
  you hear and what records, identically).
