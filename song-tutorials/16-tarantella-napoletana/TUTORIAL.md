# 16 — Tarantella Napoletana (traditional)

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **2:47**
> **Demo:** [tarantella-demo.mp4](tarantella-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** Neapolitan folk / tarantism · **≈ BPM:** 140–160 (performance-
> dependent) · **Key:** diatonic — pick what fits your hands (D or G are common
> for piano/accordion versions) · **Feel:** 6/8 (played over the looper's 4/4
> grid)

The finale block begins. The Tarantella Napoletana is the fast "ta-ra-ra-ra-ra-
ra-ra" folk melody from Naples — a 6/8 dance at a reckless tempo. On the looper,
this is the song you play **live, unrecorded** — the Cyran finale move. The
melody is a run of fast 16ths/6/8 notes that's harder to play than anything
before it, which is exactly why it belongs at the end: it's a showcase, not a
loop.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/16-tarantella-napoletana.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/16-tarantella-napoletana.txt](../keys/16-tarantella-napoletana.txt)

**LPK25 · right hand — the run.** The opening phrase (8notes, approximate — the
common transcription is in A minor; roovemusic's G-major variant fits the same
shape):

```
G4  A4  B4  B4  B4  A4  G4  B4  …  G4
```

*Approximate — the "ta-ra-ra-ra-ra-ra" run is a continuous stream of 6/8 eighths;
learn the first phrase, then keep the hand moving diatonically. If you lose your
place, return to the root (A or G) and re-enter on the next downbeat.*

**LPK25 · left hand — drone.** Hold root+fifth low (A+E in A minor, D+A in D
minor) for the whole piece — the tarantella drone (section 6). Easier than a bass
line and more authentic.

**LPD8 pads.** The tarantella percussion is minimal: **pad 5** clap on the beat
(the authentic tambourine substitute), optionally **pad 3** hat on the 6/8
eighths. No kick — the run is the engine. Transport: **pad 6** rec/stop,
**pad 7** overdub, **pad 8** mute all.

## 1 · The 6/8-over-4/4 problem (read this first)

The looper's grid is **4/4 bars of 16 steps**. The tarantella is **6/8** — six
eighth-notes per bar, grouped 2+2+2 or counted "ta-ra-ra-ra-ra-ra." Two ways to
cope:

1. **Treat it as 4/4:** play the melody as fast 16ths against a 4/4 groove. The
   6/8 grouping blurs into the 16th grid. Simplest; works because the melody is
   a continuous run, not a strict dance bar.
2. **Two bars of 6/8 = one 4/4 bar:** count the melody in two halves (3+3), and
   let the looper's bar lines fall every *two* melody bars. Harder to feel; skip
   it unless you're a folk musician.

Recommendation: **option 1.** Set a fast 4/4 tempo and play the run.

## 2 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 150 --click --lead-voice piano --pad-record
```

> **Lead voice:** `piano` — the tarantella is a piano piece. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4** at whatever speed your hands can sustain (start at 140, push to
160). First `SPACE` = downbeat. **Keep `K` off for the performance** — the click
would fight the folk feel. Build with it on, perform with it off.

## 3 · Key

Pick a diatonic key that fits your hands — **D** or **G** are common for piano
versions (black-key-light for the runs, or white-key-bright). Cycle **`P`** in
the CHORDS editor to check the triads; the melody is diatonic, so any key works
as long as you can run in it. If your hands are small, G is kinder.

## 4 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | the melody | **LPK25, live — do not print** |
| 2 | drone/bass | LPK25 left hand, or DRUMS only |
| 3 | groove | DRUMS editor (optional) |

**The whole point: the melody is live.** Printing it would defeat the finale.
You print the *groove* (if any) and play the melody over it, fresh, every pass —
and if you fumble, the groove carries you.

## 5 · Drums — DRUMS editor (optional)

**`TAB` ×3** → DRUMS. A driving folk groove — accent the 6/8 feel within 4/4:

```
kick    K  ·  ·  ·  |  ·  ·  K  ·  |  K  ·  ·  ·  |  ·  ·  ·  ·
snare   ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
hat     h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·
```

Or skip drums entirely — a tarantella with a handclap feel (pad 5 live) is more
authentic than a programmed groove. Your call.

## 6 · Bass / drone

The tarantella traditionally has a **drone** (a sustained fifth, like a
bagpipe/accordion bass). On the LPK25: left hand holds the root+fifth low
(e.g. D+A in D minor) for the whole piece, or play it on beats 1 and 3. A drone
is easier than a bass line and more authentic.

## 7 · Hook — LPK25 (live, the showcase)

The melody is the "ta-ra-ra-ra-ra-ra" run:

1. **Do not press `SPACE` on track 1.** Leave it empty.
2. Learn the run in your key: it's a sequence of fast notes (16ths/6/8 eighths)
   that rises and falls — practice it slowly, evenly, then push tempo.
3. Play it **live over the groove** (or over the drone), every pass, as fast as
   your hands allow.
4. If you fumble a note, keep going — the groove doesn't stop, and neither do
   you. That's the finale.

The melody is diatonic — if you lose your place, return to the root and re-enter
on the next downbeat. The grid (if a groove is printed) keeps time for you.

## 8 · Pad work — LPD8

- **Pad 5 (clap)** — the authentic tarantella percussion. Live, on the beat,
  throughout. More real than any programmed groove.
- Pad 8 = drop (if you printed a groove, drop it for a bar of melody-alone).
- Pads 6/7 unused — nothing to record.

## 9 · Arrange & perform (the finale)

- **The drop:** **`A`** (silence the mix) → melody alone (live, unaccompanied)
  for a bar → **`A`** back in with the groove/claps. The unaccompanied bar is
  the "tarantism" moment — the dance possession.
- Push tempo: if you're building the set, start the tarantella at 140 and let
  your playing accelerate naturally to 160 — folk dances speed up.
- This is the showcase. The melody is the hardest run in the set; playing it
  clean at speed is the flex.

## 10 · Medley transition → 2:53 The Entertainer

**`X`** (clear the groove if you printed one) → **`T` ×4** at ≈120 → **`K`**.
Tempo drops (150 → 120) and the style flips from folk to ragtime. Tap fresh.

## 11 · Capture & tips

- **`E`** — export the groove/drone if you printed them; the melody is live, so
  capture the full mix (OBS / `pw-record`) if you want the performance.
- **This song's tip:** the run is the difficulty, not the looper. Practice the
  melody at half tempo until it's even, then push. The looper's grid (if a
  groove is printed) is your metronome — lean on it.
- **Hand care:** after Blinding Lights (171) and before The Entertainer (120),
  this is your last hard run. Warm up. The tarantella is a sprint; don't blow
  your wrists on it.
