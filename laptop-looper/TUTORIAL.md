# Making a song like Cyran

A step-by-step tutorial for this looper with the Akai **LPK25** keyboard and
**LPD8** pad controller.

Cyran (@CyranMakesMusic) builds his videos around one move: take a riff or hook
everyone knows, play it by ear, layer it live — melody in the right hand,
chords and bass underneath, beat on top — and make it a *performance*, not a
studio take. His store videos work because the loop is instantly recognizable
and the layers stack in real time in front of you.

This rig does exactly that shape of music:

| What Cyran does | What this rig does |
|---|---|
| Plays a hit riff by ear | LPK25 — the same riff, played live or printed into a loop |
| Left hand bass + chords | LPK25 two-handed, or the BASS / CHORDS editors |
| A beat to hang it on | LPD8 pads (live fills — or recorded with `--pad-record`) + DRUMS editor (looping groove) |
| Layers stack as he plays | Tracks 1–9, each with its own record/overdub cycle |
| Drops and builds for effect | Mute a track, or <kbd>A</kbd> to silence the whole mix and recall it |
| Stays in time with the groove | The bar grid — every take snaps to the same lattice |

The tutorial walks through one full song build, then the performance layer on
top of it. Everything below uses the real keymap — press <kbd>?</kbd> in the
app any time to see it.

---

## 0. Setup (once per session)

1. **Plug both controllers in — each on its own USB port.** Sharing a hub port
   is how one of them silently drops off the bus. If a device vanishes mid-
   session, this is the first suspect.
2. Run:

   ```sh
   ./looper
   ```

3. Check the status line. You want to see **`midi key+pad`** in green.
   - `midi key` only → the LPD8 isn't enumerated (replug it, try another port)
   - `midi pad` only → the LPK25 dropped (same fix)
   - `no midi` → run `./looper --list-midi` to see what the kernel actually
     sees; port names are matched by substring (`lpk25` / `lpd8`)
4. **Headphones on.** The mic is live and the speakers are close by — without
   headphones the loop feeds back. (Monitoring the *mic* in your cans is a
   separate switch, <kbd>N</kbd>, off by default — see §7.)

That's it. No flags needed; the defaults (4 tracks, grid on, 90 BPM) are fine
to start with.

---

## 1. The mental model — five things, then you know the whole app

**1. The one-button cycle.** <kbd>SPACE</kbd> is record, stop, overdub, and
play, depending on what the selected track is doing:

```
IDLE ──SPACE──▶ REC ──SPACE──▶ PLAY ──SPACE──▶ OVERDUB ──SPACE──▶ PLAY
 ▲                                                        │
 └──────────────── S stops, C clears ◀────────────────────┘
```

You will never need to look at the screen to know what a track is doing —
the row says `REC`, `PLAY` or `OVERDUB` in plain text.

**2. The grid.** The first time you press <kbd>SPACE</kbd>, that moment
becomes the downbeat. Every later take is rounded to a whole number of bars
and waits for its bar line before it enters (`enters in 0.6s` on a track row
is that wait). This is why a bassline recorded three minutes after the drums
still lands together. Leave <kbd>K</kbd> (click) on while you build and you
will feel the lattice even when you stop looking.

**3. Tracks.** <kbd>1</kbd>–<kbd>9</kbd> pick which track <kbd>SPACE</kbd>
controls (default 4 tracks, `--tracks N` for more). Each track records or
plays independently, so track 1 can be looping a riff while track 2 takes a
vocal overdub.

**4. Overdubs are additive.** Recording over a playing track *stacks* on top
of it, hard-limited so stacking can't turn to mush. This is the layering
move: one track can hold a whole song's worth of passes.

**5. Mute is recall, not delete.** <kbd>M</kbd> mutes the selected track —
it keeps running underneath, so it comes back *in time*. <kbd>A</kbd> silences
everything and remembers what was already out; pressing it again restores the
mix exactly. That pair is your arrangement section (§5).

---

## 2. Pre-flight — before you press record

