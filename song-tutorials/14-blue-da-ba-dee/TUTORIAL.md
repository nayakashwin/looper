# 14 — Blue (Da Ba Dee) — Eiffel 65

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **2:19**
> **Demo:** [blue-da-ba-dee-demo.mp4](blue-da-ba-dee-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** Eurodance / bubblegum dance · **≈ BPM:** 99 · **Key:** *verify with
> `P`* · **Feel:** 4/4

The simplest hook in the set — and that's the point. "Da ba dee da ba ba dee,
da ba dee da ba dee" is a handful of notes that everyone on Earth knows. On the
LPK25 it's a few right-hand notes over a four-on-the-floor groove. After the
tempo whiplash of HUMBLE. (150 → 99), this is the set's palate cleanser: easy,
infectious, and a good place to let your hands relax before the finale block.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/14-blue-da-ba-dee.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/14-blue-da-ba-dee.txt](../keys/14-blue-da-ba-dee.txt)

**LPK25 · right hand — the "da ba dee" hook.** G minor (bze piano/Amosdoll,
approximate). The main figure, ×3 — four notes per bar, even 8ths, around middle
C (drop any note outside the LPK25's C3–C5 span an octave):

```
Bb  D  G  Bb   |   C  F  A  Bb   |   G  Bb  D  Eb   |   G  D  C
```

The ending phrase: **Bb D G Bb | A C F G (held)**; the bridge holds a **Dm**.
*Approximate — verify by ear; this is the set's easiest hook, so if a note feels
wrong, the ear wins.*

**LPK25 · left hand — bass.** **G – F – Eb – C**, one per bar (the sourced bass
line), low and steady. Chords: Gm – F – Eb – Cm.

**LPD8 pads (live over the loop).** Eurodance: **pad 1** kick on every beat;
**pad 5** clap on 2 and 4; **pad 3** hat on 8ths. Transport: **pad 6** rec/stop,
**pad 7** overdub, **pad 8** mute all.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 99 --click --lead-voice saw --pad-record
```

> **Lead voice:** `saw` — the Eiffel 65 synth lead. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4**, **`K`**. First `SPACE` = downbeat. Bar ≈ 2.42 s.

## 2 · Key

Cycle **`P`** until the triads fit. The hook is minor-key and sits on very few
notes — play "da ba dee" by ear (or sing it), find the root, set the key. If you
can sing the riff, you've already found the key.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | the "da ba dee" hook | LPK25 right hand, printed |
| 2 | bass | LPK25 left hand, recorded |
| 3 | groove | DRUMS editor |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. Simple Eurodance:

```
kick    K  ·  ·  ·  |  K  ·  ·  ·  |  K  ·  ·  ·  |  K  ·  ·  ·
clap    ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
hat     h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·
```

Four-on-the-floor, clap on 2 and 4, hats on 8ths. Nothing fancy — the song isn't.

## 5 · Bass

**`2` `SPACE`** → root on beats 1 and 3, or sustained per bar. The hook is busy
in its simplicity; the bass stays a pedal.

## 6 · Chords

The hook rides a tiny minor loop — often two chords. **`TAB`** → CHORDS, key
set, place them one per bar; or skip — the hook is the harmony.

## 7 · Hook — LPK25

The hook is **a few notes, repeated**:

1. **`1` `SPACE`** → `REC`.
2. Right hand: the "da ba dee" figure — it's 3–5 notes, looped. Sing it while
   you play; if you sing it right, you play it right.
3. **`SPACE`** → loops.

This is the easiest hook in the set. If you fumble it, the medley's reputation is
on the line — but the looper's grid will hide a sloppy stop (it rounds to whole
bars and waits for the bar line).

## 8 · Pad work — LPD8

- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = drop.
- Fills: pad 5 (clap) on 2 and 4, pad 4 (open hat) into the next song.
- `--pad-record` for written fills.

## 9 · Arrange & perform

- Build: hook → +groove → +bass. Three layers, done. This song doesn't need more.
- **`A`** drop: silence, one bar, **`A`** back in — even the simplest song
  deserves a drop.
- The Cyran move: print the hook, then play it **live over the loop** — "da ba
  dee" is a singalong, and playing it fresh keeps the room singing.

## 10 · Medley transition → 2:28 Cyran's original

**`X`** → then see the next tutorial — the original has no fixed tempo; you pick
it. This is the moment to *compose*, not cover.

## 11 · Capture & tips

- **`E`** per track → `takes/`.
- **This song's tip:** simplicity is the discipline. The temptation at 99 BPM is
  to fill every bar. Don't. The hook is a few notes; let them breathe. The
  four-on-the-floor groove + a pedal bass is the whole arrangement.
- If the hook's notes fall outside the LPK25's range (C3–C5), drop them an
  octave — the loop doesn't care.
