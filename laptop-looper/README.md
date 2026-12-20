# Laptop Looper

A live loop station that runs on this laptop. The built-in microphone records,
and **you** decide when the take becomes a loop: press <kbd>SPACE</kbd>, play,
press <kbd>SPACE</kbd> again — what you just played is now the loop.

Several loops run independently, so a 2-second riff and a 6-second vocal can
layer on top of each other. Terminal UI, keyboard hotkeys, no GUI.

Real output from a live session (the `mic` bar and dBFS read the live input peak).
Every loop is a whole number of bars, and the fourth take is still waiting for its
bar line — that is the grid sync, [explained below](#staying-in-time):

```
 LOOPER  DevLaptop  48000 Hz  block 128  4 tracks     20.1s
────────────────────────────────────────────────────────────────────────
▶ 1  A   PLAY          2.00s  1 bar           █▂▅·
▶ 2  B   PLAY          6.00s  3 bars          ▇▃▇▃│▇▃▇▃│▇▃▇▃
▶ 3  C   PLAY          4.00s  2 bars          ▅▅▅▅│▅▅▅▅
▶ 4  D   PLAY          2.00s  enters in 0.6s
────────────────────────────────────────────────────────────────────────
 mic ░░░░░░░░░░░░  -41.8 dBFS  gain 2.00x  out 1.00x  click on  120.0 BPM  grid
 input ▃▃▃▅▃▄▃█▄▃▃▃▂▆▃▃   monitor off   xruns 0

 D: 2.00s = 1 bar, on the grid
```

The right-hand column is the [beat view](#seeing-loops-as-beats) — one glyph per
beat, `│` between bars, the playing beat inverted (it is on, by default; <kbd>B</kbd>
toggles it back to the peak meter).

## Run it

```sh
./looper
```

The wrapper creates `.venv/` on first run (needs `sounddevice` + `numpy`, and
tries to add `python-rtmidi` for the MIDI keyboard and pads — if that fails the
looper still runs, just without them). It must run in a real terminal — the
hotkeys read the keyboard raw, so it will refuse to start from a pipe or a
background job.

## Keys

| Key | What it does |
|---|---|
| <kbd>SPACE</kbd> | **the loop button** — record → stop recording → overdub → back to play |
| <kbd>1</kbd>–<kbd>9</kbd> | choose which track the button controls |
| <kbd>R</kbd> | punch an overdub in or out |
| <kbd>S</kbd> | stop (the take is kept, restart it with <kbd>SPACE</kbd>) |
| <kbd>M</kbd> | mute / unmute the track |
| <kbd>A</kbd> | mute **every** track; press again to restore the mix exactly as it was |
| <kbd>U</kbd> | unmute every track |
| <kbd>C</kbd> | clear the track |
| <kbd>X</kbd> | clear every track |
| <kbd>E</kbd> | export the track to a WAV in `takes/` |
| <kbd>N</kbd> | monitor the mic in your headphones |
| <kbd>K</kbd> | metronome on / off |
| <kbd>T</kbd> | tap tempo (tap four times) |
| <kbd>B</kbd> | beat view on / off — draw each loop as beats instead of a meter |
| <kbd>TAB</kbd> | switch LOOP → CHORDS → BASS → DRUMS editor (shift-TAB goes back) |
| <kbd>ESC</kbd> | back to LOOP mode |
| <kbd>[</kbd> <kbd>]</kbd> | input gain down / up (instrument level in an editor) |
| <kbd>,</kbd> <kbd>.</kbd> | output level down / up |
| <kbd>?</kbd> | full key list |
| <kbd>Q</kbd> | quit |

Keys are letters only — upper or lower case both work, so you don't have to
watch the shift state while playing.

### Dropping layers in and out

<kbd>M</kbd> mutes one track, <kbd>A</kbd> silences the whole mix, <kbd>U</kbd>
unmutes everything.

<kbd>A</kbd> is the one worth learning for live use: it is a **recall**, not an
unmute. It remembers which tracks were already muted when you pressed it, so
pressing it again puts the mix back exactly as it was — if B and D were out of
the mix before you silenced everything, they are still out afterwards. <kbd>U</kbd>
is the blunt version: everything comes back on.

While <kbd>A</kbd> is engaged the status line shows `MIX SILENCED`, because it is
easy to forget a whole-mix mute is on. Muting never stops a loop or touches its
audio — a muted track keeps running underneath, so it comes back **in time** with
everything else. Use <kbd>S</kbd> when you actually want a track out of the groove.

## The one-button cycle

<kbd>SPACE</kbd> walks a track through four states, which is the whole trick of
a looper station — you never have to look at the screen:

```
IDLE ──SPACE──▶ REC ──SPACE──▶ PLAY ──SPACE──▶ OVERDUB ──SPACE──▶ PLAY
 ▲                                                        │
 └──────────────── S stops, C clears ◀────────────────────┘
```

While a track is in `REC` or `OVERDUB` the mic is being written; in `PLAY` it is
only being read. Overdubs are **additive** and hard-limited to full scale, so
stacking passes cannot accumulate into mush.

## Staying in time

You will stop recording at odd moments — a beat early, a beat late. That is fine:
**every loop is placed on the bar grid**, so takes still land together and stay in
time with the click. Two separate things have to be right for that, and getting
only one of them right is what makes loops drift:

1. **The length has to be a whole number of bars.** A loop of 3.4 s against a
   2.000 s bar slides against the click by 0.6 s every cycle. So a take is
   rounded to the nearest bar count — 3.4 s becomes 4.00 s, and the extra second
   is silence at the end of the loop, where a tail belongs.
2. **The take has to *start* on a bar line.** A clean length is not enough; a
   loop that begins between beats sits between beats forever. So a take stopped
   mid-bar waits out the rest of the bar before its first sample is heard — the
   `enters in 0.6s` on the fourth track above is that wait.

The bar lines are measured from **the first time you press <kbd>SPACE</kbd>**, not
from when the app started. That first press is the pulse you were aiming at, so it
becomes the downbeat, and every later take is placed against it. The metronome
shares the same lattice, which is why `K` is worth leaving on while you build.

The screen tells you what each loop became: `1 bar`, `3 bars`, or `off-grid` if
something is wrong. `grid` on the status line means the grid is active; it goes to
`free` if you turn it off or set a tempo whose bar does not fit in `--max-loop`.

<kbd>T</kbd> tap tempo changes the bar length for takes you record *after* it. The
click re-snaps to the existing pulse rather than starting a new one, and loops you
already have keep their length in samples — so they stay exactly as locked as they
were, they are just no longer a whole number of the new bars. Set the tempo before
you start building.

`--no-grid` keeps takes exactly as played, length and start, if you would rather
layer free lengths.

## Seeing loops as beats

Each track row normally ends in a peak meter. <kbd>B</kbd> swaps that for a
**beat view**: the loop is drawn as one column per beat, so the length reads as
rhythm rather than seconds. This is on by default.

```
▶ 1  A   PLAY          2.00s  1 bar   █▂▅·
▶ 2  B   PLAY          4.00s  2 bars  ▇▃▇▃│▇▃▇▃
```

- **Height is loudness.** Each beat's glyph is picked from its peak level, so a
  louder beat is a taller block and an empty beat is a `·`.
- **Green downbeat, cyan off-beats.** The first beat of every bar is green.
- **`│` divides bars**, so a 3-bar loop reads as three groups of four.
- **The playing beat is inverted** — a live playhead you can follow without
  looking at the clock.
- **Long loops are squeezed, not cut.** When a loop has more beats than the
  terminal is wide, each column covers several beats and shows the loudest of
  them, so the whole loop still fits on one line and every bar is represented.

The beats come from the current tempo, so `T` tap tempo redraws them against the
new beat. A loop recorded under an older tempo keeps its length in samples, so
its beat layout is measured with today's beat length — exactly the same honesty
the `off-grid` flag gives the bar count. Muted tracks are drawn grey, so the
bar structure stays legible while the track is out of the mix.

## Chords, bass and drums — played from the keyboard

The looper also carries three **instruments** you write straight from the
keyboard: a chord part, a bass line and a drum kit. They are step sequencers on
a one-bar grid of sixteenth notes, sharing the same transport as the loops, so
whatever you program lands in time with everything you record.

<kbd>TAB</kbd> cycles **LOOP → CHORDS → BASS → DRUMS** (shift-TAB goes back,
<kbd>ESC</kbd> returns to LOOP). In an editor the arrow keys move a cursor along
the 16 steps — left/right a step, up/down a beat — and the keys below write the
note under the cursor, then step forward so a run of keys is a run of notes:

| Editor | Keys | What they write |
|---|---|---|
| **CHORDS** | <kbd>1</kbd>–<kbd>7</kbd> | the diatonic triads of the key: I ii iii IV V vi vii° |
| | <kbd>8</kbd> <kbd>9</kbd> | sevenths (I7, ii7) |
| **BASS** | <kbd>a</kbd> <kbd>w</kbd> <kbd>s</kbd> <kbd>e</kbd> <kbd>d</kbd> <kbd>f</kbd> <kbd>t</kbd> <kbd>g</kbd> <kbd>y</kbd> <kbd>h</kbd> <kbd>u</kbd> <kbd>j</kbd> | one chromatic octave, C to B |
| **DRUMS** | <kbd>k</kbd> kick · <kbd>s</kbd> snare · <kbd>h</kbd> hat · <kbd>o</kbd> open hat · <kbd>c</kbd> clap | a voice on the cursor step (press again to remove) |

The chord and bass keys are relative to the **key**, which you cycle with
<kbd>P</kbd> (C, C♯, D …). So in the key of C, <kbd>1</kbd> is C major and
<kbd>5</kbd> is G major; in the key of D the same keys give D major and A major.
That is the whole point of a diatonic map — you can build a progression in a
key without spelling the chords yourself.

Other editor keys:

| Key | What it does |
|---|---|
| <kbd>Z</kbd> | clear the cursor step |
| <kbd>X</kbd> | clear the whole instrument |
| <kbd>M</kbd> | mute / unmute the instrument |
| <kbd>[</kbd> <kbd>]</kbd> | instrument level down / up |
| <kbd>SPACE</kbd> | audition the cursor step (hear it without committing) |

The editor draws the pattern as a grid, one row per part (drums get a row per
voice). The **playhead** is inverted, the **cursor** is underlined, and every
fourth step — a beat — is separated by a `|`:

```
CHORDS  key C
  key C  C   ·   ·   ·   |  F   ·   ·   ·   |  G   ·   ·   ·   |  C   ·   ·   ·
DRUMS
  kick    K  ·  ·  ·  |  ·  ·  ·  ·  |  K  ·  ·  ·  |  ·  ·  ·  ·
  snare   ·  ·  ·  ·  |  S  ·  ·  ·  |  ·  ·  ·  ·  |  S  ·  ·  ·
```

**How notes hold.** A chord or bass note rings until the same instrument's next
note and then stops — press <kbd>1</kbd> on step 1 and <kbd>5</kbd> on step 9 and
you get two half-bar chords, not sixteenth-note blips. Drums are one-shots.

**In time with the loops.** The instruments schedule against the same bar grid as
the loops and the click. The first note you write pins that grid to a bar line, so
a drum part you build before recording a loop is not shifted when you later
record one — everything shares a single origin. If you turn the grid off
(`--no-grid`) the instruments still run on tempo, just without the loop-length
snapping.

The instruments are synthesised in-process (no samples), so there is nothing to
install and nothing to load — add `--inst 0.8` to set their overall level.

## MIDI — the LPK25 keyboard and the LPD8 pads

Plug in an Akai **LPK25** (25-key USB MIDI keyboard) and an **LPD8** (8-pad USB
MIDI controller) and they become playable instruments. Both are MIDI-only — no
audio of their own — so every note arrives as a message and is turned into sound
here, through the same output and the same grid as everything else.

**The keyboard is a live lead voice.** Every key press plays a piano-ish tone
right now, velocity-sensitive (hit harder, hear louder), and a held key rings
until you release it. It is also **recordable**: while a track is in `REC` or
`OVERDUB`, whatever you play on the keyboard is written into that loop too —
the same additive, hard-limited path the mic takes, so overdubs stack cleanly.
`--lead X` sets the level, applied identically to what you hear and what gets
recorded.

**The pads are drums and transport.** The factory layout maps pads 1–5 to drum
one-shots and 6–8 to the transport:

| Pad | Note | What it does |
|---|---|---|
| 1 | C2 | kick |
| 2 | C♯2 | snare |
| 3 | D2 | closed hat |
| 4 | D♯2 | open hat |
| 5 | E2 | clap |
| 6 | F2 | rec / stop — the same button as <kbd>SPACE</kbd> |
| 7 | F♯2 | overdub in / out — the same as <kbd>R</kbd> |
| 8 | G2 | mute everything — the same as <kbd>A</kbd>, recall included |

**The pads are live-only by default.** Pads 1–5 fire as one-shot previews —
heard instantly, never written into a take. That is deliberate: they are
performance fills over a groove built in the DRUMS editor. If you want the
pads to *record* — hit a kick while a track is in `REC`/`OVERDUB` and have it
land in the loop the same way the keyboard does — start the looper with
`--pad-record`. The status line then shows `midi key+pad+rec`, and `--inst`
scales what you hear and what gets recorded identically.

**Open an editor and the controller plays it.** <kbd>TAB</kbd> opens the CHORDS,
BASS and DRUMS step editors, and while one is open the controller that belongs
to it plays *that instrument* instead of its LOOP-mode role:

- **CHORDS / BASS ← LPK25.** A key writes the note at the cursor and steps
  forward, so a run of keys is a run of steps. In CHORDS the pitch you play is
  matched to the diatonic triad of the current key — play the chord root you
  want and get that degree's chord (a note outside the key falls to the nearest
  degree). In BASS the pitch class lands on the editor's chromatic octave. A
  held key rings the instrument's own timbre, not the lead voice.
- **DRUMS ← LPD8.** Pads 1–5 toggle kick/snare/hat/open/clap at the cursor.

Whatever you write sounds immediately. The important part is where it *goes*:
with no track armed the note fills the **pattern** (the editor), and with a
track in `REC`/`OVERDUB` the same note is recorded into the **take** instead —
so you can build a part in the editor, then arm a loop and lay a live bass line
or drum fill over it. A note is never captured twice (once by the pattern, once
by the loop). The other controller, and pads 6–8, keep their LOOP-mode roles
even while an editor is open.

**Ports are matched by name.** The looper looks for a port whose name contains
`lpk25` for the keyboard and `lpd8` for the pads (case-insensitive); if one port
matches both roles the keyboard wins, so a pad hit can't be mistaken for a lead
note. `--midi-keyboard NAME` / `--midi-pads NAME` override the substrings, and
`--list-midi` prints every MIDI port so you can see what's plugged in:

```sh
./looper --list-midi
```

The map was verified against the real unit: all eight pads send notes 36–43 in
order. If a pad ever sends a note outside the map (some LPD8 factory presets
differ), the looper reports `pad note N unmapped — LPD8 factory map is 36-43`
once per note number — that is the discovery path, not a crash. MIDI is entirely optional: if
`python-rtmidi` is missing or nothing matches, the looper runs exactly as
before. The status line shows `midi key`, `midi pad` or `midi key+pad` in green
when gear is connected, and grey otherwise.

## Audio path — read this once

This laptop ships `/etc/asound.conf` pointing ALSA's `default` straight at
`hw:0,0`. Opening that device takes the sound card away from PipeWire: the
looper starves, everything else starves, and the log fills with
`Stream error: Timeout`. Measured before the fix — `paplay` of a 6-second file
took **32.5 seconds** while the looper was open.

`pipewire-alsa` is installed now, which gives ALSA a PipeWire route. The looper
prefers the `pipewire` ALSA device by default, so it is a normal PipeWire
client: it shares the mic and speakers with the rest of the desktop and follows
the desktop volume. After that change the same `paplay` took 8.5 s (its real
length plus startup).

```
looper.py ──▶ ALSA "pipewire" ──▶ PipeWire ──▶ mic / speakers
paplay    ──▶ PulseAudio       ──▶ PipeWire ──╯        (no contention)
```

`--raw-hw` goes back to `hw:0,0` for the lowest possible latency, at the cost of
exclusive access to the sound card.

### Microphone gain — there are two stages, and only one of them is obvious

Sound reaches the looper through **the ALSA hardware capture control and then
PipeWire's own input gain** (the `alsa_input…` node sits at 33%, −29.25 dB).
Both matter, and the hardware one is the one that breaks things: it shipped at
**level 63 (+30 dB)**, which drives the ADC to full scale from ordinary room
noise. Once the converter clips, no software gain can undo it.

Measured through the raw ALSA control, mic idle in a quiet room, then with a
440 Hz tone played out of the speakers at 47% sink volume:

| Capture level | Quiet-room peak | Noise floor | 440 Hz through the room |
|---|---|---|---|
| 63 (was) | 0.683 (−3.3 dBFS) — **hit 1.000 / −0.0 dBFS on an earlier run** | −18.1 dBFS | clips |
| 40 | 0.098 (−20.2 dBFS) | −34.1 dBFS | — |
| 30 | 0.038 (−28.4 dBFS) | −40.8 dBFS | −27.7 dBFS |
| **24 (set)** | **0.022 (−33.0 dBFS)** | **−45.8 dBFS** | **−32.0 dBFS** |
| 18 | 0.012 (−38.4 dBFS) | −49.9 dBFS | −35.7 dBFS |

At 63 the noise floor sits only 3 dB under full scale, so any real sound clips.
Capture is set to **24**: a 27 dB gap between noise floor and full scale. Going
to 18 buys 4 dB of floor and costs 4 dB of signal, so it is not worth it.

Because PipeWire attenuates *after* the converter, a saturated mic can still
arrive at the app as a quiet signal — which is why the startup check reads the
hardware control directly rather than trusting the sample level alone. It warns
above level 40 and notes when the mic arrives too quiet:

```sh
./looper --show-capture
./looper --set-capture 24
```

`--gain` is the third stage, applied inside the app, and `[` / `]` adjust it live.

**If the mic records nothing at all**, there are two independent mute switches on
this path, and either one is enough to kill capture while the level looks
configured: the ALSA capture switch and PipeWire's source mute.

```sh
amixer -c 0 sset Capture 24,24 unmute
pactl set-source-mute @DEFAULT_SOURCE@ 0
```

`--set-capture` includes `unmute` for this reason, and the app warns at startup
when the mic arrives silent rather than merely quiet.

The capture *level* drifts on its own too: it has been found back at 63 after
capture experiments, with no app running. So do not assume a level you set earlier
is still set — `--show-capture` reads it, and the startup warning is what catches
it. The live test suite restores 24 rather than restoring whatever it found, for
exactly this reason.

### One thing to expect from a built-in mic

This laptop's mic path carries a loud low-frequency rumble around **245 Hz** —
fan and mechanical noise. It is loud enough that a quiet tone played across the
room disappears under it, and it is the reason the looper's noise floor is not
purely hiss. If a loop sounds muddy, that rumble is the first suspect; a
closer or louder source beats any EQ.

## Latency

Round trip measured by playing an impulse out of the speakers and detecting it
in the mic capture, inside one duplex stream:

| Blocksize | Round trip | Notes |
|---|---|---|
| **128 (default)** | **37 ms** | clean, no xruns |
| 256 | 80 ms | one `input overflow, output underflow` in 2.5 s at `latency=low` |
| 512 | 864 ms | ALSA buffers badly at this setting — avoid |

37 ms is audible as a faint slap when monitoring the mic through headphones, so
monitoring is off by default (`N` turns it on). It does not affect the loop
itself — the loop is captured digitally and repeats bit-exactly.

## Options

```
--tracks N          loop tracks, 1-9                (default 4)
--blocksize N       latency in frames               (default 128)
--max-loop SEC      longest single loop             (default 45)
--gain X            input gain, software            (default 2.0)
--output X          output level                    (default 1.0)
--inst X            chord/bass/drum level           (default 0.8)
--lead X            MIDI keyboard lead level        (default 1.0)
--pad-record        LPD8 pads write into REC/OVERDUB tracks too (default: live-only)
--no-midi           disable MIDI input entirely
--midi-keyboard NAME  substring of the keyboard's port name (default lpk25)
--midi-pads NAME       substring of the pad controller's port name (default lpd8)
--list-midi         list MIDI ports and exit
--monitor           hear the mic from the start
--bpm X             metronome tempo                 (default 90)
--click             metronome on at start
--grid / --no-grid  lock loops to the bar grid (default on)
--input NAME        substring of the capture device name
--output-device N   substring of the playback device name
--raw-hw            bypass PipeWire, exclusive sound card
--list              list audio devices
--show-capture / --set-capture 0-63
```

`--grid` is on by default and is what keeps a multi-track build in time; see
[Staying in time](#staying-in-time). `--no-grid` keeps takes exactly as played.
A bar longer than `--max-loop` turns the grid off by itself, because a whole-bar
loop has to fit in the buffer — `--max-loop 5 --bpm 20` would want a 15 s loop.

## Tests

```sh
.venv/bin/python test_engine.py   # 137 checks, ~3 s, no audio device needed
.venv/bin/python test_live.py     # 60 checks, ~2 min, needs the mic and speakers
```

**`test_engine.py`** drives the audio callback directly with synthetic blocks —
no mic, no terminal, no stream. It covers a loop repeating bit-exactly across
cycles, loop positions wrapping inside a single block, overdubs adding rather
than replacing, a committed overdub surviving the next cycle, stop keeping the
take and clear leaving nothing audible behind, tracks summing independently, mute
removing only one track, the metronome landing on exact beat frames with accented
downbeats and a click body that survives the block boundary, WAV export matching
the loop length, no NaN/inf or full-scale runaway under 8x gain, and that
mute-all silences the mix while the loops keep advancing in time and restores it
sample-for-sample — loop lengths are picked to all divide the test's frame count,
so the restored output is compared exactly rather than by average level.

The grid gets its own sections, at 480 BPM so that a bar (24000 frames) is not a
multiple of the 256-frame block and every take therefore starts and stops at an
arbitrary point inside a bar. Each take holds one impulse, so the impulse's
absolute frame position says exactly where that loop entered: two takes of
different lengths, started at different moments, are checked to land on the same
bar lines and to enter a whole number of bars apart, while the same two takes
under `--no-grid` are checked *not* to. The click is measured on the same
lattice. A tempo change is checked to leave running loops' sample lengths alone —
they stay locked to each other and are honestly flagged off the new bar.

The beat view gets its own section: one column per beat, a silent beat drawn as
a dot, green downbeats, `│` between bars, the sounding beat inverted, a loop
longer than the view aggregated rather than truncated, and the row swapping back
to the peak meter when toggled off — all checked on the rendered ANSI string,
with the escapes stripped.

The instruments get a section that drives the real callback: a chord lands on the
cursor step and steps the cursor forward, it is audible on the downbeat, it holds
across the following steps and yields to the next chord, drums are stored as a
per-voice bitmask and a key toggles a voice, bass notes follow the key root and the
tracker keys map a chromatic octave, muting one instrument leaves the others
playing, an empty pattern is silent, and an audition plays off the clock and
clears itself. The editor panel is checked to draw a row per part (and per drum
voice) and to keep the frame inside the terminal.

The MIDI section feeds the engine the way the gear does. A held key is an audible
lead voice that goes quiet once the release fade passes, a harder strike is
louder, and the keyboard is recordable: a REC track captures it into its buffer,
and an overdub adds it on top of the existing loop (checked by energy *and*
correlation, so it must be additive, not a replace). Note ordering gets its own
checks, because the bug it covers is the one a separate on/off queue would have:
a fast tap — note-off landing in the same drain window as note-on — is a short
note, not a full ring, and a retrigger (off before on) starts a fresh note that
rings instead of truncating the new one to a blip. Pads fire drum one-shots, and
the transport pads start recording, arm overdub and mute the mix. With
`--pad-record` the drum hits take the recorded path instead: audible, written
into the REC track's buffer, stacked by an overdub — and without the flag the
same hit is provably never written. `MidiLink`
itself is driven with raw message lists: routing follows the port role, not the
note number (a key in the pad's range is still a lead voice), a note-on with
zero velocity is a release, all-sounds-off raises the panic flag, a mapped pad
note fires, an unmapped one is reported once and never played, and a pad
note-off is ignored.

The MIDI-instrument section covers the editor-capture path: `chord_degree_for_note`
maps a diatonic note to its own degree, follows the key root, and sends a
chromatic note to the nearest degree; an LPK25 key fills the CHORDS/BASS editor
at the cursor and steps forward (and the filled chord is audible); an LPD8 pad
fills the DRUMS editor and toggles a voice off on a second hit; LOOP mode is
untouched (a key is still the lead voice, a pad the one-shot fill); and with a
track armed the same notes record into the take *instead of* the pattern — a
chord and a drum hit each land in the buffer while the editor stays empty — and
a held chord voice ends on key-up and on all-sounds-off.

One section draws the screen at several terminal heights and insists the frame
never comes out taller than the terminal, help open or not — a frame that
overflows starts scrolling, which is the one thing the escape codes exist to
prevent. (It caught a real bug: `HELP` was pushed as a single list entry, so the
clamp counted thirteen lines as one.)

The last section is a threading test, because the bug it covers only shows up
live. The audio callback and the UI thread are separate, and the record branch
writes a block into the buffer and *then* advances the take's length, so a
<kbd>SPACE</kbd> landing between those two steps finalized a take one block short
of what was written — a loop permanently off the grid. The test runs the callback
on one thread and the transport on another with the thread switch interval
cranked to 1 µs, over 120 takes: 0 of 120 come off the grid with the transport
lock, 120 of 120 come off it without.

**`test_live.py`** runs the real app against the real hardware through a pty:
every key in the map including mute-all and its recall, the startup warnings at a
bad capture level, the no-terminal refusal, and an acoustic end-to-end pass — an
880 Hz tone played out of the speakers, caught by the mic, looped, exported, and
confirmed by FFT to be that tone. It finishes by pointing the default source at
the output monitor node and recording the speakers, proving the loop is actually
audible at 880 Hz, then restores the default source.

The grid is checked on screen and in the samples. The screen has to show `grid`, a
bar count on every playing row, and `enters in …` while a take stopped mid-bar
waits for its bar line — then show it gone once the wait ends. The acoustic pass
runs at 120 BPM and plays two 1.5 s tones with a gap, so the take spans ~3.35 s:
neither a bar nor a multiple of one, started and stopped at arbitrary moments. The
exported WAV is checked to be exactly 192000 frames — 2.000 bars — which is what
proves a real take, through a real mic, lands on the grid.

The acoustic section starts with a preflight that plays the tone and checks the
mic actually hears it. Without that, a muted mic makes every later check either
pass against silence or report a nonsense spectrum — which is exactly what
happened once while writing this.

`drive.py` is the pty harness both live checks use. Note that a forked pty
reports 0 columns and 0 rows, and that its buffer fills if you stop draining it
— which blocks the app's UI thread (the audio callback runs on its own thread,
so the loop keeps playing either way).

## Files

```
looper          launcher (sets up .venv on first run)
looper.py       the app: audio engine + terminal UI
test_engine.py  headless audio-callback tests
test_live.py    live tests against the real mic and speakers
drive.py        pty harness for the live tests
TUTORIAL.md     step-by-step: building and performing a song with the gear
takes/          WAV exports land here
```
