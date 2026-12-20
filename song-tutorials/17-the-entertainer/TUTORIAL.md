# 17 — The Entertainer — Scott Joplin

> **Video:** [Best Reactions] Cyran Playing Every Hit Song on Piano @ **2:53**
> **Demo:** [entertainer-demo.mp4](entertainer-demo.mp4) — animated walkthrough:
> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.
> **Genre:** ragtime piano · **≈ BPM:** 120 (moderate two-step) · **Key:** C
> major (confident — it's the canonical rag) · **Feel:** 4/4, stride

The second-to-last song and the set's most "pianist" moment: Scott Joplin's
ragtime classic, the melody everyone knows from commercials and cartoons. On
the LPK25 it's a genuine two-hand rag: left hand stride (bass–chord–bass–chord),
right hand the syncopated melody. At ≈120 BPM it's moderate — slower than the
Tarantella, but denser. This is a **performance piece**: print nothing, play
everything live, or print just the left-hand stride as a safety net.

## What to play — LPK25 & LPD8

> **Reading notes:** letters = keys (`#` = black key to the right, `b` = black key
> to the left; number = octave, C4 = middle C). The LPK25 spans C3–C5.

> **Keys to press:** [picture of this song's keys](../keys/17-the-entertainer.png) — amber = right hand, blue = left hand. New to note names? Start with the [keyboard guide](../LPK25-KEYS.md).
> Terminal-only? Plain-text map: [keys/17-the-entertainer.txt](../keys/17-the-entertainer.txt)

**LPK25 · right hand — the melody (exact, piano.org).** The source writes it in
the D4–E6 range — too high for the LPK25, so play everything one to two octaves
lower:

- **Intro:** D E C A A B G D E
- **Strain A, bars 1–4:** D E C A B G | D E C A B G | D E C | G D D#
- **Strain A, bars 5–8:** E C E C E C | C D D# | E C D E B D | C D D#

(`D#` = Eb, the black key between D and E — the chromatic turn the source marks.)
*The rhythm is syncopated — melody notes land off the beat against the stride;
copy the placement from the source recording.*

**LPK25 · left hand — stride.** Bass–chord–bass–chord: beat 1 low root, beat 2
chord, beat 3 fifth, beat 4 chord (section 5). In C: bass C–G, chords C-E-G and
G-B-D.

**LPD8 pads.** None — silence is correct (section 4). If you need a pulse, a
soft **pad 3** hat on beats 1, 5, 9, 13 is the maximum.

## 1 · Setup

```sh
cd ~/looper/laptop-looper
./looper --bpm 120 --click --lead-voice piano --pad-record
```

> **Lead voice:** `piano` — it's a rag, written for piano. Press `V` to cycle voices.
>
> **LPD8 beats:** `--pad-record` is on — your pad hits are saved into the track you're recording. Pick a track (`1`–`9`), press `SPACE`, play the beat on pads 1–5, press `SPACE` to loop it.

Or **`T` ×4** at ≈120, **`K`** while building — **click off for the
performance** (ragtime breathes; a click fights the swing). First `SPACE` =
downbeat. Bar ≈ 2.0 s.

## 2 · Key

**C major.** The Entertainer is canonically in C — set the key root to C with
**`P`** in the CHORDS editor (TAB once) if you want the diatonic chords to fit.
If you play it in another key for your hands, transpose everything consistently;
the looper's editors are key-agnostic once `P` matches.

## 3 · Track plan

| Track | Layer | Source |
|---|---|---|
| 1 | (optional) left-hand stride | LPK25 left hand, printed — safety net |
| 2 | the melody | **LPK25 right hand, live — do not print** |
| — | (optional) groove | none — ragtime needs no drums |

The Entertainer is a solo piano piece. No beat, no clap layer — the stride is
the percussion. The only "loop" worth printing is the left-hand pattern, and
even that is optional.

## 4 · Drums — skip

No DRUMS editor work. If you absolutely want a pulse for a dance-floor version,
a soft hat on every beat (`h` on steps 1, 5, 9, 13) is the maximum restraint.
Otherwise: silence. The stride carries the rhythm.

## 5 · Bass — the stride (this song's engine)

The Entertainer's left hand is **stride piano**: bass note on 1 and 3, chord on
2 and 4, alternating. On the LPK25:

- **Beat 1:** low C (or the chord's root) — left hand, firm.
- **Beat 2:** the chord (e.g. C-E-G) — left hand, lighter.
- **Beat 3:** low G (or the fifth) — left hand.
- **Beat 4:** the chord again (e.g. G-B-D) — left hand.

That pattern *is* the bass line. If you print it (track 1: `SPACE` → play two
bars of stride → `SPACE`), you have a safety net under the melody; if not, your
left hand is the loop.

## 6 · Chords

The harmony is the standard rag progression — I – IV – V circles in C (C → F →
G7 → C). The CHORDS editor (`TAB`, key C via `P`) can hold them if you want a
pad bed, but ragtime chords are *percussive* — played by the left hand on beats
2 and 4, not sustained. If you use the editor, place the chords on the
downbeats and let them ring under the stride; it sounds organ-ish, not ragtime.
Recommendation: play the chords, don't print them.

## 7 · Hook — LPK25 (live, the showcase)

The melody is the "happy, syncopated" tune everyone knows:

1. **Do not print the melody.** Leave track 2 empty (or don't assign it).
2. Learn the melody in C: it's a repeating 16-bar strain, syncopated, with the
   famous descending figure. Practice it slowly — the syncopation is the hard
   part, not the notes.
3. Play it **live over the stride** (printed or hand-played), every pass.
4. If you fumble, the stride (if printed) keeps going — re-enter on the next
   downbeat. That's the safety net you printed track 1 for.

Velocity: ragtime is bouncy — accent the off-beats slightly, lean into the
downbeats. The LPK25's velocity sensitivity is your swing.

## 8 · Pad work — LPD8

- Pads 6/7/8: rec/stop, overdub, drop — but this song is mostly live, so they're
  idle.
- If you want a "finale" gesture: pad 5 (clap) on beats 2 and 4 for the last
  pass only, like an audience joining in. Optional.
- `--pad-record` is on, but a solo piano piece has no beat to print — it would
  only capture the optional clap finale above.

## 9 · Arrange & perform (the penultimate flex)

- **Build:** stride alone (one pass, to establish tempo) → +melody → play the
  whole strain twice around.
- **The drop:** if you printed the stride, **`A`** (silence) → melody alone,
  unaccompanied, for one bar (the "solo piano" moment) → **`A`** back in with
  the stride. Ragtime solo = the most authentic drop here.
- **End the set:** the Entertainer usually closes with a flourish — play the
  final chord *hard* (both hands, full velocity) and let it ring (hold the keys;
  the lead voice releases per key, so holding = sustain).

## 10 · Medley transition → 3:03 Organ Donor

**`X`** (clear the stride if you printed it) → **`T` ×4** at ≈92 → **`K`**.
Tempo drops (120 → 92) and the style flips from ragtime to trip-hop. Tap fresh.

## 11 · Capture & tips

- **`E`** — export the stride if you printed it; the melody is live, so capture
  the full mix (OBS / `pw-record`) for the performance.
- **This song's tip:** the syncopation is the difficulty. Practice the melody
  against a metronome at half tempo until the off-beats land cleanly, then push
  to 120. The stride is mechanical once the melody is solid.
- **Hand care:** after the Tarantella sprint, this is a moderate piece — let
  your wrists recover during the stride-only intro. The melody is the last hard
  run of the set; save something for Organ Donor (which is easy).