# Song Tutorials — Cyran's "Every Hit Song on Piano" set

One folder per song from **[Best Reactions] Cyran Playing Every Hit Song on Piano**
(https://www.youtube.com/watch?v=fMXcIWf1eG4). Each `TUTORIAL.md` is a complete,
self-contained build for that song on the **laptop looper** (`~/looper/laptop-looper`)
with the **Akai LPK25** keyboard and **LPD8** pad controller.

## What to play — in every tutorial

Each `TUTORIAL.md` opens with a **"What to play — LPK25 & LPD8"** section: the
actual notes for both controllers — right-hand hook (with rhythm), left-hand
bass/chords, and the LPD8 pad pattern. Notation: letters = keys (`#` = black key
to the right, `b` = black key to the left; number = octave, C4 = middle C); the
LPK25 spans C3–C5, so figures above C5 are dropped an octave. Each block is
labeled **exact** (sourced transcription) or **approximate** (by ear — verify
against the record). Transcription sources include Hooktheory, piano.org,
MusicRadar, LetterNotePlayer, gtdb.org, and community tabs; for Organ Donor —
where no reliable letter transcription exists — the tutorial gives a labeled
ear skeleton instead.

## The set, in video order

| # | Folder | Time | Song | Artist | ≈ BPM |
|---|--------|------|------|--------|-------|
| 1 | [`01-in-da-club`](01-in-da-club/TUTORIAL.md) | 0:00 | In Da Club | 50 Cent | 91 |
| 2 | [`02-the-real-slim-shady`](02-the-real-slim-shady/TUTORIAL.md) | 0:10 | The Real Slim Shady | Eminem | 104 |
| 3 | [`03-still-dre`](03-still-dre/TUTORIAL.md) | 0:18 | Still D.R.E. | Dr. Dre | 93 |
| 4 | [`04-take-on-me`](04-take-on-me/TUTORIAL.md) | 0:30 | Take On Me | a-ha | 85 |
| 5 | [`05-axel-f`](05-axel-f/TUTORIAL.md) | 0:38 | Axel F | Crazy Frog *(Faltermeyer)* | 126 |
| 6 | [`06-jump`](06-jump/TUTORIAL.md) | 0:47 | Jump | Van Halen | 112 |
| 7 | [`07-sandstorm`](07-sandstorm/TUTORIAL.md) | 0:54 | Sandstorm | Darude | 136 |
| 8 | [`08-better-off-alone`](08-better-off-alone/TUTORIAL.md) | 1:02 | Better Off Alone | Alice Deejay | 140 |
| 9 | [`09-everytime-we-touch`](09-everytime-we-touch/TUTORIAL.md) | 1:23 | Every Time We Touch | Cascada | 142 |
| 10 | [`10-heaven`](10-heaven/TUTORIAL.md) | 1:37 | Heaven | DJ Sammy | 138 |
| 11 | [`11-yeah`](11-yeah/TUTORIAL.md) | 1:52 | Yeah! | Usher | 105 |
| 12 | [`12-blinding-lights`](12-blinding-lights/TUTORIAL.md) | 1:56 | Blinding Lights | The Weeknd | 171 |
| 13 | [`13-humble`](13-humble/TUTORIAL.md) | 2:06 | HUMBLE. | Kendrick Lamar | 150 |
| 14 | [`14-blue-da-ba-dee`](14-blue-da-ba-dee/TUTORIAL.md) | 2:19 | Blue (Da Ba Dee) | Eiffel 65 | 99 |
| 15 | [`15-cyran-original`](15-cyran-original/TUTORIAL.md) | 2:28 | *(Cyran's unreleased original)* | — | your pick |
| 16 | [`16-tarantella-napoletana`](16-tarantella-napoletana/TUTORIAL.md) | 2:47 | Tarantella Napoletana | traditional | 140–160 |
| 17 | [`17-the-entertainer`](17-the-entertainer/TUTORIAL.md) | 2:53 | The Entertainer | Scott Joplin | 120 |
| 18 | [`18-organ-donor`](18-organ-donor/TUTORIAL.md) | 3:03 | Organ Donor | DJ Shadow | 92 |

Tracklist source: the community song list posted in the video's comments
(@shae7210, 138 likes), cross-checked against independent comment IDs and the
video's scene cuts. BPMs are starting points — confirm each with tap tempo (`T`).
Keys marked *verify* in the tutorials: cycle `P` by ear until the diatonic chords fit.

## The rig (read once)

- **Laptop looper** — `cd ~/looper/laptop-looper && ./looper`. Terminal UI,
  keyboard hotkeys, 4 loop tracks by default, bar grid on by default, 90 BPM default.
- **LPK25** (USB MIDI keyboard, 25 keys **C3–C5**, velocity-sensitive).
  - It is the **live lead voice**: every key press plays a piano-ish tone now,
    velocity-scaled; a held key rings until you release it.
  - It **records**: while a track is in `REC`/`OVERDUB`, what you play is written
    into the loop, additive and hard-limited like the mic.
  - **The sustain pedal is ignored** by the lead voice — notes release per key.
    Stabs = lift your fingers early. Sustain = hold the keys.
- **LPD8** (USB MIDI pads, factory map, notes 36–43):

  | Pad | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
  |---|---|---|---|---|---|---|---|---|
  | What | kick | snare | closed hat | open hat | clap | **rec/stop** | **overdub** | **mute all** |

  Pads 1–5 are **live-only by default** (performance fills over the groove).
  To make them record into takes: start with `./looper --pad-record`
  (status line then shows `midi key+pad+rec`).
- **Plug both controllers in before launching** the looper, each on **its own USB
  port** (shared hub ports silently drop devices). Status line must show
  **`midi key+pad`** in green; otherwise `./looper --list-midi` and replug.
- **Headphones on.** The mic is live; speakers feed back.

## Key reference card

```
LOOP mode
SPACE  record → play → overdub → play      1-9  pick track
R      overdub in/out        S  stop       M  mute track
A      mute all (recall!)    U  unmute all C  clear track
X      clear all             E  export     N  mic monitor
K      click                 T  tap tempo  B  beat view
[ ]    input gain            , .  output   ?  help    Q  quit
TAB    LOOP→CHORDS→BASS→DRUMS editors (shift-TAB back, ESC to LOOP)

CHORDS editor   1-7 = diatonic triads I ii iii IV V vi vii°   8 9 = sevenths (I7 ii7)
                P = cycle key root (C, C♯, D …)
BASS  editor    a w s e d f t g y h u j = one chromatic octave C..B
DRUMS editor    k kick · s snare · h hat · o open hat · c clap
editors:        arrows move (←/→ a 16th, ↑/↓ a beat) · Z clear step · X clear
                instrument · M mute instrument · [ ] level · SPACE audition
```

## The medley workflow (how the video is played live)

The video is 18 quick riffs (5–20 s each). To recreate it as a live medley, each
song gets the same four-beat ritual — **clear, tap, click, print**:

1. **`X`** — clear every track (never mix tempos in one mix; existing loops keep
   their sample length when you change tempo).
2. **`T` ×4** — tap the new song's tempo.
3. **`K`** — click on. Your **first `SPACE` of the song becomes the downbeat**;
   every take snaps to that lattice.
4. **`1` `SPACE`** — play the hook, **`SPACE`** — it loops.
5. Optional layers: bass on track 2, chords on track 3, beat in the DRUMS editor.
6. Play the hook **live over the loop** for the performance feel, then `X` and
   repeat for the next song.

For the full layered build of a single song (the "Cyran way"), each tutorial has
a **Full build** section; the master walkthrough lives in
[`../laptop-looper/TUTORIAL.md`](../laptop-looper/TUTORIAL.md).

## Audio gotchas (shared by all songs)

- Mic records nothing? Two independent mutes: `amixer -c 0 sset Capture 24,24
  unmute` and `pactl set-source-mute @DEFAULT_SOURCE@ 0`. Capture level drifts —
  check with `./looper --show-capture`, fix with `./looper --set-capture 24`.
- Built-in mic has a ~245 Hz rumble — get the source closer/louder; EQ won't fix it.
- Keep blocksize 128 (default). `--raw-hw` only if PipeWire is busy.
- `E` exports a track to WAV in `takes/`. The looper does not record the master
  mix — run OBS or `pw-record` on the PipeWire monitor alongside to capture the
  full performance.
