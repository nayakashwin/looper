#!/usr/bin/env python3
"""
looper — a live loop station driven by the laptop microphone.

One button decides when the loop turns over: press SPACE, play, press SPACE
again and whatever you just played is now the loop. Each track is independent,
so you can have a 2-second riff and a 6-second vocal going at the same time.

On top of the loops, TAB opens three instruments — chords, bass and drums —
written from the keyboard onto a one-bar step grid that shares the loops'
transport, so programmed parts and recorded takes stay in time together.

Terminal UI, keyboard hotkeys, no GUI.
"""

from __future__ import annotations

import argparse
import math
import os
import select
import signal
import sys
import termios
import threading
import time
import tty
import wave
from dataclasses import dataclass, field

import numpy as np
import sounddevice as sd

# --------------------------------------------------------------------------
# track states
# --------------------------------------------------------------------------

IDLE, REC, PLAY, OVERDUB = "IDLE", "REC", "PLAY", "OVERDUB"

STATE_GLYPH = {IDLE: " ", REC: "●", PLAY: "▶", OVERDUB: "◉"}
STATE_COLOR = {IDLE: "\x1b[90m", REC: "\x1b[31m", PLAY: "\x1b[32m", OVERDUB: "\x1b[33m"}
RESET, BOLD, DIM, INV = "\x1b[0m", "\x1b[1m", "\x1b[2m", "\x1b[7m"
FG = {"gray": "\x1b[90m", "red": "\x1b[31m", "green": "\x1b[32m",
      "yellow": "\x1b[33m", "cyan": "\x1b[36m", "magenta": "\x1b[35m"}

BARS = "▁▂▃▄▅▆▇█"


def make_click(sr: int, freq: float, amp: float, dur: float = 0.055) -> np.ndarray:
    """A short decaying sine — the metronome click."""
    n = max(8, int(sr * dur))
    t = np.arange(n, dtype=np.float32) / sr
    env = np.exp(-t * 45.0)
    # fade the last 10% so the click never clicks when it is cut off by a block edge
    fade = max(1, n // 10)
    env[-fade:] *= np.linspace(1.0, 0.0, fade, dtype=np.float32)
    return (np.sin(2 * np.pi * freq * t, dtype=np.float32) * env * amp).astype(np.float32)


# --------------------------------------------------------------------------
# instruments — chords, bass and drums live on the same grid as the loops
# --------------------------------------------------------------------------

# A 16th-note step grid, one bar long, shared by every instrument. The loops,
# the click and these steps all count from the same transport, so a chord placed
# on step 0 lands on the downbeat a loop recorded on bar 1 also starts on.
STEPS_PER_BAR = 16
STEPS = STEPS_PER_BAR

NOTE_NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
# The diatonic triads of a major key, as semitones above the key root. Number
# keys 1-7 place these, which is why you can build a progression without
# knowing any music theory beyond "1 is home".
MAJOR_TRIADS = [(0, "maj"), (2, "min"), (4, "min"), (5, "maj"),
                (7, "maj"), (9, "min"), (11, "dim")]
# The same seven scale degrees as semitones above the key root, so a note played
# on the LPK25 can be matched to the diatonic chord whose root it is (see
# chord_degree_for_note). Identical to the first element of each MAJOR_TRIADS
# entry, kept separate so the mapping reads as a scale, not a triad list.
MAJOR_SCALE = [0, 2, 4, 5, 7, 9, 11]
QUALITY_INTERVALS = {"maj": (0, 4, 7), "min": (0, 3, 7), "dim": (0, 3, 6)}
QUALITY_SUFFIX = {"maj": "", "min": "m", "dim": "°"}


def chord_degree_for_note(pc: int, key_root: int) -> int:
    """Which diatonic degree of the key a pitch class belongs to.

    A note that is a scale degree maps straight to that degree's chord. A
    chromatic note falls to the nearest degree — ties resolve to the lower one —
    so a key played outside the key still lands somewhere sensible instead of
    being rejected. This is what lets the LPK25 fill the CHORDS editor: play the
    root you want and get that degree's triad.
    """
    rel = (pc - key_root) % 12
    if rel in MAJOR_SCALE:
        return MAJOR_SCALE.index(rel)
    best, best_d = 0, 12
    for deg, itv in enumerate(MAJOR_SCALE):
        d = min(abs(rel - itv), 12 - abs(rel - itv))
        if d < best_d:
            best, best_d = deg, d
    return best

DRUM_VOICES = ["kick", "snare", "hat", "openhat", "clap"]
DRUM_GLYPH = ["K", "S", "h", "o", "c"]
DRUM_KEYS = {"k": 0, "s": 1, "h": 2, "o": 3, "c": 4}
# a tracker-style home row: one key per semitone, C at the left
BASS_KEYS = {"a": 0, "w": 1, "s": 2, "e": 3, "d": 4, "f": 5,
             "t": 6, "g": 7, "y": 8, "h": 9, "u": 10, "j": 11}

MODES = ("LOOP", "CHORDS", "BASS", "DRUMS")

# The Akai gear this looper is built around: an LPK25 25-key USB MIDI keyboard
# and an LPD8 8-pad USB MIDI controller. Both are MIDI-only (no audio of their
# own), so they arrive as note messages and are turned into sound here. Ports
# are matched by a substring of their name (see MidiLink). Both were verified
# against this unit on 2026-12-17. The LPK25 is 25 keys, C3-C5 (notes 48-72),
# velocity-sensitive with an explicit note-off on release; it also sends sustain
# CC 64 and occasional tuning-change messages, which are ignored — the lead voice
# releases per note, so sustain is not needed. The LPD8 pad map below is its
# factory layout, C2-G2, notes 36-43: all eight pads send 36-43 in order. (The
# pads also send pressure CCs on channel 10 while held; those are ignored too.)
PAD_MAP = {
    36: ("drum", 0),        # pad 1: kick
    37: ("drum", 1),        # pad 2: snare
    38: ("drum", 2),        # pad 3: hat
    39: ("drum", 3),        # pad 4: open hat
    40: ("drum", 4),        # pad 5: clap
    41: ("transport", "rec"),       # pad 6: rec / stop
    42: ("transport", "overdub"),   # pad 7: overdub in / out
    43: ("transport", "mute"),      # pad 8: mute everything
}
# how long each drum one-shot is allowed to ring, in seconds. The drum voices
# carry their own exponential decay, so this only has to be long enough that the
# 4 ms release fade never cuts the body short.
PAD_DRUM_LEN = {0: 0.45, 1: 0.35, 2: 0.12, 3: 0.60, 4: 0.35}
# a held lead note is allowed to ring this long before it is dropped; the decay
# envelope has faded it to inaudibility well before then
LEAD_TAIL = 3.0
# a held chord/bass voice from a controller gets this long a tail after key-up,
# so the release is a fade rather than a gate closing mid-waveform. The instrument
# decay envelope has done most of the fading by then; this just de-clicks the end.
INST_RELEASE = 0.05


def midi_freq(m: float) -> float:
    return 440.0 * (2.0 ** ((m - 69) / 12.0))


def _noise(idx: np.ndarray, seed: float = 0.0) -> np.ndarray:
    """Deterministic hash noise: the same sample index always gives the same
    value, so a drum hit sounds identical whichever audio block it lands in."""
    x = np.sin((idx + seed) * 12.9898) * 43758.5453
    return 2.0 * (x - np.floor(x)) - 1.0


def _env(idx: np.ndarray, note_len: int, sr: int, attack: float,
         decay: float) -> np.ndarray:
    """Attack, exponential decay, and a short fade so a note ends at exactly
    zero — a gate that stops mid-waveform is an audible click."""
    t = idx / sr
    a = np.clip(t / attack, 0.0, 1.0) if attack > 0 else 1.0
    d = np.exp(-t * decay)
    fade_n = max(1, int(sr * 0.004))
    f = np.clip((note_len - idx) / fade_n, 0.0, 1.0)
    return a * d * f


def render_event(kind: str, event, n0: int, n1: int, note_len: int,
                 sr: int) -> np.ndarray:
    """Render note-local samples [n0, n1) of one instrument event.

    Rendering a slice rather than a whole note is what keeps this stateless:
    a note can straddle audio blocks, and each block asks for its own slice,
    computed from the note-local sample index. There is no voice bookkeeping
    to get out of step with the grid.
    """
    n = n1 - n0
    if n <= 0:
        return np.zeros(0, dtype=np.float32)
    idx = np.arange(n0, n1, dtype=np.float64)
    t = idx / sr

    if kind == "chords":
        root, quality = event[0], event[1]
        seventh = bool(event[2]) if len(event) > 2 else False
        out = np.zeros(n, dtype=np.float64)
        intervals = QUALITY_INTERVALS.get(quality, (0, 4, 7))
        if seventh:
            intervals = intervals + (11 if quality == "maj" else 10,)
        for itv in intervals:
            ph = 2 * np.pi * midi_freq(root + itv) * t
            out += np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)
        return (out * _env(idx, note_len, sr, 0.012, 5.0) * 0.045).astype(np.float32)

    if kind == "bass":
        ph = 2 * np.pi * midi_freq(event) * t
        out = np.zeros(n, dtype=np.float64)
        for k in range(1, 7):                       # a saw built from harmonics
            out += np.sin(k * ph) / k
        return (out * _env(idx, note_len, sr, 0.006, 4.0) * 0.10).astype(np.float32)

    # drums: a bitmask, one bit per voice
    mask = int(event)
    out = np.zeros(n, dtype=np.float64)
    if mask & 1:                                    # kick — pitch-dropping sine
        phase = 2 * np.pi * (45.0 * t + (100.0 / 28.0) * (1 - np.exp(-28.0 * t)))
        out += np.sin(phase) * np.exp(-t * 22.0)
    if mask & 2:                                    # snare — noise plus a body
        out += (0.7 * _noise(idx, 1.0) + 0.5 * np.sin(2 * np.pi * 190.0 * t)) * np.exp(-t * 24.0)
    if mask & 4:                                    # hat — high-passed noise
        nz = _noise(idx, 2.0) - 0.85 * _noise(idx - 1.0, 2.0)
        out += 0.5 * nz * np.exp(-t * 70.0)
    if mask & 8:                                    # open hat
        nz = _noise(idx, 3.0) - 0.85 * _noise(idx - 1.0, 3.0)
        out += 0.5 * nz * np.exp(-t * 14.0)
    if mask & 16:                                   # clap — fluttered noise burst
        out += 0.6 * _noise(idx, 4.0) * np.exp(-t * 30.0) * (0.6 + 0.4 * np.cos(2 * np.pi * 35.0 * t))
    return (out * _env(idx, note_len, sr, 0.001, 0.0) * 0.5).astype(np.float32)