Do these five things for every song. Two minutes here saves twenty minutes of
fighting the grid.

1. **Pick the hook.** The riff or melody everyone knows — most hit songs live
   on a 2–4 bar loop. Hum it. If you can't hum it, it's too complicated to
   loop.
2. **Find the tempo.** Play the song, tap <kbd>T</kbd> four times in time with
   it. Or start the app at a known tempo: `./looper --bpm 120 --click`.
   **Set tempo before you build** — <kbd>T</kbd> changes the bar length for
   takes recorded *after* it; loops you already have keep their length.
3. **Find the key.** Most pop lives in a handful of keys. In any editor,
   <kbd>P</kbd> cycles the key root (C, C♯, D …); try them against the song
   until the diatonic chords under <kbd>1</kbd>–<kbd>7</kbd> match what you
   hear. Or just match the hook's first note by ear on the LPK25.
4. **Click on** (<kbd>K</kbd>) while building. Turn it off for the performance
   if you want, but build with it.
5. **Decide your track map.** Write it on paper if you like. The standard
   Cyran-shaped map:

   | Track | Layer | Source |
   |---|---|---|
   | 1 | beat groove | DRUMS editor (loops on its own) |
   | 2 | bass | LPK25 left hand, recorded |
   | 3 | chords | LPK25 or CHORDS editor |
   | 4 | the hook | LPK25 right hand, recorded or live |
   | 5+ | vocals / extras | mic |

---

## 3. Build the backing

There are two ways to get a backing under the hook: **program it** (editors —
fast, machine-tight) or **play it** (record each layer — the Cyran way, human
and alive). You can mix both.

### 3a. The beat — DRUMS editor

The LPD8 pads fire drums **live only by default** — they are your performance
instrument (§5), not a way to print a groove. (Start the looper with
`--pad-record` if you want pad hits written into a take too — see §5.) A groove
that loops comes from the editor — and with the editor open, the **LPD8 pads
write it for you**: pads 1–5 toggle kick/snare/hat/open/clap at the cursor, so
you can tap a groove in on the pads instead of the computer keys:

1. <kbd>TAB</kbd> three times → **DRUMS** (or shift-<kbd>TAB</kbd> back to it).
2. Arrow keys move the cursor: left/right a 16th step, up/down a beat. The
   grid is one bar of 16 steps, `|` between beats.
3. Write the kit under the cursor — each keypress toggles that voice on the
   step and moves one step forward, so a run of keys is a run of notes:
   <kbd>k</kbd> kick · <kbd>s</kbd> snare · <kbd>h</kbd> closed hat ·
   <kbd>o</kbd> open hat · <kbd>c</kbd> clap. Voices are toggles: to remove
   one, step back to it (left arrow) and press the key again; <kbd>Z</kbd>
   clears the whole step. **Or hit the matching LPD8 pad** — pad 1 = kick,
   2 = snare, 3 = hat, 4 = open hat, 5 = clap — same toggle, same step-forward.
4. <kbd>SPACE</kbd> in the editor *auditions* the cursor step — hear it before
   you commit.

A starting groove for most pop (the one under half the radio):

```
kick    K  ·  ·  ·  |  ·  ·  K  ·  |  K  ·  ·  ·  |  ·  ·  ·  ·
snare   ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
hat     h  h  h  h  |  h  h  h  h  |  h  h  h  h  |  h  h  h  h
```

(kick on 1 and the "and" of 2, snare on 2 and 4, hats on every 8th.) The
pattern loops from the bar grid the moment you write it, sharing one origin
with everything else — if you program drums *before* recording loops, the
first drum note pins the grid and nothing shifts later.

### 3b. Bass — LPK25, recorded (or BASS editor)

**The recorded way:**

1. Select track 2 (<kbd>2</kbd>).
2. <kbd>SPACE</kbd> → it says `REC`. The clock is running; the click is your
   guide.
3. Play the bass line with your left hand — root notes of the progression,
   low on the LPK25. Velocity matters: hit harder, hear louder, both live and
   in the recording.
