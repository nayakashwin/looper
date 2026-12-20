# 9 — Every Time We Touch — Cascada

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **1:23**
> **Demo:** [everytime-we-touch-demo.mp4](everytime-we-touch-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** Eurodance / hands-up · **≈ BPM:** 142 · **Key:** *verify with `P`* ·
> **Feel:** 4/4, four-on-the-floor

The piano-hook Eurodance anthem — the riff that *is* the chorus. Cascada's
version is one of the most recognized piano riffs in dance music, which makes it
ideal for the LPK25: the hook is literally a keyboard part. At ≈142 BPM it sits
right next to Better Off Alone in tempo, so the medley flows.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/09-everytime-we-touch.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/09-everytime-we-touch.txt](../keys/09-everytime-we-touch.txt)

**LPK25 · right hand — the hook.** Key: **F minor** (141–142 BPM). The opening
phrase (approximate):

```
Bb3  C4  C4  F4  F4  C4  Ab3  F3
```

The full melody lives in the range **G#3–A#4** (Hooktheory) — it never leaves the
F-minor neighborhood. *Approximate — verify by ear; play the phrase twice, the
second time landing on the tonic (F). Even 8ths, percussive attack.*

**LPK25 · left hand — chords.** The progression (sourced): **Ab – Eb – Fm – Db**,
one per bar. Left hand: root on beat 1, or full triads on the off-beats for the
eurodance chord-stab feel. Bass: **F** under the Fm bar.

**LPD8 pads (live over the loop).** Four-on-the-floor: **pad 1** kick on every
beat; **pad 5** clap on 2 and 4; **pad 4** open hat on every off-beat. Transport:
**pad 6** rec/stop, **pad 7** overdub, **pad 8** mute all.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 142 --click --lead-voice saw --pad-record
```

> **Lead voice:** `saw` — the Cascada eurodance lead. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4**, **`K`**. First `SPACE` = downbeat. Bar ≈ 1.69 s.

## 2 · Key

Cycle **`P`** until the triads fit the riff. It's a bright, anthemic minor-or-major
hook (depending on the arrangement you know) — play the riff's first chord by ear,
find the root, set the key. The CHORDS editor's `1`–`7` should sit under it
comfortably.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | the piano riff | LPK25, printed |
| 2 | bass | LPK25 left hand, recorded |
| 3 | groove | DRUMS editor |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. Hands-up Eurodance:

```
kick    K  ·  ·  ·  |  K  ·  ·  ·  |  K  ·  ·  ·  |  K  ·  ·  ·
clap    ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
hat     h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·
```

Four-on-the-floor, clap on 2 and 4, hats on 8ths. Add open hats (`o`) on the
off-beats for the lift if you want the bigger-room sound.

## 5 · Bass

**`2` `SPACE`** → root on beats 1 and 3, sustained. Eurodance bass is a deep
pedal — one firm note per bar, low on the LPK25 (C3–E3 region).

## 6 · Chords

The riff implies a four-chord anthemic loop. **`TAB`** → CHORDS, key set, place
the degrees one per bar (the classic I–V–vi–IV = `1` `5` `6` `4` fits most
Eurodance anthems; verify against the riff by ear). Chords hold until the next.

## 7 · Hook — LPK25

The riff is **chordal and singable** — this is the most "piano song" hook in the
set:

1. **`1` `SPACE`** → `REC`.
2. Right hand: the riff as chord stabs or a flowing figure, whichever you know
   better. Medium-high velocity — it's an anthem.
3. **`SPACE`** → loops.

If you know it as a vocal line, play the vocal melody's notes on the LPK25 —
the looper's lead voice is a piano tone, and the melody transfers note-for-note.

## 8 · Pad work — LPD8

- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = drop.
- Fills: pad 5 (clap) on beats 2 and 4, pad 4 (open hat) into section changes.
- `--pad-record` for written fills.

## 9 · Arrange & perform

- Build: riff → +groove → +bass → +chords. Each overdub walks an instrument in.
- **`A`** drop for the "chorus" moment: silence a bar, clap-pad build, **`A`**
  back in with everything.
- Mute the riff (`1` `M`) for a breakdown bar, unmute on the downbeat — muted
  tracks keep running, so they re-enter in time.

## 10 · Medley transition → 1:37 Heaven

**`X`** → **`T` ×4** at ≈138 → **`K`**. Tempo dips slightly (142 → 138); re-tap.

## 11 · Capture & tips

- **`E`** per track → `takes/`.
- **This song's tip:** the riff is chordal — if your stabs smear, lift between
  chords (the lead voice releases per key; no sustain pedal). Staccato chords =
  the Eurodance bounce.
- At 142 BPM, bars are under 1.7 s. One clean pass per loop; `C` and re-record
  beats fixing a sloppy take.