# Lead-voice timbres for the LPK25 keys. "piano" is the original additive tone;
# the rest are synth voices for the 80s/pop repertoire in the tutorial set, so a
# song's loop can sound like the record instead of like a music-box piano.
#   piano  — additive tone, harmonics decay like a struck string (the default)
#   saw    — band-limited sawtooth, the classic 80s synth lead
#   square — band-limited square (odd harmonics), retro/chip
#   ep     — electric piano: sustained fundamental + fast-decaying tine strike
#   organ  — drawbar organ: a steady harmonic stack, no decay while held
# SUSTAINED voices hold a steady level while the key is down and are not culled
# after LEAD_TAIL; VOICE_RELEASE is the fade after key-up (seconds) and VOICE_GAIN
# the output trim — both _render_lead and render_lead read them, so the two sides
# always agree on the release length.
LEAD_VOICES = ("piano", "saw", "square", "ep", "organ")
SUSTAINED_VOICES = ("saw", "square", "ep", "organ")
VOICE_RELEASE = {"piano": 0.02, "saw": 0.08, "square": 0.08,
                 "ep": 0.15, "organ": 0.12}
VOICE_GAIN = {"piano": 0.20, "saw": 0.18, "square": 0.16,
              "ep": 0.24, "organ": 0.22}


def render_lead(note: int, vel: int, n0: int, n1: int, note_len: int | None,
                sr: int, voice: str = "piano") -> np.ndarray:
    """Render note-local samples [n0, n1) of a live lead voice — the LPK25 keys.

    `voice` picks the timbre (see LEAD_VOICES). `note_len` is the total length of
    the note in samples, or None while the key is still down on a sustained voice
    (no release fade yet). Velocity scales the level (and, for the piano, the
    brightness), so a soft key is darker and quieter than a hard one. Like
    render_event this is stateless — a note can straddle audio blocks and each
    block asks only for its own slice, computed from the note-local sample index.
    """
    n = n1 - n0
    if n <= 0:
        return np.zeros(0, dtype=np.float32)
    idx = np.arange(n0, n1, dtype=np.float64)
    t = idx / sr
    f = midi_freq(note)
    # velocity 0..127 -> 0..1 on a curve, so the top of the range is not crushed
    v = (vel / 127.0) ** 1.5
    out = np.zeros(n, dtype=np.float64)

    if voice == "piano":
        # harmonic amplitude and decay rate: higher partials fade faster, like a
        # piano; playing hard also brings up the upper partials a touch
        for k, (amp, decay) in enumerate(
                ((1.00, 1.8), (0.50, 2.6), (0.28, 3.6), (0.16, 4.8),
                 (0.09, 6.0)), start=1):
            out += amp * (1.0 + 0.3 * v * (k - 1)) \
                * np.sin(2 * np.pi * f * k * t) * np.exp(-t * decay)
    elif voice in ("saw", "square"):
        # band-limited: stop at the Nyquist frequency so high notes do not alias
        k_max = max(1, min(40, int(sr / 2 / f)))
        if voice == "saw":
            for k in range(1, k_max + 1):
                out += ((-1) ** (k + 1)) * np.sin(2 * np.pi * f * k * t) / k
            out *= 2 / np.pi
        else:                                    # square — odd harmonics only
            for k in range(1, k_max + 1, 2):
                out += np.sin(2 * np.pi * f * k * t) / k
            out *= 4 / np.pi
    elif voice == "ep":
        # electric piano: a sustained fundamental plus a fast-decaying "tine"
        # strike a fourth-plus-octave above it — the classic Rhodes bell
        out += np.sin(2 * np.pi * f * t)
        out += 0.15 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 2.5)
        out += 0.40 * np.sin(2 * np.pi * 4.01 * f * t) * np.exp(-t * 8.0)
    elif voice == "organ":
        # drawbar organ: a steady stack of harmonics, no decay while held
        for mult, amp in ((1.0, 0.50), (2.0, 0.35), (3.0, 0.20),
                          (4.0, 0.15), (6.0, 0.08)):
            out += amp * np.sin(2 * np.pi * f * mult * t)

    # fast attack, then sustain (or the piano's natural decay); a short fade at
    # the very end so a note cut off by note-off never clicks
    attack = np.clip(t / 0.004, 0.0, 1.0)
    fade_n = max(1, int(sr * VOICE_RELEASE[voice]))
    if note_len is None:
        release = np.ones(n)          # key still down on a sustained voice
    else:
        release = np.clip((note_len - idx) / fade_n, 0.0, 1.0)
    return (out * attack * release * v * VOICE_GAIN[voice]).astype(np.float32)


@dataclass
class Instrument:
    name: str
    kind: str                       # chords | bass | drums
    length_steps: int = STEPS
    steps: list = field(default_factory=list)
    muted: bool = False
    level: float = 1.0

    def __post_init__(self):
        if not self.steps:
            self.steps = [None] * self.length_steps

    def clear(self):
        self.steps = [0 if self.kind == "drums" else None
                      for _ in range(self.length_steps)]


@dataclass
class Track:
    name: str
    capacity: int          # frames of headroom (max loop length)
    state: str = IDLE
    muted: bool = False
    buf: np.ndarray = field(default=None)  # type: ignore[assignment]
    write_pos: int = 0
    length: int = 0        # loop length in frames; 0 = no loop yet
    passes: int = 0        # completed loop cycles since playback started
    peak: float = 0.0      # peak of the current take
    xruns: int = 0
    # Grid frame at which buffer index 0 is the sample being played. May be in
    # the future, which is how a take that ended mid-bar waits for the next bar
    # line instead of entering off-beat. Every loop derives its position from the
    # shared transport grid rather than a private counter, so all tracks — and
    # the click — read one clock.
    origin: int = 0

    def __post_init__(self):
        self.buf = np.zeros((self.capacity, 2), dtype=np.float32)

    def reset(self):
        # Only the region a loop could be read from has to be silent. A new take
        # writes its own region, and stop_recording zeroes the padding between
        # the end of the take and the rounded-up bar length, so everything else
        # is never played. Zeroing the whole allocation instead costs ~4 ms at
        # the default --max-loop — more than one audio block — and reset now
        # runs under the transport lock, so that would glitch the callback.
        if self.length:
            self.buf[:self.length] = 0.0
        self.state, self.muted = IDLE, False
        self.write_pos = self.length = self.passes = 0
        self.peak = 0.0
        self.origin = 0

    @property
    def seconds(self) -> float:
        return self.length / SR if self.length else 0.0


# filled in by main() — keeps the audio callback free of attribute lookups
SR = 48000
ENGINE: "Engine | None" = None