4. <kbd>SPACE</kbd> → `PLAY`. It loops, snapped to whole bars.

**The programmed way:** <kbd>TAB</kbd> twice → **BASS**. The keys
`a w s e d f t g y h u j` are one chromatic octave, C to B, relative to the
key root (<kbd>P</kbd>). Notes ring until the next note — press one per beat
for a walking bass, or hold roots for a pad-style bottom end. **Or play it on
the LPK25:** with the BASS editor open, a key writes the note you play at the
cursor (matched to the editor's chromatic octave by pitch class) and steps
forward — a run of keys is a run of steps, in the bass's own timbre.

### 3c. Chords — CHORDS editor (or LPK25)

The CHORDS editor is the fastest way to get a progression under a hook:

1. <kbd>TAB</kbd> → **CHORDS**. Set the key with <kbd>P</kbd> until it matches
   the song (§2.3).
2. <kbd>1</kbd>–<kbd>7</kbd> are the diatonic triads — I ii iii IV V vi vii° —
   <kbd>8</kbd>/<kbd>9</kbd> add sevenths (I7, ii7). In the key of C, <kbd>1</kbd>
   is C major and <kbd>5</kbd> is G major; change the key and the same keys
   follow you.
3. Place chords on the beats: most pop changes one chord per bar or per two
   beats. The classic four-chord loop everyone knows is **I – V – vi – IV**
   (<kbd>1</kbd> <kbd>5</kbd> <kbd>6</kbd> <kbd>4</kbd>), one per bar.

Chords hold until the next chord — no blips. **Or play the progression on the
LPK25:** with the CHORDS editor open, a key writes the diatonic chord whose
*root* you played — play a C and get the I chord, an F and get the IV — matched
to the current key, at the cursor, one step per key. A note outside the key
falls to the nearest degree, so you can't miss. Or record them by hand from the
LPK25 into track 3 exactly like the bass (§3b), two hands if you can.

---

## 4. The hook — the Cyran part

This is the layer the whole thing is built around, and you have two options:

**Print it** (record the riff into a track, like §3b): play the hook on the
LPK25 right hand while the track records, <kbd>SPACE</kbd> twice, and now the
hook loops forever while you do anything else. This is the right move when the
riff is fiddly or you want to sing over it.

**Play it live** (don't record): leave a track empty and just play the hook
every time it should appear. This is the more Cyran move — the hook is a
*performance*, and playing it fresh each pass is what makes it feel alive.
The backing (beat, bass, chords) carries the time; your right hand carries
the song.

Either way:

- **Two hands is the whole instrument.** Left hand = bass or chords, right
  hand = hook. That's the store-piano arrangement Cyran plays, and the LPK25
  is sized for it.
- **Velocity is expression.** The lead voice is velocity-scaled — lean into
  the downbeats of the hook, play the passing notes softer.
- **Release cleanly.** Notes ring until you lift the key; lifting early is
  how you get stabs instead of sustained chords.
- If the lead is drowning the rest, `--lead 0.7` (or lower) sets its level —
  applied identically to what you hear and what gets recorded.
- **Match the timbre to the record.** <kbd>V</kbd> cycles the lead voice —
  `piano` for ballads and R&B, `saw` for 80s synth-pop (the Axel F / Take On Me /
  Blinding Lights sound), `ep` for electric piano, `organ` for organ hooks,
  `square` for retro. What you hear is what gets recorded, so pick the voice
  *before* you lay down the hook.

---

## 5. Arrange like a performance

A loop station is only interesting if the song *moves*. Three tools:

**Section mutes.** Verse = bass + hats. Chorus = everything. Mute the layers
that drop out with <kbd>M</kbd> (select the track first). Muted tracks keep
running, so when you unmute, they re-enter *in time* — no re-syncing, no
counting.

**The drop.** <kbd>A</kbd> (or LPD8 pad 8) silences the whole mix and
remembers what was out. Press it again and everything comes back exactly as
it was. This is your breakdown-into-drop: silence the mix for a bar, build
tension with a pad fill or a single chord, then <kbd>A</kbd> back in on the
downbeat and the full arrangement lands together. The status line shows
`MIX SILENCED` while it's engaged, so you can't forget.

**Live pads over the loop.** The LPD8 is your performance percussion:

| Pad | What it does |
|---|---|
| 1–5 | kick / snare / closed hat / open hat / clap — one-shots, live by default |
| 6 | rec / stop — the same button as <kbd>SPACE</kbd> |
| 7 | overdub in / out — the same as <kbd>R</kbd> |
| 8 | mute everything — the same as <kbd>A</kbd>, recall included |

Fills go *over* the looping groove: a hat pattern in the bar before the
chorus, a kick build into the drop, an open hat on the last beat of a section.
Because pads fire off the clock and the groove is grid-locked, your fills land
where you aim them.

(With the **DRUMS editor** open the pads change role: pads 1–5 toggle the kit
voices at the cursor instead of firing one-shots, so you can tap a groove in on
the pads — §3a. Pads 6–8 stay transport everywhere.)

**Recording the pads instead.** By default pads 1–5 are monitor-only — heard
instantly, never written. If you want them to *record* — layer a pad-driven
percussion part into a track the same way the LPK25 records — start the looper
with:

```sh
./looper --pad-record
```

Now a pad hit while a track is in `REC`/`OVERDUB` lands in that track's buffer
(additive and hard-limited, like every other overdub), and the status line
shows `midi key+pad+rec` so you always know which mode you're in. `--inst`
scales what you hear and what gets recorded identically. Transport pads 6–8
are unaffected — they're buttons, not notes.

**Dynamics by accumulation.** Start the song sparse (hook + hats), add a
layer every few bars (kick, bass, chords, clap), and the arrangement builds
itself — each <kbd>SPACE</kbd> overdub is one more instrument walking in.
That's the store-rave effect: the song grows in front of the room.

---

## 6. A worked example — a two-minute Cyran-shaped build

Song in the key of C, 100 BPM, four-chord loop I–V–vi–IV.

| Time | What happens | Keys |
|---|---|---|
| 0:00 | Tap tempo, click on | <kbd>T</kbd>×4, <kbd>K</kbd> |
| 0:10 | Program the bar groove (§3a) | TAB×3, arrows, k/s/h |
| 0:30 | Record bass: roots C–G–A–F, one per bar, track 2 | <kbd>2</kbd> <kbd>SPACE</kbd> play <kbd>SPACE</kbd> |
| 0:50 | Record chords: one per bar, track 3 (or CHORDS editor) | <kbd>3</kbd> <kbd>SPACE</kbd> play <kbd>SPACE</kbd> |
| 1:00 | Record the hook into track 4 — print it | <kbd>4</kbd> <kbd>SPACE</kbd> play <kbd>SPACE</kbd> |
| 1:10 | Verse: mute chords, keep bass + hook | <kbd>3</kbd> <kbd>M</kbd> |
| 1:25 | Chorus: unmute, pad 8 drop-in on the downbeat | <kbd>3</kbd> <kbd>M</kbd>, pad 8 ×2 |
| 1:40 | Bridge: <kbd>A</kbd> silence, hat fill on pads 3–4, <kbd>A</kbd> back in | pads |
| 1:50 | Outro: mute layers one by one, last bar = hook alone | <kbd>M</kbd> per track |
| 2:00 | Export what you want to keep | <kbd>E</kbd> per track → `takes/` |

Notice what never happened: nobody counted bars, nobody re-synced a take,
nobody worried whether the bass recorded at 0:30 still lines up with the
drums at 1:50. The grid did that once, at the first <kbd>SPACE</kbd>, and
everything since has been placed against it.

---

## 7. Capturing it

- **<kbd>E</kbd>** exports the selected track to a WAV in `takes/` — one file
  per layer, which is what you want if you're mixing later.
- The looper doesn't record the master mix itself. To capture the full
  performance (the way Cyran films one), record the output stream alongside —
  e.g. OBS with desktop audio, or `pw-record`/`ffmpeg` on your PipeWire
  monitor — while you play.
- **Monitoring (<kbd>N</kbd>)** puts the *mic* in your headphones so you can
  hear yourself sing. It's off by default because the round trip is ~37 ms —
  audible as a slap. The LPK25 lead is always audible; it doesn't go through
  the mic path.
- Levels: <kbd>[</kbd>/<kbd>]</kbd> input gain, <kbd>,</kbd>/<kbd>.</kbd>
  output. If the mic records nothing at all, two independent mutes can be in
  the way — `amixer -c 0 sset Capture 24,24 unmute` and
  `pactl set-source-mute @DEFAULT_SOURCE@ 0` (the README's audio-path section
  has the full story, including why capture level 24 is the right setting).

---

## 8. Troubleshooting

| Symptom | Fix |
|---|---|
| Status line shows `midi key` or `midi pad`, not `key+pad` | The other device dropped off USB — replug it, **own port, not a shared hub port**; `./looper --list-midi` to confirm |
| A pad does nothing / reports `pad note N unmapped` | That LPD8 preset sends notes outside 36–43; the report tells you the note number — remap or reinit the pads |
| Loop sounds off / `off-grid` on a row | The take's length doesn't fit the current bar length — re-set tempo with <kbd>T</kbd> *before* building, or re-record the take |
| Takes drift against each other | One of them was recorded under `--no-grid`, or tempo changed mid-build (existing loops keep their old sample length) |
| Lead too quiet/loud vs mic | `--lead X` for the keyboard level; <kbd>[</kbd>/<kbd>]</kbd> for the mic |
| Mic hiss or mud | The built-in mic has a ~245 Hz rumble — get the source closer or louder; check capture level with `./looper --show-capture` |
| Audio crackles / xruns climbing | Keep blocksize 128 (the default); close other audio-heavy apps; `--raw-hw` for exclusive access if PipeWire is busy |
| Can't hear yourself sing | <kbd>N</kbd> turns monitoring on — expect the 37 ms slap, or sing without it |
| Pads are heard but never recorded | They're live-only by default — start with `--pad-record`; the status line then shows `key+pad+rec` |
| App won't start from a script/pipe | It needs a real terminal — run `./looper` in a tty |

---

## Watch — the beginner-to-pro video path

There's no video for this exact looper (it's the software in this folder), but
live looping is a well-taught skill and every idea here maps one-to-one onto
it: record/play/overdub, the grid, layering, arrangement, and Cyran's signature
move — playing by ear. Only the gear differs. Watch in this order; each stage
lists the section of this tutorial it feeds:

**Stage 0 — what a looper even is** *(→ §1 mental model)*

- [Boss RC-505 Loop Station Basic Looper Lesson](https://www.youtube.com/watch?v=uJeNnw1Bz74) — Full Compass. The cleanest "make your first loop" intro there is.
- [The Magic of Guitar Looping](https://www.youtube.com/watch?v=rg6JOG1yNQ4) — Paul Davids. The *why*; the feel of layers stacking.

**Stage 1 — your actual gear** *(→ §0 setup)*

- [Akai Pro LPD8: Overview](https://www.youtube.com/watch?v=kVJkLkLbdsY) — Akai Professional. Official pad walkthrough.
- [Akai Pro LPK25: Overview](https://www.youtube.com/watch?v=_Q2UKyVYp4M) — Akai Professional. Official keyboard walkthrough.
- [Akai LPD8 tutorial: Basic Pad Layout and Basic Beats](https://www.youtube.com/watch?v=0ZUFcXBrnkI) — Lockdown Countdown. Actually plays beats on your pads.

**Stage 2 — timing and the grid** *(→ §1.2, §2 — the hard part)*

- [3 Exercises to Master Loop Timing](https://www.youtube.com/watch?v=k6S_Kup6Ofc) — Jon Michael Swift.
- [BOSS RC500 verse-chorus loops: SYNC to the RHYTHM](https://www.youtube.com/watch?v=S-pqgi_PvXs) — JeeWee Donkers.

**Stage 3 — building a whole song** *(→ §5, §6)*

- [Looping songs with 2 or more sections](https://www.youtube.com/watch?v=xHGrMIk1NpI) — David Shanhun. Verse/chorus via sections — exactly the mute/recall idea.
- [BOSS RC-500 Chorus / Verse Breakdown](https://www.youtube.com/watch?v=sBovcjfWgQ4) — The Loop Academy.
- [Looping in Practice: 5 Songs to Get Started](https://www.youtube.com/watch?v=pmNLiaN6PBA) — Rick Sanders Music.
- [3 Simple Songs to Master Your Looper Pedal](https://www.youtube.com/watch?v=oFmD71qW_Mo) — Barry Clevenger.

**Stage 4 — performance and pro polish** *(→ §5, §7)*

- [Boss RC-505 Loop Station Tips and Tricks](https://www.youtube.com/watch?v=8CDfdAIDOBw) — Reinhardt Buhr. The deep dive.
- [5 Live Looping Mistakes That Are Ruining Your Show](https://www.youtube.com/watch?v=4KRnLcfLRR4) — Emily McVicker.
- [3 sneaky looper pedal tips to IMPROVE YOUR LOOPING SHOWS](https://www.youtube.com/watch?v=9Przvkt6Lrw) — David Shanhun.
- [How Fred Again does live looping](https://www.youtube.com/watch?v=FKcpjAjcX-Q) — Oliver Gearing. Pro analysis.

**The Cyran signature — playing by ear** *(→ §2.3, §4)*

- [Play Any Song By Ear in 3 Simple Steps](https://www.youtube.com/watch?v=bKFRBmG0aTQ) — Pianote.
- [How to Play By Ear INSTANTLY](https://www.youtube.com/watch?v=3sXrWz763J8) — Piano With Corey.
- [Strangers Request Any Song, I Play It by Ear](https://www.youtube.com/watch?v=dKKIS6g40c8) — FrankTedesco. This is *literally* the Cyran format.

One caveat worth repeating: the pads are **live-only by default** here, so
videos that show "record a drum groove into a track" won't transfer 1:1 — for
a looping groove use the DRUMS editor (§3a), or start the looper with
`--pad-record` (§5) to make the pads recordable. Everything else — the cycle,
the grid, layering, arrangement, by-ear — carries over directly.

---

## Quick reference card

```
SPACE  record → play → overdub → play      1-9  pick track
R      overdub in/out        S  stop        M  mute track
A      mute all (recall)     U  unmute all  C  clear track
X      clear all             E  export      N  mic monitor
K      click                 T  tap tempo   B  beat view
V      lead voice (piano/saw/square/ep/organ)
[ ]    input gain            , .  output    Q  quit
TAB    LOOP/CHORDS/BASS/DRUMS editors      ?  help

CHORDS  1-7 triads (I ii iii IV V vi vii°)  8-9 sevenths   P key
BASS    a w s e d f t g y h u j  = C..B
DRUMS   k kick  s snare  h hat  o open hat  c clap
editors: arrows move, Z clear step, X clear instrument, SPACE audition
         with an editor open the controller plays it (see LPD8/LPK25 below)

LPD8    LOOP mode: 1-5 kick/snare/hat/open/clap (live; --pad-record to record)
        DRUMS editor: 1-5 toggle the kit at the cursor (fill the pattern, or
        record into a REC/OVERDUB take)
        6 rec/stop   7 overdub   8 mute-all  (transport everywhere)
LPK25   LOOP mode: live lead voice, velocity-sensitive, records into REC/OVERDUB;
        V cycles its timbre (piano/saw/square/ep/organ) or --lead-voice at launch
        CHORDS/BASS editor: keys fill the editor at the cursor (chord root you
        play = that degree's chord), in the instrument's timbre — or record into
        a REC/OVERDUB take instead
```

The whole method in one sentence: **set the tempo, print or play the hook,
stack bass and chords under it on the grid, then arrange with mutes and pads
until it moves.**