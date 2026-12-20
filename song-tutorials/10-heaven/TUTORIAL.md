# 10 — Heaven — DJ Sammy

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **1:37**
> **Demo:** [heaven-demo.mp4](heaven-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** Eurodance / trance-pop vocal · **≈ BPM:** 138 · **Key:** *verify
> with `P`* · **Feel:** 4/4, four-on-the-floor

The vocal-driven Eurodance hit — the song where the *voice* is the hook and the
keyboard carries the harmony underneath. On the looper, this is the one song
where the **mic** earns its place: print the keyboard part, then sing (or play
the vocal melody) over it. It's also the song the comments kept asking about at
1:36 — the community ID'd it as DJ Sammy's "Heaven."

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/10-heaven.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/10-heaven.txt](../keys/10-heaven.txt)

**LPK25 · right hand — the vocal melody.** Key: **C major** (LetterNotePlayer),
≈132 BPM. The melody opens (approximate):

```
G  G  G  F  E  …  E  C  D
```

Sing it first (this is the mic song), then play it — the phrase is stepwise and
sits in the C4–G4 region. *Approximate — the "…" is the middle of the phrase;
fill it by ear, staying in C major.*

**LPK25 · left hand — bass/chords.** The progression (cifraclub): **C – Am – G –
F**, one per bar, root on beat 1 (some tabs add an E passing bass before the F).
Voicings if you want chords: C = C-E-G, Am = A-C-E, G = G-B-D, F = F-A-C.

**LPD8 pads (live over the loop).** Four-on-the-floor: **pad 1** kick on every
beat; **pad 5** clap on 2 and 4; **pad 3** hat on 8ths. Transport: **pad 6**
rec/stop, **pad 7** overdub, **pad 8** mute all.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 138 --click --lead-voice ep --pad-record
```

> **Lead voice:** `ep` — the warm keys of the dance-ballad. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4**, **`K`**. First `SPACE` = downbeat. Bar ≈ 1.74 s.

**Mic note:** if you'll sing, turn monitoring on (**`N`**) so you hear yourself —
expect the ~37 ms round-trip slap, or sing without it. Check the mic first:
`./looper --show-capture`, and if it's silent, `amixer -c 0 sset Capture 24,24
unmute` + `pactl set-source-mute @DEFAULT_SOURCE@ 0`.

## 2 · Key

Cycle **`P`** until the triads fit. The vocal melody defines the key — if you
know the song, sing its first note and play it back on the LPK25; that's the root.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | keyboard harmony | LPK25, printed |
| 2 | bass | LPK25 left hand, recorded |
| 3 | groove | DRUMS editor |
| 4 | vocal melody | **mic**, printed or live |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. Euro-trance four-on-the-floor:

```
kick    K  ·  ·  ·  |  K  ·  ·  ·  |  K  ·  ·  ·  |  K  ·  ·  ·
clap    ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
hat     h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·
```

## 5 · Bass

**`2` `SPACE`** → sustained root per bar, low and firm. The vocal owns the
middle; the bass stays a pedal.

## 6 · Chords

**`TAB`** → CHORDS, key set. Place the implied progression one chord per bar —
Eurodance vocal hooks usually ride a simple i–VI–III–VII or I–V–vi–IV loop.
Verify against the vocal by ear.

## 7 · Hook — LPK25 + mic

Two layers, in order:

1. **Keyboard harmony:** **`1` `SPACE`** → play the chord figure or riff →
   **`SPACE`**. This is the bed.
2. **Vocal melody:** either
   - **Print it:** **`4` `SPACE`** → sing the melody into the mic → **`SPACE`**.
     The mic records through the same additive, hard-limited path.
   - **Play it live:** leave track 4 empty and sing/play the melody every pass —
     the more Cyran move, the hook as performance.

If you'd rather not sing, play the vocal melody on the LPK25's right hand over
the printed harmony — note-for-note transfer.

## 8 · Pad work — LPD8

- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = drop.
- Fills: pad 5 (clap) on the backbeat, pad 4 (open hat) into the drop.
- `--pad-record` for written fills.

## 9 · Arrange & perform

- Build: harmony → +groove → +bass → +vocal. The vocal is the climax — add it
  last.
- **`A`** drop: silence, one bar of groove alone (mute the vocal track), **`A`**
  back in with the vocal — the "chorus hits" moment.
- Mute/unmute the vocal track (`4` `M`) for verse/chorus sections — it re-enters
  in time.

## 10 · Medley transition → 1:52 Yeah!

**`X`** → **`T` ×4** at ≈105 → **`K`**. Big tempo drop (138 → 105) and style flip
to crunk. Tap fresh.

## 11 · Capture & tips

- **`E`** per track → `takes/`.
- **This song's tip:** the built-in mic has a ~245 Hz rumble — get your mouth
  closer or louder; EQ won't fix it. If the vocal track sounds muddy, it's the
  rumble, not the looper.
- Monitoring slap (~37 ms) is audible with `N` on. If it bothers you, sing
  without monitoring — the loop is captured digitally and repeats bit-exactly
  regardless.