class Engine:
    def __init__(self, args):
        global SR
        SR = args.samplerate
        self.args = args
        self.blocksize = args.blocksize
        self.capacity = int(SR * args.max_loop)
        self.tracks = [Track(name=chr(ord("A") + i), capacity=self.capacity)
                       for i in range(args.tracks)]
        self.sel = 0
        self.input_gain = args.gain
        self.output_level = args.output
        self.monitor = args.monitor
        self.bpm = args.bpm
        self.metro_on = args.click
        self.grid_sync = args.grid
        self.show_beats = True
        self.beats_per_bar = 4
        # Transport position in frames, advanced once per audio block. Every loop
        # and the click are scheduled against this one number, which is what
        # keeps independently recorded takes locked together.
        self.grid = 0
        # The grid frame that counts as a downbeat. Bar lines are measured from
        # here, not from frame 0: if the first loop was started mid-bar, its
        # downbeat *is* the pulse, and aligning later loops to frame-0 bar
        # boundaries would put them off from it.
        self.grid_anchor: int | None = None
        self.next_beat = 0          # grid frame of the next click
        self.click_accent = make_click(SR, 1600.0, 0.5)
        self.click_plain = make_click(SR, 1000.0, 0.35)
        self.click_tail = np.zeros(0, dtype=np.float32)
        self.in_peak = 0.0
        self.in_rms = 0.0
        self.history = [0.0] * 24   # input level for the meter
        self.xruns = 0
        self.started = time.time()
        # -- instruments (chords, bass, drums) --
        self.mode = "LOOP"
        self.cursor = 0                     # step the editor is on
        self.key_root = 0                   # pitch class of the key's home chord
        self.chords = Instrument("chords", "chords")
        self.bass = Instrument("bass", "bass")
        self.drums = Instrument("drums", "drums")
        self.instruments = [self.chords, self.bass, self.drums]
        self.inst_master = args.inst if hasattr(args, "inst") else 0.8
        # an audition plays the cursor step once, off the clock, so a note can be
        # heard before it is committed: (kind, event, start frame, length). A list
        # because pad hits and auditions can overlap.
        self.previews: list = []
        # -- midi (LPK25 lead voice + LPD8 pads) --
        # Live lead voices: note -> [start frame, velocity, end frame or None].
        # The one piece of state the MIDI layer keeps; rendering stays stateless
        # like the instruments, each block asking every voice for its own slice.
        # The MIDI thread never touches this dict — it appends to the single
        # arrival-ordered queue below (plain list append, atomic under the GIL)
        # and the callback drains it at the top of each block, so no lock is ever
        # taken against audio. One queue, not two, so a retrigger that lands as
        # note-off-then-note-on in the same window is applied in that order: the
        # off ends the old voice, the on starts a fresh one.
        self.lead: dict = {}
        self.lead_pending: list = []      # ("on", note, vel) / ("off", note)
        self.lead_panic = False
        self.lead_level = args.lead if hasattr(args, "lead") else 1.0
        # timbre of the lead voice; V cycles it at runtime, --lead-voice sets the
        # starting one. Sustained voices ring while the key is held (see
        # SUSTAINED_VOICES), piano-like voices decay and are culled after a tail.
        self.lead_voice = getattr(args, "lead_voice", "piano")
        if self.lead_voice not in LEAD_VOICES:
            self.lead_voice = "piano"
        # -- midi instruments (LPK25 fills CHORDS/BASS, LPD8 fills DRUMS) --
        # When an editor is open the controller plays the instrument it opens: a
        # key becomes a held chord/bass voice in that instrument's own timbre, a
        # pad a drum one-shot. Those voices live in the recorded path (rec_src),
        # so they are always heard live and written into whatever track is
        # REC/OVERDUB. The pattern is the *other* destination: with no track
        # armed the same note is also written at the cursor, so a note is never
        # captured twice (once by the pattern, once by the loop).
        # note -> [kind, event, start frame, velocity, end frame or None]; the
        # queue and the drain mirror the lead voice exactly (see _render_lead).
        self.inst_voices: dict = {}
        self.inst_pending: list = []       # ("on", note, kind, event, vel) / ("off", note)
        self.inst_panic = False
        # --pad-record: LPD8 drum hits join the recorded path — the same two
        # destinations the lead voice gets (output + whatever track is
        # REC/OVERDUB) — instead of the monitor-only preview list. Off by
        # default: pads are performance fills, and a groove you want in the
        # take belongs in the DRUMS editor.
        self.pad_record = bool(getattr(args, "pad_record", False))
        self.pad_hits: list = []          # (voice, start frame, note length)
        # what the MIDI link found, for the status line
        self.midi_label = ""
        self.tap_times: list[float] = []
        # what each track's mute flag was before `A` muted everything, so the
        # same key can put the mix back the way it was rather than unmute-all
        self.mute_snapshot: list[bool] | None = None
        self.message = ""
        self.message_at = 0.0
        # The audio callback and the UI thread both touch track state and buffers.
        # A key press can land in the middle of a block, and the REC branch does a
        # read-modify-write on tr.length — so a take finalized mid-block came out
        # one block past a whole bar, a loop permanently off the grid.
        self.transport_lock = threading.Lock()

    # ---------------- helpers ----------------

    def note(self, msg: str):
        self.message = msg
        self.message_at = time.time()

    def track(self) -> Track:
        return self.tracks[self.sel]

    def beat_frames(self) -> int:
        return max(1, int(round(SR * 60.0 / self.bpm)))

    def bar_frames(self) -> int:
        return self.beat_frames() * self.beats_per_bar

    def grid_on(self) -> bool:
        """Whether loops are scheduled on the bar grid. Needs a usable tempo.

        It also needs a bar that fits in the loop buffer: at a slow tempo with a
        short --max-loop, one bar can be longer than the allocation, and a loop
        longer than the buffer would read past its end during playback.
        """
        return (self.grid_sync and self.bpm > 0
                and self.bar_frames() <= self.capacity)

    def next_bar(self, g: int) -> int:
        """The first bar line at or after grid frame `g`.

        Measured from grid_anchor, which is the first downbeat the player heard
        or produced — not from frame 0.
        """
        bar = self.bar_frames()
        if bar <= 0:
            return g
        r = (g - (self.grid_anchor or 0)) % bar
        return g if r == 0 else g + (bar - r)

    def segments(self, tr: Track, pos: int, frames: int):
        """Split one block into (output slice, buffer slice) pairs at loop wraps.

        A loop length is rarely a multiple of the blocksize, so a block usually
        straddles the end of the take and has to be read in two pieces.
        """
        out_at = 0
        p = pos
        while out_at < frames:
            n = min(tr.length - p, frames - out_at)
            yield slice(out_at, out_at + n), slice(p, p + n)
            out_at += n
            p = 0

    # ---------------- audio callback ----------------

    def callback(self, indata, outdata, frames, time_info, status):
        # One transport step is atomic, so a key press cannot land in the middle
        # of the block that is being written into a take.
        with self.transport_lock:
            self._callback(indata, outdata, frames, time_info, status)

    def _callback(self, indata, outdata, frames, time_info, status):
        eng = self
        if status:
            eng.xruns += 1
            eng.track().xruns += 1

        outdata[:] = 0.0
        mon = indata * eng.input_gain

        eng.in_peak = float(np.max(np.abs(indata))) if frames else 0.0
        eng.in_rms = float(np.sqrt(np.mean(np.square(indata)))) if frames else 0.0

        g0 = eng.grid
        # Render the live lead voice, any recorded LPD8 hits (--pad-record) and
        # any held chord/bass voices from a controller once per block. The samples
        # go to the output and, while a track is REC/OVERDUB, into its buffer as
        # well — the keyboard, the pads and the instruments are recordable, not
        # just monitorable.
        lead = eng._render_lead(g0, frames)
        rec_src = (lead + eng._render_pad_hits(g0, frames)
                   + eng._render_inst_voices(g0, frames))

        for tr in eng.tracks:
            st = tr.state
            if st == IDLE:
                continue
            if st != REC and tr.length == 0:
                continue

            if st == REC:
                seg = min(frames, tr.capacity - tr.write_pos)
                chunk = mon[:seg] + rec_src[:seg, None]
                tr.buf[tr.write_pos:tr.write_pos + seg] = chunk
                if frames > seg:                      # wrapped past the end
                    tr.buf[:frames - seg] = mon[seg:] + rec_src[seg:, None]
                tr.write_pos = (tr.write_pos + frames) % tr.capacity
                tr.length = min(tr.capacity, tr.length + frames)
                tr.peak = max(tr.peak, float(np.max(np.abs(chunk))))

            elif st in (PLAY, OVERDUB):
                if tr.length <= 0:
                    continue
                if g0 < tr.origin:
                    # a take that ended mid-bar sits out the rest of the bar so
                    # its first sample lands on a bar line with everything else
                    continue
                pos = (g0 - tr.origin) % tr.length
                for o, b in eng.segments(tr, pos, frames):
                    src = tr.buf[b]
                    if not tr.muted:
                        outdata[o] += src * eng.output_level
                    if st == OVERDUB:
                        # hard-limit the mix so repeated overdubs cannot
                        # accumulate without bound and turn the loop into mush
                        mixed = np.clip(src + mon[o] + rec_src[o, None], -1.0, 1.0)
                        tr.buf[b] = mixed
                        tr.peak = max(tr.peak, float(np.max(np.abs(mixed))))
                if pos + frames >= tr.length:
                    tr.passes += 1

        # the live lead voice and recorded pad hits are always audible (they are
        # also written into whatever track is recording, above)
        outdata += rec_src[:, None]

        if eng.monitor:
            outdata[:] += mon

        eng._render_instruments(outdata, g0, frames)

        if eng.metro_on and eng.bpm > 0:
            # a click is longer than one block, so whatever did not fit has to
            # be carried into the next block or the click loses its body
            tail = eng.click_tail
            if len(tail):
                n = min(len(tail), frames)
                outdata[:n] += tail[:n, None]
                eng.click_tail = tail[n:]
            beat = eng.beat_frames()
            anchor = eng.grid_anchor or 0
            if eng.next_beat < g0:
                # resnap against the anchor, not frame 0, so the click keeps
                # landing where the loops' bar lines are — this also matters
                # after a tap-tempo change, which changes the beat length
                r = (g0 - anchor) % beat
                eng.next_beat = g0 if r == 0 else g0 + (beat - r)
            while eng.next_beat < g0 + frames:
                pos = eng.next_beat - g0
                click = eng.click_accent \
                    if ((eng.next_beat - anchor) // beat) % eng.beats_per_bar == 0 \
                    else eng.click_plain
                seg = min(len(click), frames - pos)
                if seg > 0:
                    outdata[pos:pos + seg] += click[:seg, None]
                if seg < len(click):
                    eng.click_tail = click[seg:]
                eng.next_beat += beat

        np.clip(outdata, -1.0, 1.0, out=outdata)
        eng.grid += frames

    # ---------------- instruments ----------------

    def step_frames(self) -> int:
        """Frames in one 16th-note step at the current tempo."""
        return max(1, self.beat_frames() // 4)

    def step_at(self, g: int) -> int:
        """Which step of the pattern grid frame `g` falls on."""
        return ((g - (self.grid_anchor or 0)) // self.step_frames()) % STEPS

    def _sustain_steps(self, inst: Instrument, s: int) -> int:
        """How many steps a note at step `s` holds before the next one takes over.

        A chord or bass note rings until the same instrument's next note, wrapping
        round the pattern — the musically obvious behaviour, and computable from
        the pattern alone, so the renderer stays stateless. Drums are one-shots.
        """
        if inst.kind == "drums":
            return 1
        for k in range(1, inst.length_steps):
            if inst.steps[(s + k) % inst.length_steps]:
                return k
        return inst.length_steps

    def _render_instruments(self, outdata, g0: int, frames: int):
        """Add every sounding instrument to the block.

        A note that starts before this block and is still ringing has samples in
        it, so each event is placed by its note-local start: a step's note is
        rendered across as many blocks as its duration covers, each block asking
        only for its own slice. Nothing is queued between blocks — the grid is
        the queue — so there is no voice state to fall out of step.
        """
        if frames <= 0 or self.bpm <= 0:
            return
        self._render_preview(outdata, g0, frames)
        if not any(s for inst in self.instruments for s in inst.steps):
            return
        step = self.step_frames()
        anchor = self.grid_anchor or 0
        block_end = g0 + frames
        # a note can sustain across the whole pattern, so scan back a full loop of
        # steps: any note still ringing at this block started within that window
        first = max(0, (g0 - anchor) // step - STEPS)
        last = (block_end - anchor) // step
        for s_idx in range(first, last + 1):
            start = anchor + s_idx * step
            if start >= block_end:
                continue
            step_no = s_idx % STEPS
            for inst in self.instruments:
                if inst.muted or not inst.steps[step_no]:
                    continue
                note_len = step * self._sustain_steps(inst, step_no)
                n0 = max(0, g0 - start)
                n1 = min(note_len, block_end - start)
                if n0 >= n1:
                    continue
                ev = inst.steps[step_no]
                seg = render_event(inst.kind, ev, n0, n1, note_len, SR)
                if not len(seg):
                    continue
                at = (start + n0) - g0
                out = outdata[at:at + len(seg)]
                out += (seg * inst.level * self.inst_master)[:, None]

    # ---------------- instrument editing ----------------

    def _render_preview(self, outdata, g0: int, frames: int):
        """Play the one-shot auditions (editor SPACE, LPD8 pad hits) off the clock.

        A list, because a pad can be hit while an audition is still ringing, and
        several pads at once. Each entry is (kind, event, start frame, length);
        finished ones are dropped, future ones are kept for a later block.
        """
        if not self.previews:
            return
        still = []
        for kind, ev, start, note_len in self.previews:
            n0 = max(0, g0 - start)
            n1 = min(note_len, g0 + frames - start)
            if n0 >= n1:
                if g0 - start < note_len:
                    still.append((kind, ev, start, note_len))   # not started yet
                continue
            seg = render_event(kind, ev, n0, n1, note_len, SR)
            if len(seg):
                at = (start + n0) - g0
                out = outdata[at:at + len(seg)]
                out += (seg * self.inst_master)[:, None]
            if n1 < note_len:
                still.append((kind, ev, start, note_len))       # still ringing
        self.previews = still

    def _render_pad_hits(self, g0: int, frames: int) -> np.ndarray:
        """Render recorded LPD8 hits into this block; return the samples.

        The --pad-record twin of _render_preview: each hit is a one-shot
        (voice, start, length) rendered statelessly per block, exactly like a
        preview — but the samples go to the output *and*, while a track is
        REC/OVERDUB, into its buffer: the same two destinations the lead voice
        gets. Finished hits are dropped, ringing ones kept for a later block.
        """
        if not self.pad_hits:
            return np.zeros(frames, dtype=np.float32)
        block = np.zeros(frames, dtype=np.float32)
        still = []
        for voice, start, note_len in self.pad_hits:
            n0 = max(0, g0 - start)
            n1 = min(note_len, g0 + frames - start)
            if n0 >= n1:
                if g0 - start < note_len:
                    still.append((voice, start, note_len))   # not started yet
                continue
            seg = render_event("drums", 1 << voice, n0, n1, note_len, SR)
            if len(seg):
                at = (start + n0) - g0
                block[at:at + len(seg)] += seg
            if n1 < note_len:
                still.append((voice, start, note_len))       # still ringing
        self.pad_hits = still
        # inst_master scales the hit for both monitoring and recording, so what
        # gets written into a take matches what is heard while it is played
        return (block * self.inst_master).astype(np.float32)

    def _render_lead(self, g0: int, frames: int) -> np.ndarray:
        """Render every sounding lead voice into this block; return the samples.

        Drains the note-on/note-off queues the MIDI thread fills, then renders
        each live voice's slice for [g0, g0+frames). The returned mono block is
        added to the output and, while a track is recording, into its buffer.
        Voices are the one piece of state the MIDI layer keeps; the rendering
        itself stays stateless, exactly like the instruments.
        """
        # Drain the MIDI thread's queue in arrival order. Plain list append/rebind
        # is atomic under the GIL and only the callback ever drains it, so this
        # needs no lock against the audio thread. Order matters: a fast tap
        # (on-then-off in one window) ends the new voice, and a retrigger that
        # lands as off-then-on ends the old voice before the new one starts —
        # both fall out of applying events in the order they actually arrived.
        pending = self.lead_pending
        self.lead_pending = []
        for ev in pending:
            if ev[0] == "on":
                self.lead[ev[1]] = [g0, ev[2], None]   # a retrigger resets the voice
            else:
                v = self.lead.get(ev[1])
                if v is not None and v[2] is None:
                    v[2] = g0
        if self.lead_panic:
            for v in self.lead.values():
                if v[2] is None:
                    v[2] = g0
            self.lead_panic = False

        block = np.zeros(frames, dtype=np.float32)
        if not self.lead:
            return block
        # sustained voices ring while the key is held (note_len None = no release
        # fade, no cull); piano-like voices keep a finite tail and are dropped
        # once it has elapsed. The release fade length must match render_lead's.
        sustain = self.lead_voice in SUSTAINED_VOICES
        rel = int(SR * VOICE_RELEASE[self.lead_voice])
        for note in list(self.lead.keys()):
            start, vel, end = self.lead[note]
            if end is not None:
                note_len = (end - start) + rel
            elif sustain:
                note_len = None            # key still down: ring until released
            else:
                note_len = int(SR * LEAD_TAIL)
            n0 = max(0, g0 - start)
            n1 = (g0 + frames - start) if note_len is None \
                else min(note_len, g0 + frames - start)
            if n0 >= n1:
                # finished (or never started): drop the voice once it is done
                if note_len is not None and g0 - start >= note_len:
                    del self.lead[note]
                continue
            seg = render_lead(note, vel, n0, n1, note_len, SR, self.lead_voice)
            if len(seg):
                at = (start + n0) - g0
                block[at:at + len(seg)] += seg
        # --lead scales the voice for both monitoring and recording, so what gets
        # written into a take matches what is heard while it is played
        return (block * self.lead_level).astype(np.float32)

    def _render_inst_voices(self, g0: int, frames: int) -> np.ndarray:
        """Render held chord/bass voices from a controller into this block.

        The recorded-path twin of the lead voices: the MIDI thread queues note
        on/off events, this drains them in arrival order and renders each
        sounding voice's slice with the instrument's own timbre (render_event),
        so a chord played on the LPK25 sounds like the CHORDS editor, not like
        the lead voice. The block joins rec_src — heard live and written into
        whatever track is REC/OVERDUB — exactly like the lead and the pad hits.
        """
        # Drain the queue the same way _render_lead does: a fast tap ends the
        # new voice, an off-then-on retrigger ends the old before the new starts.
        pending = self.inst_pending
        self.inst_pending = []
        for ev in pending:
            if ev[0] == "on":
                _, note, kind, event, vel = ev
                self.inst_voices[note] = [kind, event, g0, vel, None]
            else:
                v = self.inst_voices.get(ev[1])
                if v is not None and v[4] is None:
                    v[4] = g0
        if self.inst_panic:
            for v in self.inst_voices.values():
                if v[4] is None:
                    v[4] = g0
            self.inst_panic = False

        block = np.zeros(frames, dtype=np.float32)
        if not self.inst_voices:
            return block
        rel = int(SR * INST_RELEASE)
        for note in list(self.inst_voices.keys()):
            kind, event, start, vel, end = self.inst_voices[note]
            if end is not None:
                note_len = (end - start) + rel
            else:
                note_len = None            # key still down: ring until released
            n0 = max(0, g0 - start)
            n1 = (g0 + frames - start) if note_len is None \
                else min(note_len, g0 + frames - start)
            if n0 >= n1:
                # finished (or never started): drop the voice once it is done
                if note_len is not None and g0 - start >= note_len:
                    del self.inst_voices[note]
                continue
            # render_event wants a finite note_len; while the key is down use one
            # far beyond any block so its release fade never engages early — the
            # instrument's own decay envelope is what shapes a held note
            nl = note_len if note_len is not None else (g0 + frames - start) + SR
            # a gentle velocity curve keeps a soft key audible while still letting
            # a hard key speak; the pattern itself is velocity-free, so this only
            # affects the live voice
            v = 0.4 + 0.6 * (vel / 127.0)
            seg = render_event(kind, event, n0, n1, nl, SR)
            if len(seg):
                at = (start + n0) - g0
                block[at:at + len(seg)] += seg * v
        # inst_master scales the voice for both monitoring and recording, so what
        # gets written into a take matches what is heard while it is played
        return (block * self.inst_master).astype(np.float32)

    def cur_instrument(self) -> Instrument | None:
        return {"CHORDS": self.chords, "BASS": self.bass,
                "DRUMS": self.drums}.get(self.mode)

    def cycle_mode(self, back: bool = False):
        i = MODES.index(self.mode)
        self.mode = MODES[(i - 1 if back else i + 1) % len(MODES)]
        if self.mode == "LOOP":
            self.note("loop mode — SPACE records")
        else:
            self.note(f"{self.mode.lower()} editor — arrows move the step, "
                      f"keys write notes")

    def move_cursor(self, delta: int):
        self.cursor = (self.cursor + delta) % STEPS

    def key_label(self) -> str:
        return NOTE_NAMES[self.key_root % 12]

    def set_key_root(self, pc: int):
        self.key_root = pc % 12
        self.note(f"key of {self.key_label()} major")

    def place_chord(self, degree: int, seventh: bool = False):
        with self.transport_lock:
            self._place_chord(degree, seventh)

    def _place_chord(self, degree: int, seventh: bool):
        """Write a diatonic triad (or 7th) from the key onto the cursor step."""
        self._ensure_anchor()
        interval, quality = MAJOR_TRIADS[degree % 7]
        root = 60 + self.key_root + interval
        self.chords.steps[self.cursor] = (root, quality, seventh)
        name = f"{NOTE_NAMES[(self.key_root + interval) % 12]}{QUALITY_SUFFIX[quality]}"
        if seventh:
            name += "7"
        self.note(f"step {self.cursor + 1}: {name}")
        self.advance_after_write()

    def place_bass(self, semitone: int):
        with self.transport_lock:
            self._place_bass(semitone)

    def _place_bass(self, semitone: int):
        self._ensure_anchor()
        root = 36 + self.key_root + semitone
        self.bass.steps[self.cursor] = root
        self.note(f"step {self.cursor + 1}: bass "
                  f"{NOTE_NAMES[(self.key_root + semitone) % 12]}"
                  f"{2 + (root // 12 - 3)}")
        self.advance_after_write()

    def place_drum(self, voice: int):
        with self.transport_lock:
            self._place_drum(voice)

    def _place_drum(self, voice: int):
        self._ensure_anchor()
        mask = int(self.drums.steps[self.cursor] or 0)
        self.drums.steps[self.cursor] = mask ^ (1 << voice)
        on = bool(self.drums.steps[self.cursor] & (1 << voice))
        self.note(f"step {self.cursor + 1}: {DRUM_VOICES[voice]} "
                  f"{'on' if on else 'off'}")
        self.advance_after_write()

    def clear_step(self):
        with self.transport_lock:
            inst = self.cur_instrument()
            if inst is None:
                return
            # drums are a bitmask, so "empty" is 0; notes are None
            inst.steps[self.cursor] = 0 if inst.kind == "drums" else None
        self.note(f"step {self.cursor + 1}: cleared")

    def advance_after_write(self):
        """Step forward after writing, so a run of notes is a run of keys."""
        self.cursor = (self.cursor + 1) % STEPS

    def _ensure_anchor(self):
        """Pin the instrument grid to a bar line the first time a note is written.

        Instruments and loops share one origin. If the first thing you build is a
        drum part, the grid has no anchor yet, and once a loop is recorded the
        anchor would appear and shift the instruments under you. So the first
        written note fixes it — at the most recent bar line, not the next one, so
        the pattern is audible immediately instead of waiting out a bar. Bar lines
        are the same lattice either way, so loops recorded later still line up.
        """
        if self.grid_anchor is None and self.grid_sync and self.bpm > 0:
            bar = self.bar_frames()
            g = self.grid
            self.grid_anchor = g - (g % bar)
            self.next_beat = max(self.next_beat, self.grid_anchor)

    def audition(self):
        """Play the cursor step now, without writing it to the pattern."""
        inst = self.cur_instrument()
        if inst is None:
            return
        with self.transport_lock:
            ev = inst.steps[self.cursor]
            if not ev:
                empty = True
            else:
                empty = False
                # start half a second out so the UI thread finishes this keypress
                # before the callback reaches the preview frame; 3 steps long
                self.previews.append((inst.kind, ev, self.grid + SR // 2,
                                      max(self.step_frames(), self.step_frames() * 3)))
        if empty:
            self.note(f"step {self.cursor + 1}: empty — nothing to play")

    def instrument_clear(self, inst: Instrument | None = None):
        inst = inst or self.cur_instrument()
        if inst is None:
            self.note("loop mode — nothing to clear")
            return
        with self.transport_lock:
            inst.clear()
        self.note(f"{inst.name} cleared")

    # ---------------- midi entry points ----------------
    # Called from the rtmidi reader thread (see MidiLink). The lead and instrument
    # methods only append to arrival-ordered queues, which the audio callback
    # drains — no lock. The pad methods call the same locked transport commands the
    # hotkeys do. The midi_* methods below are the routing layer: they decide
    # whether a message fills the open editor, joins the recorded path, or plays
    # the lead voice, so MidiLink stays a thin port-role dispatcher.

    def lead_on(self, note: int, vel: int):
        self.lead_pending.append(("on", int(note), int(vel)))

    def lead_off(self, note: int):
        self.lead_pending.append(("off", int(note)))

    def lead_panic_on(self):
        """All-sounds-off (CC 123): end every ringing voice at once."""
        self.lead_panic = True
        self.inst_panic = True

    def any_armed(self) -> bool:
        """Whether any track is currently writing (REC or OVERDUB).

        Read without the lock on purpose: it is a single attribute read per track
        (atomic under the GIL) and a momentarily stale answer only misroutes one
        note, which is harmless. Taking the lock here would stall the MIDI thread
        against the audio callback for no real gain.
        """
        return any(tr.state in (REC, OVERDUB) for tr in self.tracks)

    def midi_key_on(self, note: int, vel: int):
        """An LPK25 key press: fill the open editor, or play the lead voice.

        With the CHORDS or BASS editor open the key plays that instrument: the
        note becomes a held voice in the instrument's timbre (always audible, and
        written into a take when one is armed), and with no track armed it is also
        written at the cursor so the editor fills from the keyboard. In any other
        mode the key is the lead voice, as before.
        """
        if self.mode in ("CHORDS", "BASS"):
            pc = note % 12
            if self.mode == "CHORDS":
                degree = chord_degree_for_note(pc, self.key_root)
                interval, quality = MAJOR_TRIADS[degree % 7]
                event = (60 + self.key_root + interval, quality, False)
                kind = "chords"
            else:
                semitone = (pc - self.key_root) % 12
                event = 36 + self.key_root + semitone
                kind = "bass"
            # the live voice: always audible, recorded when a track is armed
            self.inst_pending.append(("on", int(note), kind, event, int(vel)))
            # the capture: the pattern when no track is armed, so a note is never
            # written to both the editor and the loop
            if not self.any_armed():
                if kind == "chords":
                    self.place_chord(degree)
                else:
                    self.place_bass(semitone)
        else:
            self.lead_on(note, vel)

    def midi_key_off(self, note: int):
        """An LPK25 key release: end whichever voice the press started.

        Both queues are offered the release and the one holding the note takes
        it; the other is a no-op. That keeps a note correct even if the mode or
        the armed state changed between press and release.
        """
        self.lead_off(note)
        self.inst_pending.append(("off", int(note)))

    def midi_pad_drum(self, voice: int):
        """An LPD8 drum pad: fill the DRUMS editor, or fire a one-shot fill.

        With the DRUMS editor open the pad toggles that voice at the cursor and
        rings a one-shot in the recorded path — heard live, and written into a
        take when one is armed. In any other mode the pad is the live one-shot
        fill it always was (pad_drum, honouring --pad-record).
        """
        if self.mode == "DRUMS":
            dur = int(SR * PAD_DRUM_LEN[voice])
            with self.transport_lock:
                # the one-shot joins the recorded path: always audible, recorded
                # when a track is armed (pad_hits is what _render_pad_hits reads)
                self.pad_hits.append((voice, self.grid, dur))
            if not self.any_armed():
                self.place_drum(voice)
        else:
            self.pad_drum(voice)

    def pad_drum(self, voice: int):
        """Fire a drum one-shot off the clock, like an editor audition."""
        dur = int(SR * PAD_DRUM_LEN[voice])
        with self.transport_lock:
            # start = the next block's first frame: the lock serialises this
            # append against the callback, so the hit always lands cleanly
            if self.pad_record:
                # --pad-record: the hit goes on the recorded path the callback
                # renders into the output *and* the take — not the monitor-only
                # preview list, which would be heard twice otherwise
                self.pad_hits.append((voice, self.grid, dur))
            else:
                self.previews.append(("drums", 1 << voice, self.grid, dur))

    def pad_transport(self, what: str):
        if what == "rec":
            self.toggle_space()
        elif what == "overdub":
            self.toggle_overdub()
        elif what == "mute":
            self.toggle_mute_all()

    # ---------------- transport commands ----------------

    def toggle_space(self):
        """The one-button looper cycle: record -> play -> overdub -> play."""
        with self.transport_lock:
            self._toggle_space()

    def _toggle_space(self):
        tr = self.track()
        if tr.state == IDLE:
            # No buffer wipe here on purpose. Playback only ever reads
            # buf[:length], the take writes its own region as it records, and
            # stop_recording zeroes the padding a rounded-up bar length adds —
            # so nothing unwritten can be heard. Wiping the whole allocation
            # costs ~4 ms at the default --max-loop, longer than one audio
            # block, and this runs under the transport lock the callback needs.
            tr.length = tr.write_pos = tr.passes = 0
            tr.peak = 0.0
            tr.muted = False
            tr.rec_grid = self.grid
            tr.state = REC
            self.note(f"{tr.name}: recording — press SPACE when the loop is done")
        elif tr.state == REC:
            self.stop_recording(tr)
        elif tr.state == PLAY:
            tr.state = OVERDUB
            self.note(f"{tr.name}: overdubbing — SPACE to drop back to play")
        else:  # OVERDUB
            tr.state = PLAY
            self.note(f"{tr.name}: overdub committed")

    def establish_pulse(self, tr: Track):
        """Fix where the downbeats are, the first time the player presses record.

        The moment of that first press is the pulse the player was aiming at, so
        bar lines are measured from it — not from frame 0, and not from wherever
        a later loop happened to start. Every take after it is placed against
        this same reference, which is what makes takes recorded at different
        moments land together.
        """
        self.grid_anchor = self.next_bar(tr.rec_grid)
        self.next_beat = max(self.next_beat, self.grid_anchor)

    def stop_recording(self, tr: Track):
        if tr.length < int(SR * 0.05):
            tr.reset()
            self.note(f"{tr.name}: take too short, discarded")
            return
        if self.grid_on():
            if self.grid_anchor is None:
                self.establish_pulse(tr)
            bar = self.bar_frames()
            # Two separate things have to be right for loops to line up, and
            # snapping the length alone only fixes one of them:
            #   * the length must be a whole number of bars, or the loop slides
            #     against the click by the remainder every single cycle;
            #   * the take must *start* on a bar line, or it sits permanently
            #     between beats no matter how clean its length is.
            take = tr.length
            bars = max(1, round(take / bar))
            # A take that filled the buffer is the exception: rounding it up
            # would run past the end of the allocation, and clamping the result
            # to capacity afterwards would leave a length that is not a whole
            # number of bars — a loop stuck off-grid forever. Round down instead,
            # which trims the tail and keeps the loop locked.
            bars = min(bars, max(1, self.capacity // bar))
            tr.length = bars * bar
            # Rounding up promises silence at the end of the loop, so make it
            # silence rather than trusting whatever the buffer happens to hold:
            # only the region this take wrote is known to be clean.
            if tr.length > take:
                tr.buf[take:tr.length] = 0.0
            # A silent count-in would push the playing off the bar line, so the
            # first sound becomes buffer index 0. Done after padding: rolling the
            # padded buffer moves the leading silence to the end, which is where
            # a loop's tail silence belongs.
            self.trim_leading(tr)
            # enter on the next bar line, not the instant the button was let go
            tr.origin = self.next_bar(self.grid)
            self.note(f"{tr.name}: {tr.seconds:.2f}s = {bars} "
                      f"bar{'s' if bars != 1 else ''}, on the grid")
        else:
            # --no-grid: keep the take exactly as played, length and start
            self.trim_leading(tr)
            tr.origin = self.grid
            self.note(f"{tr.name}: loop is {tr.seconds:.2f}s — playing")
        tr.write_pos = 0
        tr.state = PLAY

    def trim_leading(self, tr: Track, thresh: float = 0.02):
        """Slide a take to the front so a silent count-in does not shift the loop."""
        n = tr.length
        if n < 32 or n > self.capacity // 2:
            return
        seg = tr.buf[:n, 0]
        above = np.abs(seg) > thresh
        if not above.any():
            return
        start = int(np.argmax(above))
        if start == 0 or start > n // 2:
            return
        tr.buf[:n] = np.roll(tr.buf[:n], -start, axis=0)

    def toggle_overdub(self):
        with self.transport_lock:
            self._toggle_overdub()

    def _toggle_overdub(self):
        tr = self.track()
        if tr.state == OVERDUB:
            tr.state = PLAY
            self.note(f"{tr.name}: overdub committed")
        elif tr.state == PLAY:
            tr.state = OVERDUB
            self.note(f"{tr.name}: overdubbing")
        elif tr.state == IDLE and tr.length > 0:
            tr.state = OVERDUB
            self.note(f"{tr.name}: overdubbing the stored take")
        else:
            self.note(f"{tr.name}: nothing to overdub yet")

    def stop(self):
        with self.transport_lock:
            self._stop()

    def _stop(self):
        tr = self.track()
        if tr.state == REC:
            self.stop_recording(tr)
        elif tr.state in (PLAY, OVERDUB):
            tr.state = IDLE
            self.note(f"{tr.name}: stopped ({tr.seconds:.2f}s kept)")
        else:
            self.note(f"{tr.name}: already stopped")

    def clear(self, tr: Track | None = None):
        with self.transport_lock:
            tr = tr or self.track()
            tr.reset()
        self.note(f"{tr.name}: cleared")

    def clear_all(self):
        with self.transport_lock:
            self._clear_all()

    def _clear_all(self):
        for t in self.tracks:
            t.reset()
        self.mute_snapshot = None
        self.note("all tracks cleared")

    def toggle_mute_all(self):
        """`A`: silence everything, and put the mix back exactly as it was.

        Restoring the snapshot rather than just unmuting matters: if B and D were
        already muted before the panic-silence, a plain unmute-all would turn
        them back on too.
        """
        if self.mute_snapshot is None:
            self.mute_snapshot = [t.muted for t in self.tracks]
            for t in self.tracks:
                t.muted = True
            self.note("all tracks muted — A brings the mix back")
        else:
            was = self.mute_snapshot
            self.mute_snapshot = None
            for t, m in zip(self.tracks, was):
                t.muted = m
            n = sum(was)
            self.note(f"mix restored ({n} still muted)" if n else "mix restored")

    def unmute_all(self):
        for t in self.tracks:
            t.muted = False
        self.mute_snapshot = None
        self.note("all tracks unmuted")

    def export(self):
        tr = self.track()
        if tr.length == 0:
            self.note(f"{tr.name}: nothing recorded")
            return
        # Copy under the lock, write the file outside it: holding the transport
        # across a disk write would stall the audio callback for as long as the
        # filesystem takes, which is an xrun.
        with self.transport_lock:
            if tr.length == 0:
                self.note(f"{tr.name}: nothing recorded")
                return
            data = tr.buf[:tr.length].copy()
            seconds = tr.seconds
        os.makedirs(self.args.outdir, exist_ok=True)
        stamp = time.strftime("%Y%m%d-%H%M%S")
        path = os.path.join(self.args.outdir, f"take-{tr.name}-{stamp}.wav")
        peak = float(np.max(np.abs(data))) or 1.0
        pcm = np.clip(data / max(peak, 1.0), -1.0, 1.0)
        pcm = (pcm * 32767.0).astype("<i2")
        with wave.open(path, "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes(pcm.tobytes())
        self.note(f"saved {path}  ({seconds:.2f}s, peak {20*math.log10(peak):+.1f} dBFS)")

    def toggle_beat_view(self):
        self.show_beats = not self.show_beats
        self.note(f"beat view {'on' if self.show_beats else 'off'}")

    def cycle_lead_voice(self):
        """V: step the LPK25 lead voice to the next timbre (see LEAD_VOICES)."""
        i = LEAD_VOICES.index(self.lead_voice)
        self.lead_voice = LEAD_VOICES[(i + 1) % len(LEAD_VOICES)]
        self.note(f"lead voice: {self.lead_voice}")

    def beat_row(self, tr: Track, width: int) -> str:
        """Draw a loop as a row of beats, one column per beat.

        Loudness of each beat chooses the glyph, downbeats are drawn green and
        bars are separated by a dim rule, and the beat currently sounding is
        inverted so the loop's position is visible at a glance. When a loop has
        more beats than the terminal can hold, each column covers several beats
        and shows the loudest of them instead of overflowing the line.
        """
        if tr.length <= 0 or width < 3:
            return ""
        beat = self.beat_frames()
        nbeats = max(1, int(round(tr.length / beat)))
        step = max(1, math.ceil(nbeats / width))
        ncols = math.ceil(nbeats / step)
        one = step == 1
        # bar rules only fit in the one-beat-per-column case; drop them before
        # dropping beats, since the beats are what this view is for
        seps = (nbeats - 1) // self.beats_per_bar if one else 0
        if nbeats + seps > width:
            seps = 0

        playhead = None
        if tr.state in (PLAY, OVERDUB) and self.grid >= tr.origin:
            cur = ((self.grid - tr.origin) % tr.length) // beat
            playhead = cur // step

        cells: list[str] = []
        for j in range(ncols):
            b0 = j * step
            b1 = min(nbeats, b0 + step)
            seg = tr.buf[b0 * beat:min(tr.length, b1 * beat), 0]
            level = float(np.max(np.abs(seg))) if len(seg) else 0.0
            if level <= 0.02:
                glyph, color = "·", FG["gray"]
            else:
                idx = min(len(BARS) - 1, max(1, int(round(level * (len(BARS) - 1)))))
                glyph = BARS[idx]
                downbeat = one and b0 % self.beats_per_bar == 0
                color = FG["green"] if downbeat else FG["cyan"]
            if tr.muted:
                color = FG["gray"]
            if j == playhead:
                color = INV + color
            cells.append(f"{color}{glyph}{RESET}")
            if seps and (b0 + step) % self.beats_per_bar == 0 and j != ncols - 1:
                cells.append(f"{FG['gray']}│{RESET}")
        return "".join(cells)

    def tap(self):
        now = time.time()
        self.tap_times = [t for t in self.tap_times if now - t < 2.5]
        self.tap_times.append(now)
        if len(self.tap_times) < 2:
            self.note("tap tempo: keep tapping")
            return
        gaps = np.diff(self.tap_times)
        self.bpm = float(np.clip(60.0 / np.mean(gaps), 20.0, 300.0))
        self.note(f"tempo {self.bpm:.1f} BPM")


# --------------------------------------------------------------------------
# midi — the Akai LPK25 keyboard and LPD8 pad controller
# --------------------------------------------------------------------------

class MidiLink:
    """Reads the Akai gear and feeds the engine.

    Two rtmidi inputs, one per role, so a message is routed by which port it
    arrived on rather than by its number: an LPK25 key in the pad range must not
    be mistaken for a pad hit. rtmidi delivers messages on its own thread; the
    lead methods only fill queues the audio callback drains, and the transport
    pads call the same locked commands the hotkeys do, so nothing here ever takes
    the transport lock against the callback except those deliberate commands.

    Ports are matched by a substring of their name (case-insensitive). If a port
    matches both roles the keyboard wins, so a message is never delivered twice.
    """

    def __init__(self, eng: "Engine", args):
        self.eng = eng
        self.args = args
        self.key_in = None
        self.pad_in = None
        self._rs = {"key": 0x90, "pad": 0x90}   # running-status memory per role
        self._seen_unmapped: set = set()

    def open(self) -> bool:
        try:
            import rtmidi
        except ImportError:
            self.eng.midi_label = "rtmidi missing"
            return False
        key_sub = (getattr(self.args, "midi_keyboard", "") or "").lower()
        pad_sub = (getattr(self.args, "midi_pads", "") or "").lower()

        probe = rtmidi.MidiIn()
        ports = [(i, probe.get_port_name(i))
                 for i in range(probe.get_port_count())]
        del probe

        key_idx = [i for i, n in ports if key_sub and key_sub in n.lower()]
        pad_idx = [i for i, n in ports
                   if pad_sub and pad_sub in n.lower() and i not in key_idx]

        parts = []
        if key_idx:
            self.key_in = rtmidi.MidiIn()
            self.key_in.set_callback(self._on_key)
            for i in key_idx:
                self.key_in.open_port(i)
            parts.append("key")
        if pad_idx:
            self.pad_in = rtmidi.MidiIn()
            self.pad_in.set_callback(self._on_pad)
            for i in pad_idx:
                self.pad_in.open_port(i)
            parts.append("pad")

        self.eng.midi_label = "+".join(parts) if parts else "no midi"
        return True

    def close(self):
        for inp in (self.key_in, self.pad_in):
            if inp is not None:
                try:
                    inp.cancel_callback()
                    inp.close_port()
                except Exception:
                    pass
        self.key_in = self.pad_in = None

    # rtmidi calls back as func(((message, delta), data)); message is a list of
    # bytes. The data argument is the role, so one handler serves both ports.
    def _on_key(self, msg_tuple, data):
        self._dispatch(msg_tuple[0], "key")

    def _on_pad(self, msg_tuple, data):
        self._dispatch(msg_tuple[0], "pad")

    def _dispatch(self, msg, role):
        if not msg or len(msg) < 3:
            return
        status = msg[0]
        if status & 0x80:
            self._rs[role] = status
        else:
            status = self._rs[role]        # running status: data-only message
        hi = status & 0xF0
        note = msg[1]
        vel = msg[2]
        if hi == 0x90 and vel > 0:
            self._note_on(note, vel, role)
        elif hi == 0x80 or (hi == 0x90 and vel == 0):
            self._note_off(note, role)
        elif hi == 0xB0 and note == 123:  # all-sounds-off (panic)
            self.eng.lead_panic_on()

    def _note_on(self, note: int, vel: int, role: str):
        if role == "pad":
            entry = PAD_MAP.get(note)
            if entry is None:
                # report each unmapped pad note once, so its real number can be
                # discovered on this unit and mapped (or the port renamed)
                if note not in self._seen_unmapped:
                    self._seen_unmapped.add(note)
                    self.eng.note(f"pad note {note} unmapped — "
                                  f"LPD8 factory map is 36-43")
                return
            kind, what = entry
            if kind == "drum":
                self.eng.midi_pad_drum(what)
            else:
                self.eng.pad_transport(what)
        else:
            self.eng.midi_key_on(note, vel)

    def _note_off(self, note: int, role: str):
        # pads are one-shots and transport edge-triggers, so they have no sustain
        if role == "pad":
            return
        self.eng.midi_key_off(note)


# --------------------------------------------------------------------------
# terminal UI
# --------------------------------------------------------------------------

HELP = """
  SPACE rec/play/overdub   R overdub   S stop   M mute   A mute all   U unmute
  1-9 track   C clear   X clear all   E export   N monitor   B beats   ? help
  T tap tempo   K click   V lead voice   [ ] gain   , . output   Q quit

  TAB   LOOP / CHORDS / BASS / DRUMS editor   (shift-TAB back, ESC to LOOP)
  arrows move the step (up/down = a beat); the keys below write the note —
  or play it from the LPK25 / LPD8 while an editor is open (see MIDI below):
   CHORDS  1-7 triads in the key, 8-9 sevenths    BASS  a w s e d f t g y h u j
   DRUMS   k kick  s snare  h hat  o open hat  c clap
  Z clear step   X clear instrument   P key root   SPACE audition

  grid on: loops are whole bars from a bar line; the first SPACE sets the
  downbeats. --no-grid for free lengths.

  MIDI: LOOP mode — LPK25 keys are a live lead voice (velocity-sensitive; V
  cycles its timbre — piano/saw/square/ep/organ), LPD8 pads 1-5 fire
  kick/snare/hat/open/clap, pads 6-8 are rec/stop, overdub, mute-all.
  Open an editor and the controller plays it: LPK25 keys fill CHORDS/BASS at
  the cursor (play the chord root you want), LPD8 pads 1-5 fill DRUMS. With a
  track armed the same notes record into the take instead of the pattern.
  --pad-record also writes LOOP-mode pad fills into the recording track.
  --no-midi to disable, --list-midi to see port names.
"""


KEY_SEQ = {
    "[A": "up", "[B": "down", "[C": "right", "[D": "left",
    "[Z": "shift_tab",
    "OH": "home", "[H": "home", "[F": "end", "[1~": "home", "[4~": "end",
}
KEY_SHIFT_TAB = "shift_tab"


def handle_instrument_key(eng: Engine, key: str):
    """One keypress while an instrument editor is open."""
    inst = eng.cur_instrument()
    if inst is None:
        return
    k = key.lower()
    if key == "right":
        eng.move_cursor(1)
    elif key == "left":
        eng.move_cursor(-1)
    elif key == "up":
        eng.move_cursor(4)          # a beat at a time
    elif key == "down":
        eng.move_cursor(-4)
    elif key == "home":
        eng.cursor = 0
    elif key == "end":
        eng.cursor = STEPS - 1
    elif k == "z":
        eng.clear_step()
    elif k == "x":
        eng.instrument_clear()
    elif k == "p":
        eng.set_key_root(eng.key_root + 1)
    elif k == "m":
        inst.muted = not inst.muted
        eng.note(f"{inst.name} {'muted' if inst.muted else 'unmuted'}")
    elif key == "[":
        inst.level = max(0.0, inst.level - 0.1)
    elif key == "]":
        inst.level = min(2.0, inst.level + 0.1)
    elif key == " ":
        # space plays the step you are on, so you can audition without writing
        eng.audition()
    elif inst.kind == "chords" and k in "1234567":
        eng.place_chord(int(k) - 1)
    elif inst.kind == "chords" and k in "89":
        eng.place_chord(int(k) - 1 + 7)
    elif inst.kind == "bass" and k in BASS_KEYS:
        eng.place_bass(BASS_KEYS[k])
    elif inst.kind == "drums" and k in DRUM_KEYS:
        eng.place_drum(DRUM_KEYS[k])


def meter(value: float, width: int = 12) -> str:
    v = max(0.0, min(1.0, value))
    filled = int(round(v * width))
    return "█" * filled + "░" * (width - filled)


def spark(values: list[float], width: int = 16) -> str:
    vals = values[-width:]
    peak = max(vals) if vals else 0.0
    if peak <= 1e-6:
        return BARS[0] * width
    out = []
    for v in vals:
        idx = int(round((v / peak) * (len(BARS) - 1)))
        out.append(BARS[max(0, min(len(BARS) - 1, idx))])
    return "".join(out)


def chord_name(ev) -> str:
    if not ev:
        return ""
    root, quality = ev[0], ev[1]
    name = NOTE_NAMES[root % 12] + QUALITY_SUFFIX.get(quality, "")
    if len(ev) > 2 and ev[2]:
        name += "7"
    return name


def instrument_panel(eng: Engine, cols: int) -> list[str]:
    """The step editor for the current instrument mode.

    One row of 16 steps with a bar rule every four (one beat), the playhead
    inverted and the editor cursor underlined. Chords get a wider cell so the
    names fit; drums get one row per voice.
    """
    inst = eng.cur_instrument()
    if inst is None:
        return []
    play = eng.step_at(eng.grid)
    head = f"{BOLD}{FG['magenta']}{eng.mode}{RESET}"
    if inst.muted:
        head += f"  {FG['red']}MUTED{RESET}"
    if inst.kind in ("chords", "bass"):
        head += f"  key {BOLD}{eng.key_label()}{RESET}"
    out = [head]

    def cell(text: str, j: int, width: int, on: bool, downbeat: bool) -> str:
        text = text[:width].ljust(width)
        if j == play:
            return INV + (FG["green"] if downbeat else FG["cyan"]) + text + RESET
        if j == eng.cursor:
            # underline marks where the next key lands
            return (FG["yellow"] if on else FG["gray"]) + "\x1b[4m" + text + RESET
        if on:
            return (FG["green"] if downbeat else FG["cyan"]) + text + RESET
        return FG["gray"] + text + RESET

    def ruler(cell_for) -> str:
        parts = []
        for j in range(STEPS):
            if j and j % 4 == 0:
                parts.append(FG["gray"] + "|" + RESET)
            parts.append(cell_for(j))
        return "".join(parts)

    if inst.kind == "drums":
        for vi, voice in enumerate(DRUM_VOICES):
            def cf(j, vi=vi):
                on = bool((inst.steps[j] or 0) & (1 << vi))
                return cell(DRUM_GLYPH[vi] if on else "·", j, 2, on, j % 4 == 0)
            out.append(f"  {voice:<8}" + ruler(cf))
        return out

    width = 4 if cols >= 70 else 2
    if inst.kind == "chords":
        def text_for(j):
            return chord_name(inst.steps[j]) or "·"
    else:
        def text_for(j):
            m = inst.steps[j]
            return (NOTE_NAMES[m % 12] + str(m // 12 - 1)) if m is not None else "·"
    out.append(f"  key {eng.key_label():<3}" + ruler(
        lambda j: cell(text_for(j), j, width, inst.steps[j] is not None, j % 4 == 0)))
    return out


def render(eng: Engine, cols: int, rows: int, show_help: bool) -> str:
    now = time.time()
    lines: list[str] = []
    push = lines.append
    # a pty with no window size reports 0 columns; do not draw empty rules
    RULE = FG["gray"] + "─" * (min(cols, 72) if cols >= 20 else 72) + RESET

    elapsed = now - eng.started
    push(f"\x1b[2J\x1b[H{BOLD} LOOPER{RESET}  {os.uname().nodename}"
         f"  {SR} Hz  block {eng.blocksize}  {len(eng.tracks)} tracks"
         f"  {elapsed:6.1f}s")
    push(RULE)

    for i, tr in enumerate(eng.tracks):
        cur = "\x1b[7m" if i == eng.sel else ""
        col = STATE_COLOR[tr.state]
        glyph = STATE_GLYPH[tr.state]
        if tr.muted and tr.state in (PLAY, OVERDUB):
            glyph = "✕"
        status = tr.state + ("  MUTED" if tr.muted else "")
        tail = ""
        if tr.state in (PLAY, OVERDUB):
            # a whole-bar length is what makes a loop stay locked to the click,
            # so show the bar count and flag the ones that are not
            if eng.grid_on() and tr.length % eng.bar_frames() == 0:
                n = tr.length // eng.bar_frames()
                tail = f"{n} bar" + ("s" if n != 1 else "")
            elif eng.grid_on():
                tail = f"pass {tr.passes}  off-grid"
            else:
                tail = f"pass {tr.passes}"
            if eng.grid < tr.origin:
                tail = f"enters in {(tr.origin - eng.grid) / SR:.1f}s"
        elif tr.state == REC:
            tail = "recording…"
        elif tr.length:
            tail = "stored"
        strip = ""
        if eng.show_beats and tr.length and tr.state != REC:
            # the row prefix is 46 columns wide, so the beats get whatever the
            # terminal has left — capped so a wide window is not a wall of beats
            beat_w = max(4, min((cols - 50) if cols >= 20 else 30, 60))
            strip = eng.beat_row(tr, beat_w)
        if not strip:
            strip = f"{FG['gray']}{meter(tr.peak)}{RESET}"
        push(f"{cur}{glyph} {i+1}  {tr.name:<4}{col}{status:<12}{RESET}"
             f"{BOLD}{tr.seconds:6.2f}s{RESET}  {tail:<16}  {strip}")

    push(RULE)
    if eng.mode != "LOOP":
        lines.extend(instrument_panel(eng, cols))
        push(RULE)
    db = 20 * math.log10(max(eng.in_peak, 1e-6))
    grid = (FG["green"] + "grid" + RESET) if eng.grid_on() \
        else FG["gray"] + "free" + RESET
    # midi: green when a device is actually connected, grey otherwise; a
    # yellow +rec suffix says the pads are being written into takes too
    midi_on = eng.midi_label in ("key", "pad", "key+pad")
    midi = (FG["green"] if midi_on else FG["gray"]) + \
        (eng.midi_label or "midi off") + RESET
    if eng.pad_record and eng.midi_label in ("pad", "key+pad"):
        midi += FG["yellow"] + "+rec" + RESET
    push(f" mic {FG['cyan']}{meter(eng.in_peak)}{RESET} {db:+6.1f} dBFS"
         f"  gain {eng.input_gain:4.2f}x"
         f"  out {eng.output_level:4.2f}x"
         f"  lead {FG['cyan']}{eng.lead_voice}{RESET}"
         f"  click {FG['yellow']}{('on ' if eng.metro_on else 'off')}{RESET} {eng.bpm:5.1f} BPM"
         f"  {grid}  midi {midi}")
    # a live mute-all is easy to forget about, so say so where it cannot be missed
    silenced = FG["red"] + "MIX SILENCED" + RESET if eng.mute_snapshot else ""
    push(f" input {spark(eng.history)}"
         f"   monitor {'on' if eng.monitor else 'off'}"
         f"   xruns {eng.xruns}"
         f"   {silenced}")

    # help must not be hidden behind a status message — pressing ? has to work
    if eng.message and now - eng.message_at < 6.0:
        push(f"\n {FG['magenta']}{eng.message}{RESET}")
    if show_help:
        # pushed as separate lines, not one blob: the clamp below counts lines to
        # decide what the terminal can hold, and HELP would count as a single one
        lines.extend(HELP.split("\n"))
    elif not (eng.message and now - eng.message_at < 6.0):
        if eng.mode == "LOOP":
            push(f"\n {FG['gray']}SPACE rec/play/overdub   R overdub   S stop   M mute"
                 f"   A mute all   C clear   E export   T tap   K click"
                 f"   B beats   TAB chords/bass/drums   ? help   Q quit{RESET}")
        else:
            hint = {
                "CHORDS": "1-7 triads   8-9 sevenths   or play LPK25",
                "BASS": "a w s e d f t g y h u j = C..B   or play LPK25",
                "DRUMS": "k kick  s snare  h hat  o open  c clap   or hit LPD8",
            }[eng.mode]
            push(f"\n {FG['gray']}{hint}   Z clear step   X clear all"
                 f"   P key   arrows move   SPACE audition   ESC loop   ? help{RESET}")

    # never print more than the terminal can hold, or the redraw starts scrolling.
    # a pty with no window size reports 0 rows, so only clamp a believable value
    if 8 <= rows < len(lines):
        del lines[rows:]
    return "\n".join(lines)


def list_midi():
    """Print the MIDI input ports, so the Akai gear can be found by name.

    This is the discovery tool for --midi-keyboard / --midi-pads: plug the gear
    in, run this, and copy the substring you want.
    """
    try:
        import rtmidi
    except ImportError:
        print("python-rtmidi is not installed — the looper will run without MIDI.",
              file=sys.stderr)
        print("install it with:  .venv/bin/pip install python-rtmidi", file=sys.stderr)
        return 1
    midiin = rtmidi.MidiIn()
    n = midiin.get_port_count()
    if not n:
        print("no MIDI input ports found — is the gear plugged in?")
        return 0
    for i in range(n):
        print(f"  {i}: {midiin.get_port_name(i)}")
    return 0


def capture_level(show=False, set_to=None):
    """Read or set the ALSA capture gain. Software gain cannot rescue an ADC
    that is already clipping, so this has to be right before the app starts."""
    import subprocess
    if set_to is not None:
        # `unmute` belongs here: the capture switch can be off on its own, and a
        # level change alone would leave the mic dead while looking configured.
        r = subprocess.run(["amixer", "-q", "-c", "0", "sset", "Capture",
                            f"{set_to},{set_to}", "unmute"],
                           capture_output=True, text=True)
        if r.returncode:
            print(f"amixer failed: {r.stderr.strip()}", file=sys.stderr)
            return 1
        print(f"capture set to {set_to}")
    r = subprocess.run(["amixer", "-c", "0", "sget", "Capture"],
                       capture_output=True, text=True)
    for line in r.stdout.splitlines():
        if line.strip().startswith("Front Left:"):
            print(f"capture level:{line.split(':',1)[1]}")
    return 0


def alsa_capture_level():
    """The ALSA hardware capture gain, or None if it cannot be read."""
    import re
    import subprocess
    try:
        out = subprocess.run(["amixer", "-c", "0", "sget", "Capture"],
                             capture_output=True, text=True, timeout=3).stdout
    except Exception:
        return None
    for line in out.splitlines():
        m = re.search(r"Front Left:\s*Capture\s+(\d+)", line)
        if m:
            return int(m.group(1))
    return None


def warn_if_clipping(device=None):
    """Warn before starting if the capture gain is set so high the ADC clips.

    Reading the samples is not enough on its own: PipeWire applies its own input
    gain *after* the converter, so a saturated mic still arrives as a quiet
    signal. The hardware control is the thing that actually has to be sane.
    """
    import subprocess

    level = alsa_capture_level()
    if level is not None and level > 40:
        print(f"\x1b[33mwarning: the ALSA capture gain is at {level}, which drives "
              f"the ADC to full scale from room noise.\x1b[0m")
        print("  the loop will crackle no matter what --gain says. fix the hardware:")
        print("    ./looper.py --set-capture 24")

    samples = []

    def cb(indata, frames, time_info, status):
        samples.append(float(np.max(np.abs(indata))))

    try:
        with sd.InputStream(samplerate=SR, blocksize=512, channels=1, device=device,
                            dtype="float32", latency="high", callback=cb):
            time.sleep(0.6)
    except Exception:
        return
    if not samples:
        return
    peak = max(samples[2:]) if len(samples) > 4 else max(samples)
    if peak > 0.95:
        print(f"\x1b[33mwarning: the mic is arriving pinned at full scale "
              f"(peak {peak:.2f}).\x1b[0m")
        print("  lower the capture gain, or unplug whatever is too loud.")
    elif peak < 0.0005:
        # a dead-silent mic is almost always a mute switch, not a gain problem —
        # the ALSA capture switch and PipeWire's source mute are two separate ones
        print(f"\x1b[33mwarning: the mic is silent (peak {peak:.4f}). "
              f"Nothing will be recorded.\x1b[0m")
        print("  check both mute switches before blaming the level:")
        print("    amixer -c 0 sset Capture 24,24 unmute")
        print("    pactl set-source-mute @DEFAULT_SOURCE@ 0")
    elif level is not None and peak < 0.003:
        print(f"\x1b[33mnote: the mic is arriving very quiet "
              f"(peak {peak:.4f}) — raise --gain or the capture level.\x1b[0m")


def draw(text: str):
    """Write a frame without ever taking the app down over a terminal hiccup.

    O_NONBLOCK must not be set on the terminal: stdin and stdout share one open
    file description, so a non-blocking stdin makes stdout writes raise
    BlockingIOError. select() already tells us when a read will not block.
    """
    try:
        sys.stdout.write(text)
        sys.stdout.flush()
    except (OSError, ValueError):
        pass


def main():
    ap = argparse.ArgumentParser(description="mic-driven live loop station")
    ap.add_argument("--tracks", type=int, default=4, help="number of loop tracks (1-9)")
    ap.add_argument("--samplerate", type=int, default=48000)
    ap.add_argument("--blocksize", type=int, default=128,
                    help="latency in frames (128 measured ~37 ms round trip on this box)")
    ap.add_argument("--max-loop", type=float, default=45.0, help="longest loop, seconds")
    ap.add_argument("--gain", type=float, default=2.0,
                    help="input gain (software; fix the ADC level first)")
    ap.add_argument("--output", type=float, default=1.0, help="output level")
    ap.add_argument("--inst", type=float, default=0.8,
                    help="chord/bass/drum instrument level")
    ap.add_argument("--lead", type=float, default=1.0,
                     help="live lead voice level (LPK25 keys)")
    ap.add_argument("--lead-voice", choices=LEAD_VOICES, default="piano",
                     help="timbre of the live lead voice (V cycles it at "
                          "runtime): piano | saw | square | ep | organ")
    ap.add_argument("--pad-record", action="store_true",
                    help="LPD8 drum pads are written into the REC/OVERDUB track "
                         "too, not just heard live (default: live-only fills)")
    ap.add_argument("--no-midi", action="store_true", help="disable MIDI input")
    ap.add_argument("--midi-keyboard", default="lpk25", metavar="NAME",
                     help="substring of the MIDI keyboard port name (default lpk25)")
    ap.add_argument("--midi-pads", default="lpd8", metavar="NAME",
                     help="substring of the MIDI pad controller port name (default lpd8)")
    ap.add_argument("--monitor", action="store_true", help="hear the mic from the start")
    ap.add_argument("--bpm", type=float, default=90.0)
    ap.add_argument("--click", action="store_true", help="metronome on at start")
    ap.add_argument("--grid", action=argparse.BooleanOptionalAction, default=True,
                    help="lock every loop to the bar grid: whole-bar lengths and "
                         "entry on a bar line, so takes started at any moment "
                         "stay in time with each other and with the click "
                         "(--no-grid for free lengths)")
    ap.add_argument("--outdir", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "takes"))
    ap.add_argument("--input", help="substring of the capture device name")
    ap.add_argument("--output-device", help="substring of the playback device name")
    ap.add_argument("--raw-hw", action="store_true",
                    help="skip PipeWire and use the raw ALSA hardware device "
                         "(lower latency, but nothing else can use audio)")
    ap.add_argument("--list", action="store_true", help="list audio devices and exit")
    ap.add_argument("--list-midi", action="store_true",
                    help="list MIDI input ports and exit")
    ap.add_argument("--show-capture", action="store_true",
                    help="print the ALSA capture gain and exit")
    ap.add_argument("--set-capture", type=int, metavar="0-63",
                    help="set the ALSA capture gain and exit (24 measured best here)")
    args = ap.parse_args()

    if args.list:
        print(sd.query_devices())
        return 0
    if args.list_midi:
        return list_midi()
    if args.show_capture:
        return capture_level(show=True)
    if args.set_capture is not None:
        return capture_level(set_to=args.set_capture)

    if not os.isatty(sys.stdin.fileno()):
        print("this needs a real terminal — the hotkeys read the keyboard raw.",
              file=sys.stderr)
        print("run it from a terminal window, not from a pipe or a background job.",
              file=sys.stderr)
        print("(--list, --list-midi, --show-capture and --set-capture work "
              "without one)", file=sys.stderr)
        return 2

    args.tracks = max(1, min(9, args.tracks))

    # Prefer the PipeWire ALSA device: hitting hw:0,0 directly takes the sound
    # card away from PipeWire, which starves every other app and starves us too.
    in_dev = out_dev = None
    if not args.raw_hw:
        for i, d in enumerate(sd.query_devices()):
            if d["name"].lower() == "pipewire":
                if d["max_input_channels"]:
                    in_dev = i
                if d["max_output_channels"]:
                    out_dev = i
                break
    if args.input or args.output_device:
        for i, d in enumerate(sd.query_devices()):
            if args.input and d["max_input_channels"] and args.input.lower() in d["name"].lower():
                in_dev = i
            if args.output_device and d["max_output_channels"] and \
                    args.output_device.lower() in d["name"].lower():
                out_dev = i

    global ENGINE
    eng = ENGINE = Engine(args)
    warn_if_clipping(in_dev)

    try:
        stream = sd.Stream(
            samplerate=SR, blocksize=args.blocksize,
            channels=(1, 2),
            device=(in_dev, out_dev),
            dtype="float32",
            latency="low",
            callback=eng.callback,
        )
    except Exception as exc:  # pragma: no cover
        print(f"could not open the audio stream: {exc}", file=sys.stderr)
        print("try --list to see devices, then --input/--output-device", file=sys.stderr)
        return 1

    # MIDI is optional: if rtmidi or the gear is missing the looper still runs,
    # it just has no keyboard or pads. Open it after the audio stream so a MIDI
    # failure can never take the audio down with it. The confirmation note is
    # held back until after the SPACE hint below — eng.note is a single slot,
    # so setting it here would be overwritten before the first draw. With no
    # gear the SPACE hint wins instead; the status line carries "no midi"
    # permanently, so nothing is lost by not nagging about it at startup.
    midi = None
    midi_note = ""
    if not args.no_midi:
        midi = MidiLink(eng, args)
        midi.open()
        if eng.midi_label in ("key", "pad", "key+pad"):
            pads_word = ("LPD8 pads record too"
                         if args.pad_record and
                         eng.midi_label in ("pad", "key+pad")
                         else "LPD8 pads fire")
            midi_note = (f"MIDI: {eng.midi_label} — LPK25 plays lead, {pads_word}"
                         "; open an editor to play it")

    fd = sys.stdin.fileno()
    old_term = termios.tcgetattr(fd)

    stop = {"flag": False}

    def cleanup(*_):
        stop["flag"] = True

    signal.signal(signal.SIGINT, cleanup)
    signal.signal(signal.SIGTERM, cleanup)

    show_help = False
    tty.setcbreak(fd)
    last_draw = 0.0
    history_t = 0.0

    with stream:
        eng.note("SPACE to start a loop — press SPACE again to make it loop")
        if midi_note:
            # gear is connected: its note wins over the SPACE hint for the first
            # 6 s; the help (?) and the status line keep both facts available
            eng.note(midi_note)
        try:
            while not stop["flag"]:
                now = time.time()
                if now - history_t > 0.12:
                    eng.history.append(eng.in_rms)
                    eng.history = eng.history[-24:]
                    history_t = now

                if select.select([fd], [], [], 0.03)[0]:
                    try:
                        key = os.read(fd, 1).decode(errors="ignore")
                    except OSError:
                        key = ""
                    # arrows and shift-TAB arrive as ESC-prefixed sequences; grab
                    # the rest of the sequence so the byte after ESC is not
                    # mistaken for a plain keypress
                    if key == "\x1b":
                        seq = ""
                        while select.select([fd], [], [], 0.01)[0] and len(seq) < 8:
                            seq += os.read(fd, 1).decode(errors="ignore")
                        key = KEY_SEQ.get(seq, "\x1b" if not seq else "")
                    # the help prints the map in upper case, so accept either
                    # shift state — shift+letter used to do nothing at all
                    if key in ("q", "\x03", "\x04"):
                        stop["flag"] = True
                    elif key in ("\t",):
                        eng.cycle_mode()
                    elif key == KEY_SHIFT_TAB:
                        eng.cycle_mode(back=True)
                    elif key == "\x1b":
                        if eng.mode != "LOOP":
                            eng.mode = "LOOP"
                            eng.note("loop mode — SPACE records")
                    elif key == "?":
                        show_help = not show_help
                    elif eng.mode != "LOOP":
                        handle_instrument_key(eng, key)
                    elif key == " ":
                        eng.toggle_space()
                    elif key in "rR":
                        eng.toggle_overdub()
                    elif key in "sS":
                        eng.stop()
                    elif key in "mM":
                        tr = eng.track()
                        tr.muted = not tr.muted
                        eng.note(f"{tr.name}: {'muted' if tr.muted else 'unmuted'}")
                    elif key in "aA":
                        eng.toggle_mute_all()
                    elif key in "uU":
                        eng.unmute_all()
                    elif key in "cC":
                        eng.clear()
                    elif key in "xX":
                        eng.clear_all()
                    elif key in "eE":
                        eng.export()
                    elif key in "nN":
                        eng.monitor = not eng.monitor
                        eng.note(f"monitor {'on' if eng.monitor else 'off'}")
                    elif key in "kK":
                        eng.metro_on = not eng.metro_on
                        eng.note(f"metronome {'on' if eng.metro_on else 'off'}")
                    elif key in "tT":
                        eng.tap()
                    elif key in "bB":
                        eng.toggle_beat_view()
                    elif key in "vV":
                        eng.cycle_lead_voice()
                    elif key == "[":
                        eng.input_gain = max(0.0, eng.input_gain - 0.25)
                    elif key == "]":
                        eng.input_gain = min(16.0, eng.input_gain + 0.25)
                    elif key == ",":
                        eng.output_level = max(0.0, eng.output_level - 0.1)
                    elif key == ".":
                        eng.output_level = min(4.0, eng.output_level + 0.1)
                    elif key == "?":
                        show_help = not show_help
                    elif key in "123456789":
                        i = int(key) - 1
                        if i < len(eng.tracks):
                            eng.sel = i
                            eng.note(f"track {eng.tracks[i].name}")

                if now - last_draw > 0.045:
                    try:
                        rows, cols = os.get_terminal_size()
                    except OSError:
                        rows, cols = 24, 80
                    draw(render(eng, cols, rows, show_help))
                    last_draw = now
        finally:
            if midi is not None:
                midi.close()
            termios.tcsetattr(fd, termios.TCSADRAIN, old_term)
            draw("\x1b[0m\n")

    print(f"stopped — {eng.xruns} xruns")
    return 0


if __name__ == "__main__":
    sys.exit(main())
