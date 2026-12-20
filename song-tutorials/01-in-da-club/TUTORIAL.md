# 1 — In Da Club — 50 Cent

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **0:00**
> **Demo:** [in-da-club-demo.mp4](in-da-club-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** hip-hop / boom-bap · **≈ BPM:** 91 · **Key:** minor — commonly
> transcribed as F♯ minor (*verify: cycle `P` until the stabs fit by ear*) · **Feel:** 4/4

The video opens on this one for a reason: it's the most "one riff says everything"
hook in the set. Two dark synth stabs and a beat. On the LPK25 it's a low, sparse
figure — perfect as the first loop of the medley because it sets a calm tempo
(≈91) before the set speeds up.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5. Blocks are
> labeled **exact** (sourced) or **approximate** (by ear — verify against the record).

> **Keys to press:** [picture of this song's keys](../keys/01-in-da-club.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/01-in-da-club.txt](../keys/01-in-da-club.txt)

**LPK25 · right hand — the hook.** The whole song is one syncopated two-note riff
(8notes): two notes a minor third apart, both landing off the beat — the first
note of each pair on the "and" of the beat:

```
C#4  E4   C#4  E4   C#4  E4   C#4  E4   …
     ^and       ^and       ^and       ^and
```

*Approximate — rhythm exact (8notes), pitches by ear. The strings play the figure
higher, the synth lower; if C#–E doesn't sit, slide the pair until it does.*

**LPK25 · left hand — bass.** Root on beat 1, one per bar. The song's loop
(Hooktheory, **exact**): pickup B → **C#m – C#m/E – D#m7♭5 – F#m**. Simplest
faithful bass: **C# – C# – D# – F#**, low and firm.

**LPD8 pads (live over the loop).** The Dre beat (per the drum breakdown): no kick
on beat 1 — **pad 1** kick on the "and" of 1 and the "a" of 2 (just beat 3 if
that's too tight); **pad 2** snare on 2 and 4; **pad 3** closed hat on 8ths.
Transport: **pad 6** rec/stop, **pad 7** overdub, **pad 8** mute all.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 91 --click --lead-voice ep --pad-record
```

> **Lead voice:** `ep` — warm electric-piano stabs for the hook. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or tap it in: **`T` ×4** in time with the hook, then **`K`** if the click isn't
already on. At 91 BPM one bar ≈ 2.64 s — your first `SPACE` press becomes the
downbeat; everything snaps to it.

## 2 · Key

Cycle **`P`** in the CHORDS editor (TAB once) until the diatonic triads under
`1`–`7` match the stabs you hear. Start at F♯ minor territory and walk. The hook
is two chords alternating — find the lower root first by ear on the LPK25's left
hand, then set `P` to it.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | the stab hook | LPK25, printed (`REC` → play → `SPACE`) |
| 2 | sub-bass root | LPK25 left hand, recorded |
| 3 | beat | DRUMS editor (loops on its own) |
| 4 | vocal melody (optional) | played live, never recorded |

## 4 · Drums — DRUMS editor

**`TAB` ×3** → DRUMS. Arrows move the cursor (←/→ a 16th, ↑/↓ a beat). Press the
voice key on the step — it toggles and steps forward. **`SPACE`** auditions.

The boom-bap shape (kick on 1 and the "and" of 3, snare on 2 and 4, hats on 8ths):

```
kick    K  ·  ·  ·  |  ·  ·  ·  ·  |  ·  ·  K  ·  |  ·  ·  ·  ·
snare   ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
hat     h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·  |  h  ·  h  ·
```

Write it bar by bar: cursor to step 1, `k`; step 5, `s`; then the hats on every
other step (`h` typed 8 times walks you across the bar). `Z` clears a step if you
overshoot. The pattern loops from the grid the moment you write it — program it
**before** recording loops so the first drum note pins the grid origin.

## 5 · Bass

Recorded way: **`2` `SPACE`** → play the hook's root note low on the LPK25 (C3–E3
region) on beats 1 and 3, one sustained note per bar → **`SPACE`**. Velocity
matters — hit it firm; the recording is velocity-scaled.

Programmed way: **`TAB` ×2** → BASS, key set with `P`, place the root on step 1
of each bar (`a` = C, `w` = C♯ … relative to the key root).

## 6 · Chords

The stabs are a two-chord minor vamp. Fastest path: **`TAB`** → CHORDS, key set,
then place the two triads one per bar (e.g. `1` on bar 1, the subdominant-minor
degree on bar 2 — find which pair by ear against the hook). Chords hold until the
next one, no blips. Or skip the editor and play the stabs two-handed into track 1
with the hook (section 7).

## 7 · Hook — LPK25

The hook is **low and sparse**: two stabs, not a run.

1. **`1` `SPACE`** → track 1 says `REC`.
2. Play the stab figure with your left hand (or both hands, low octave), exactly
   as many times as it appears in one bar.
3. **`SPACE`** → it loops, snapped to whole bars.

If the stabs feel thin, overdub the vocal melody live on the same track
(**`1` `SPACE`** again → `OVERDUB` → play the melody → `SPACE`). Overdubs are
additive and hard-limited, so stacking can't turn to mush.

## 8 · Pad work — LPD8

- **Pad 6** = the `SPACE` button (rec/stop) — hands on the keyboard, thumb on the
  pad.
- **Pad 7** = overdub in/out.
- **Pad 8** = mute everything (recall included) — your drop button.
- Pads 1–5 are live fills: a snare hit on the last beat of a bar, an open hat
  (pad 4) into the next song. They're monitor-only by default; start with
  `--pad-record` if you want them written into a take.

## 9 · Arrange & perform

- **Verse feel:** beat + bass + stabs only.
- **Chorus feel:** add the melody overdub, open hats on pad 4 every bar.
- **The drop:** **`A`** silences the mix and *remembers* what was out; press again
  on the downbeat and everything returns exactly as it was. Use it to cut the
  song for a bar, then slam back in.
- Build dynamics by accumulation: stabs alone → +beat → +bass → +melody. Each
  overdub is one more instrument walking in.

## 10 · Medley transition → 0:10 The Real Slim Shady

**`X`** (clear all) → **`T` ×4** at ≈104 → **`K`** → record the new hook. Never
change tempo with loops already playing — existing loops keep their old sample
length and land `off-grid`.

## 11 · Capture & tips

- **`E`** exports the selected track to WAV in `takes/` — one file per layer.
- Full-mix capture: OBS with desktop audio, or `pw-record` on the PipeWire
  monitor, while you play.
- **This song's tip:** at 91 BPM the grid is forgiving — if your stab lands a hair
  off, the looper rounds the take to whole bars and waits for the bar line
  (`enters in 0.6s` on the track row is that wait). Don't fight it; let it snap.
- If the loop sounds muddy, the built-in mic's ~245 Hz rumble is the suspect —
  but with the LPK25 there's no mic in the path at all, so keep the mic out of it
  (`N` off) and the loop stays clean.
