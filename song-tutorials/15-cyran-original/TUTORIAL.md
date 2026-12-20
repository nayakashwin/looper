# 15 — Cyran's Original ("Piano guy's new song")

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **2:28**
> **Demo:** [cyran-original-demo.mp4](cyran-original-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** whatever you want · **BPM:** your pick · **Key:** your pick ·
> **Feel:** your pick

The one entry in the set that isn't a cover — at 2:28 Cyran plays a piece of his
own ("the new song he's writing," as the comments noted). There's no tracklist
entry to match, no riff to reverse-engineer. So this tutorial is different: it's
a **composition workflow** — how to write, build, and perform your own original
in the Cyran slot, using the looper's editors as your composition tools.

This is the most valuable tutorial in the collection, because it's the one skill
that doesn't transfer from any other song: **making something new.**

## What to play — LPK25 & LPD8

There's no transcription here — this is your song. But a blank LPK25 is
intimidating, so here's a concrete starting point you can perform as-is or
mutate:

> **Keys to press:** [picture of this song's keys](../keys/15-cyran-original.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/15-cyran-original.txt](../keys/15-cyran-original.txt)

**LPK25 · right hand — a starting riff (A minor).** Six notes, two bars:

```
A4  C5  B4  A4  E4  A4   |  (repeat, varying the last note each pass)
```

Stepwise motion with one leap (A→C, then the fall back to A) — it sounds
"written" because it resolves. Change the last note of each pass (D4, E4, G4)
and you have a question-and-answer melody.

**LPK25 · left hand — bass.** **A** root, one per bar, or the classic pop loop
**A – F – C – G** (i–VI–III–VII in A minor — the shortcut that works in almost
any key).

**LPD8 pads.** Whatever groove the song wants — start with **pad 1** kick on 1
and 3, **pad 2** snare on 2 and 4, **pad 3** hat on 8ths, then replace them once
the riff exists. The riff leads; the pads follow.

## 1 · Setup

Pick your tempo and key *first* — an original has no external reference, so you
are the reference:

```sh
cd ~/looper/laptop-looper
./looper --bpm 120 --click --lead-voice piano --pad-record
```

> **Lead voice:** `piano` to start — or `saw` if the song turns electronic. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

(120 is a neutral starting point. Change it to the tempo your idea wants.)
First `SPACE` = downbeat.

## 2 · Choose the key deliberately

**`TAB`** → CHORDS → **`P`** to cycle the key root. Unlike the covers (where the
key is fixed by the song), here you choose:

- **Major** (C, G, D…) for bright, uplifting ideas.
- **Minor** (Am, Em, Dm…) for dark, moody ideas.
- Try 2–3 keys against your humming melody until one "fits" — the key you hear
  in your head is the key.

## 3 · Write the chord loop (CHORDS editor)

**`TAB`** → CHORDS. The diatonic map (`1`–`7` = I ii iii IV V vi vii°, `8` `9` =
I7 ii7) is your palette. Some proven starting points:

- **I – V – vi – IV** (`1` `5` `6` `4`) — the pop loop behind half the radio.
- **vi – IV – I – V** (`6` `4` `1` `5`) — the moody pop loop.
- **i – VI – III – VII** (in minor: `1` `6` `3` `7`) — the epic/trance loop.
- **I – iv – VI – V** (`1` `4` `6` `5`) — the cinematic loop.

Place one chord per bar (cursor to the downbeat, press the degree). Chords hold
until the next — no blips. `SPACE` auditions a step before you commit.

## 4 · Write the bass (BASS editor or hands)

**`TAB` ×2** → BASS. The keys `a w s e d f t g y h u j` are one chromatic octave
(C–B) relative to the key root. Options:

- **Roots:** one note per bar on the downbeat (the chord's root).
- **Walking:** one note per beat, stepwise motion.
- **Octave pump:** root on 1 and 3, fifth on 2 and 4.

Or record it by hand: **`2` `SPACE`** → play → **`SPACE`**. The recorded way is
more human; the editor way is machine-tight.

## 5 · Write the beat (DRUMS editor)

**`TAB` ×3** → DRUMS. `k` kick · `s` snare · `h` hat · `o` open hat · `c` clap.
Pick a groove family and place it on the 16-step grid:

- **Four-on-the-floor:** kick every beat, clap on 2/4, hats on 8ths.
- **Boom-bap:** kick on 1 + "and" of 3, snare on 2/4, hats on 8ths.
- **Trap:** snare on 3, hats on 16ths with rolls.
- **Nothing:** an original can be beatless. Let the chords breathe.

## 6 · Write the melody (the actual "new song")

The melody is the piece. Two ways:

- **Print it:** **`4` `SPACE`** → play the melody on the LPK25 → **`SPACE`**.
  Now it loops while you refine everything else.
- **Live:** leave a track empty and play the melody every pass — the composition
  as performance.

If the melody fights the chords, change the chords (step 3), not the melody. The
melody is the song; the chords are its floor.

## 7 · Arrange it (the editors are your band)

An original lives or dies on arrangement. Use the mutes as your arranger:

- Verse: chords + bass, no beat.
- Chorus: + beat + melody.
- Bridge: **`A`** (silence) → one layer alone → **`A`** back in.
- Build by accumulation: add one instrument every 4 bars.

## 8 · Pad work — LPD8

- Pad 6 = rec/stop, pad 7 = overdub, pad 8 = drop.
- Pads 1–5 for live fills over your groove — an original benefits from *human*
  percussion on top of the programmed groove.
- `--pad-record` if you want the fills written in.

## 9 · Medley transition → 2:47 Tarantella Napoletana

**`X`** → **`T` ×4** at ≈140–160 → **`K`**. Your original ends; the folk
finale begins. (Or end the set on your original — it's your set.)

## 10 · Capture & tips

- **`E`** per track → `takes/` — an original is worth keeping. Export every layer.
- **This song's tip:** the hardest part of an original is finishing it. The
  looper's grid is your discipline: set the tempo, write 4 bars of chords, 4 bars
  of bass, 4 bars of melody, and you have a song in 20 minutes. Loop it, mute it,
  arrange it — but *write it first*.
- If you stall, steal from the covers: every song in this set is a chord loop +
  a melody + a beat. Yours can be too.
