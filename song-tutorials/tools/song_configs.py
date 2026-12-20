#!/usr/bin/env python3
"""Per-song score data for the animated video demos.

Each config drives song_demo_engine.make_video(). Note names go through M()
('C#4' -> MIDI). Steps are 16th-note positions within a bar (0-15); a riff can
span several bars via riff_loop_bars (steps then run 0 .. loop_bars*16-1).
Drum patterns map LPD8 pad index (0-4 = kick/snare/hat/open/clap) to steps.
"""
from song_demo_engine import midi_of as M

SONGS = {}


def _reg(cfg):
    SONGS[cfg["folder"]] = cfg


# ---------------------------------------------------------------- 01 In Da Club
_reg({
    "folder": "01-in-da-club",
    "title": "In Da Club",
    "artist": "50 Cent",
    "bpm": 91.0,
    "key_text": "C# minor · 4/4",
    "voice": "ep",
    "launch_cmd": "./looper --bpm 91 --click --lead-voice ep --pad-record",
    "video_name": "in-da-club-demo.mp4",
    # the syncopated two-note hook (C#-E minor third), 8ths
    "riff": [(0, M("C#4")), (2, M("E4")), (4, M("C#4")), (6, M("E4")),
             (8, M("C#4")), (10, M("E4")), (12, M("C#4")), (14, M("E4"))],
    "riff_loop_bars": 1, "riff_len": 0.16,
    "bass": [(0, M("C#3"))], "bass_len": 0.9,
    "extra": None,
    # Dre beat: no kick on 1 — kick on the "and" of 1 + the "a" of 2
    "drums": {0: [2, 7], 1: [4, 12], 2: [0, 2, 4, 6, 8, 10, 12, 14]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": None,
    "riff_name": "C#–E hook", "bass_name": "bass",
    "kb_caption": "LPK25 — right hand: the C#–E hook (amber) · left hand: bass (blue)",
    "pad_caption": "LPD8 — the Dre beat: kick · snare · hat",
})

# ---------------------------------------------------------------- 03 Still D.R.E.
_reg({
    "folder": "03-still-dre",
    "title": "Still D.R.E.",
    "artist": "Dr. Dre",
    "bpm": 93.0,
    "key_text": "E minor · 4/4",
    "voice": "ep",
    "launch_cmd": "./looper --bpm 93 --click --lead-voice ep --pad-record",
    "video_name": "still-dre-demo.mp4",
    # Em7 arpeggio, one octave down to fit the LPK25
    "riff": [(0, M("E3")), (2, M("G3")), (4, M("B3")), (6, M("D4")),
             (8, M("E4")), (10, M("G4")), (12, M("E4")), (14, M("D4"))],
    "riff_loop_bars": 1, "riff_len": 0.18,
    "bass": [(0, M("E3")), (8, M("A3"))], "bass_len": 0.9,
    "extra": None,
    # West-coast, half-time: soft kick on 1 & 3, open hat on the "and" of 4
    "drums": {0: [0, 8], 1: [4, 12], 2: [0, 2, 4, 6, 8, 10, 12, 14], 3: [14]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": None,
    "riff_name": "Em7 arpeggio", "bass_name": "bass",
    "kb_caption": "LPK25 — right hand: the Em7 riff (amber) · left hand: bass (blue)",
    "pad_caption": "LPD8 — West-coast, half-time: kick · snare · hat",
})

# ---------------------------------------------------------------- 04 Take On Me
_reg({
    "folder": "04-take-on-me",
    "title": "Take On Me",
    "artist": "a-ha",
    "bpm": 85.0,
    "key_text": "A major · 4/4",
    "voice": "saw",
    "launch_cmd": "./looper --bpm 85 --click --lead-voice saw --pad-record",
    "video_name": "take-on-me-demo.mp4",
    # the arpeggio riff, kept in the LPK25's range — a 2-bar loop
    "riff": [(0, M("F#4")), (2, M("F#4")), (4, M("D4")), (6, M("B3")),
             (8, M("B3")), (10, M("E4")), (12, M("E4")), (14, M("E4")),
             (16, M("G#4")), (18, M("G#4")), (20, M("A4")), (22, M("B4")),
             (24, M("A4")), (26, M("A4")), (28, M("A4")), (30, M("E4"))],
    "riff_loop_bars": 2, "riff_len": 0.20,
    "bass": [(0, M("A3")), (8, M("E3"))], "bass_len": 0.9,
    "extra": None,
    # 80s pop: kick 1 & 3, snare 2 & 4, hat 8ths, open hat on the off-beats
    "drums": {0: [0, 8], 1: [4, 12], 2: [0, 2, 4, 6, 8, 10, 12, 14],
              3: [2, 6, 10, 14]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": None,
    "riff_name": "arpeggio", "bass_name": "bass",
    "kb_caption": "LPK25 — right hand: the arpeggio (amber) · left hand: bass (blue)",
    "pad_caption": "LPD8 — 80s pop: kick · snare · hat · open hat",
})

# ---------------------------------------------------------------- 05 Axel F
_reg({
    "folder": "05-axel-f",
    "title": "Axel F",
    "artist": "Crazy Frog (Harold Faltermeyer)",
    "bpm": 126.0,
    "key_text": "F minor · 4/4",
    "voice": "saw",
    "launch_cmd": "./looper --bpm 126 --click --lead-voice saw --pad-record",
    "video_name": "axel-f-demo.mp4",
    # the F-minor sequence, fast 16ths starting around F4
    "riff": [(0, M("F4")), (1, M("G#4")), (2, M("F4")), (3, M("Bb4")),
             (4, M("F4")), (5, M("Eb4")), (6, M("F4")), (7, M("C4")),
             (8, M("F4")), (9, M("G#4")), (10, M("F4")), (11, M("Bb4")),
             (12, M("C#4")), (13, M("C4")), (14, M("G#4")), (15, M("F4"))],
    "riff_loop_bars": 1, "riff_len": 0.10,
    "bass": [(0, M("F3")), (8, M("Eb3"))], "bass_len": 0.8,
    "extra": None,
    # 80s synth-funk: kick 1 + the "and" of 3, snare 2 & 4, open hat off-beats
    "drums": {0: [0, 10], 1: [4, 12], 2: [0, 2, 4, 6, 8, 10, 12, 14],
              3: [2, 6, 10, 14]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": None,
    "riff_name": "riff", "bass_name": "bass",
    "kb_caption": "LPK25 — right hand: the F-minor run (amber) · left hand: bass (blue)",
    "pad_caption": "LPD8 — 80s synth-funk: kick · snare · hat · open hat",
})

# ---------------------------------------------------------------- 06 Jump
_reg({
    "folder": "06-jump",
    "title": "Jump",
    "artist": "Van Halen",
    "bpm": 112.0,
    "key_text": "C major · 4/4",
    "voice": "saw",
    "launch_cmd": "./looper --bpm 112 --click --lead-voice saw --pad-record",
    "video_name": "jump-demo.mp4",
    # the single-note riff (D E C C D D E C)
    "riff": [(0, M("D4")), (2, M("E4")), (4, M("C4")), (6, M("C4")),
             (8, M("D4")), (10, M("D4")), (12, M("E4")), (14, M("C4"))],
    "riff_loop_bars": 1, "riff_len": 0.16,
    "bass": [(0, M("C3"))], "bass_len": 0.9,
    # the chord stab under it (a G triad, punchy)
    "extra": [(8, M("G3"), "R"), (8, M("B3"), "R"), (8, M("D4"), "R")],
    "extra_len": 0.30,
    # arena: kick 1 + the "and" of 2, snare 2 & 4, open hat on beat 4
    "drums": {0: [0, 6], 1: [4, 12], 2: [0, 2, 4, 6, 8, 10, 12, 14], 3: [12]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": 6,
    "riff_name": "riff", "bass_name": "bass", "extra_name": "G stab",
    "kb_caption": "LPK25 — right hand: the riff (amber) · left hand: bass (blue)",
    "pad_caption": "LPD8 — arena rock: kick · snare · hat · open hat",
})

# ---------------------------------------------------------------- 07 Sandstorm
_reg({
    "folder": "07-sandstorm",
    "title": "Sandstorm",
    "artist": "Darude",
    "bpm": 136.0,
    "key_text": "E minor · 4/4",
    "voice": "saw",
    "launch_cmd": "./looper --bpm 136 --click --lead-voice saw --pad-record",
    "video_name": "sandstorm-demo.mp4",
    # the famous repeated-E "dee dee dee dee", with the turn at the end of bar 2
    "riff": [(0, M("E4")), (2, M("E4")), (4, M("E4")), (6, M("E4")),
             (8, M("E4")), (10, M("E4")), (12, M("E4")), (14, M("E4")),
             (16, M("E4")), (18, M("E4")), (20, M("E4")), (22, M("E4")),
             (24, M("E4")), (26, M("E4")), (28, M("F4")), (30, M("E4"))],
    "riff_loop_bars": 2, "riff_len": 0.12,
    "bass": [(0, M("E3"))], "bass_len": 0.9,
    "extra": None,
    # four-on-the-floor + the trance off-beat open hat
    "drums": {0: [0, 4, 8, 12], 4: [4, 12], 3: [2, 6, 10, 14]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": None,
    "riff_name": "melody", "bass_name": "bass",
    "kb_caption": "LPK25 — right hand: the “dee dee dee” melody (amber) · left hand: bass (blue)",
    "pad_caption": "LPD8 — trance: four-on-the-floor kick · clap · off-beat open hat",
})


# ------------------------------------------------------- 08 Better Off Alone
_reg({
    "folder": "08-better-off-alone",
    "title": "Better Off Alone",
    "artist": "Alice Deejay",
    "bpm": 140.0,
    "key_text": "C major · 4/4",
    "voice": "saw",
    "launch_cmd": "./looper --bpm 140 --click --lead-voice saw --pad-record",
    "video_name": "better-off-alone-demo.mp4",
    # the kalimba transcription, low octave (C C A C C B G E)
    "riff": [(0, M("C3")), (2, M("C3")), (4, M("A3")), (6, M("C3")),
             (8, M("C3")), (10, M("B3")), (12, M("G3")), (14, M("E3"))],
    "riff_loop_bars": 1, "riff_len": 0.14,
    "bass": None,  # no left hand in this one
    "extra": None,
    # four-on-the-floor + off-beat open hat
    "drums": {0: [0, 4, 8, 12], 4: [4, 12], 3: [2, 6, 10, 14]},
    "riff_first_bar": 2, "bass_first_bar": None, "extra_first_bar": None,
    "riff_name": "riff",
    "kb_caption": "LPK25 — right hand: the riff (amber) — no left hand needed here",
    "pad_caption": "LPD8 — Eurodance: four-on-the-floor kick · clap · off-beat open hat",
})

# ---------------------------------------------------- 09 Every Time We Touch
_reg({
    "folder": "09-everytime-we-touch",
    "title": "Every Time We Touch",
    "artist": "Cascada",
    "bpm": 142.0,
    "key_text": "F minor · 4/4",
    "voice": "saw",
    "launch_cmd": "./looper --bpm 142 --click --lead-voice saw --pad-record",
    "video_name": "everytime-we-touch-demo.mp4",
    # the opening phrase (Bb C C F F C Ab F)
    "riff": [(0, M("Bb3")), (2, M("C4")), (4, M("C4")), (6, M("F4")),
             (8, M("F4")), (10, M("C4")), (12, M("Ab3")), (14, M("F3"))],
    "riff_loop_bars": 1, "riff_len": 0.14,
    "bass": [(0, M("Ab3"))], "bass_len": 0.9,
    "extra": None,
    # four-on-the-floor + off-beat open hat
    "drums": {0: [0, 4, 8, 12], 4: [4, 12], 3: [2, 6, 10, 14]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": None,
    "riff_name": "hook", "bass_name": "bass",
    "kb_caption": "LPK25 — right hand: the hook (amber) · left hand: bass (blue)",
    "pad_caption": "LPD8 — Eurodance: four-on-the-floor kick · clap · off-beat open hat",
})

# ---------------------------------------------------------------- 10 Heaven
_reg({
    "folder": "10-heaven",
    "title": "Heaven",
    "artist": "DJ Sammy",
    "bpm": 138.0,
    "key_text": "C major · 4/4",
    "voice": "ep",
    "launch_cmd": "./looper --bpm 138 --click --lead-voice ep --pad-record",
    "video_name": "heaven-demo.mp4",
    # the vocal melody, stepwise in the C4-G4 region (G G G F E E C D)
    "riff": [(0, M("G4")), (2, M("G4")), (4, M("G4")), (6, M("F4")),
             (8, M("E4")), (10, M("E4")), (12, M("C4")), (14, M("D4"))],
    "riff_loop_bars": 1, "riff_len": 0.16,
    "bass": [(0, M("C3"))], "bass_len": 0.9,
    "extra": None,
    # four-on-the-floor + clap + hat on 8ths
    "drums": {0: [0, 4, 8, 12], 4: [4, 12], 2: [0, 2, 4, 6, 8, 10, 12, 14]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": None,
    "riff_name": "melody", "bass_name": "bass",
    "kb_caption": "LPK25 — right hand: the vocal melody (amber) · left hand: bass (blue)",
    "pad_caption": "LPD8 — trance-pop: four-on-the-floor kick · clap · hat",
})

# ---------------------------------------------------------------- 11 Yeah!
_reg({
    "folder": "11-yeah",
    "title": "Yeah!",
    "artist": "Usher (feat. Lil Jon & Ludacris)",
    "bpm": 105.0,
    "key_text": "G minor · 4/4",
    "voice": "saw",
    "launch_cmd": "./looper --bpm 105 --click --lead-voice saw --pad-record",
    "video_name": "yeah-demo.mp4",
    # the stab riff, an octave down (D A# D A# D A# A Bb)
    "riff": [(0, M("D4")), (2, M("A#3")), (4, M("D4")), (6, M("A#3")),
             (8, M("D4")), (10, M("A#3")), (12, M("A4")), (14, M("Bb4"))],
    "riff_loop_bars": 1, "riff_len": 0.15,
    "bass": [(0, M("G3"))], "bass_len": 0.9,
    "extra": None,
    # crunk: claps on 2 & 4 (loud), kick 1 & 3 + the "and" of 4, snare doubles
    "drums": {4: [4, 12], 0: [0, 8, 14], 1: [4, 12]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": None,
    "riff_name": "stab riff", "bass_name": "bass",
    "kb_caption": "LPK25 — right hand: the stab riff (amber) · left hand: G bass (blue)",
    "pad_caption": "LPD8 — crunk: clap · kick · snare",
})

# -------------------------------------------------------- 12 Blinding Lights
_reg({
    "folder": "12-blinding-lights",
    "title": "Blinding Lights",
    "artist": "The Weeknd",
    "bpm": 171.0,
    "key_text": "C minor · 4/4",
    "voice": "saw",
    "launch_cmd": "./looper --bpm 171 --click --lead-voice saw --pad-record",
    "video_name": "blinding-lights-demo.mp4",
    # the chorus riff (Bb F F F G F Eb Eb C Eb C) — here as driving 8ths
    "riff": [(0, M("Bb4")), (2, M("F4")), (4, M("F4")), (6, M("G4")),
             (8, M("F4")), (10, M("Eb4")), (12, M("Eb4")), (14, M("C4"))],
    "riff_loop_bars": 1, "riff_len": 0.12,
    "bass": [(0, M("C3"))], "bass_len": 0.8,
    "extra": None,
    # 80s synth-pop: kick 1 & 3, snare 2 & 4, hat 8ths, open hat off-beats
    "drums": {0: [0, 8], 1: [4, 12], 2: [0, 2, 4, 6, 8, 10, 12, 14],
              3: [2, 6, 10, 14]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": None,
    "riff_name": "chorus riff", "bass_name": "bass",
    "kb_caption": "LPK25 — right hand: the chorus riff (amber) · left hand: bass (blue)",
    "pad_caption": "LPD8 — 80s synth-pop: kick · snare · hat · open hat",
})

# ---------------------------------------------------------------- 13 HUMBLE.
_reg({
    "folder": "13-humble",
    "title": "HUMBLE.",
    "artist": "Kendrick Lamar",
    "bpm": 150.0,
    "key_text": "E♭ minor · 4/4",
    "voice": "piano",
    "launch_cmd": "./looper --bpm 150 --click --lead-voice piano --pad-record",
    "video_name": "humble-demo.mp4",
    # the two-chord figure (Eb Eb Eb Eb Ab Ab Eb Eb), staccato
    "riff": [(0, M("Eb4")), (2, M("Eb4")), (4, M("Eb4")), (6, M("Eb4")),
             (8, M("Ab4")), (10, M("Ab4")), (12, M("Eb4")), (14, M("Eb4"))],
    "riff_loop_bars": 1, "riff_len": 0.15,
    "bass": [(0, M("Eb3"))], "bass_len": 0.9,
    "extra": None,
    # trap, half-time: kick 1 + the "and" of 3, snare on 3 only, busy 16th hats
    "drums": {0: [0, 10], 1: [8], 2: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11,
                                     12, 13, 14, 15]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": None,
    "riff_name": "riff", "bass_name": "bass",
    "kb_caption": "LPK25 — right hand: the riff (amber) · left hand: Eb bass (blue)",
    "pad_caption": "LPD8 — trap, half-time: kick · snare on 3 · busy hats",
})


# ------------------------------------------------------- 14 Blue (Da Ba Dee)
_reg({
    "folder": "14-blue-da-ba-dee",
    "title": "Blue (Da Ba Dee)",
    "artist": "Eiffel 65",
    "bpm": 99.0,
    "key_text": "G minor · 4/4",
    "voice": "saw",
    "launch_cmd": "./looper --bpm 99 --click --lead-voice saw --pad-record",
    "video_name": "blue-da-ba-dee-demo.mp4",
    # the "da ba dee" hook — four notes per bar, a 2-bar loop
    "riff": [(0, M("Bb3")), (4, M("D4")), (8, M("G4")), (12, M("Bb4")),
             (16, M("C4")), (20, M("F4")), (24, M("A4")), (28, M("Bb4"))],
    "riff_loop_bars": 2, "riff_len": 0.30,
    # the sourced bass line G-F-Eb-C, one per bar (4-bar loop)
    "bass": [(0, M("G3")), (16, M("F3")), (32, M("Eb3")), (48, M("C3"))],
    "bass_loop_bars": 4, "bass_len": 0.8,
    "extra": None,
    # Eurodance: four-on-the-floor + clap + hat on 8ths
    "drums": {0: [0, 4, 8, 12], 4: [4, 12], 2: [0, 2, 4, 6, 8, 10, 12, 14]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": None,
    "riff_name": "hook", "bass_name": "bass",
    "kb_caption": "LPK25 — right hand: the “da ba dee” hook (amber) · left hand: bass (blue)",
    "pad_caption": "LPD8 — Eurodance: four-on-the-floor kick · clap · hat",
})

# ------------------------------------------------------ 15 Cyran's Original
_reg({
    "folder": "15-cyran-original",
    "title": "Cyran's Original",
    "artist": "Piano guy's new song",
    "bpm": 120.0,
    "key_text": "A minor · 4/4",
    "voice": "piano",
    "launch_cmd": "./looper --bpm 120 --click --lead-voice piano --pad-record",
    "video_name": "cyran-original-demo.mp4",
    # the starting riff (A C B A E A), six notes over two bars
    "riff": [(0, M("A4")), (4, M("C5")), (8, M("B4")), (12, M("A4")),
             (16, M("E4")), (20, M("A4"))],
    "riff_loop_bars": 2, "riff_len": 0.30,
    # the classic pop loop A-F-C-G (i-VI-III-VII), one root per bar
    "bass": [(0, M("A3")), (16, M("F3")), (32, M("C3")), (48, M("G3"))],
    "bass_loop_bars": 4, "bass_len": 0.8,
    "extra": None,
    "drums": {0: [0, 8], 1: [4, 12], 2: [0, 2, 4, 6, 8, 10, 12, 14]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": None,
    "riff_name": "starting riff", "bass_name": "bass",
    "bar_captions": [
        "①  Press SPACE — record the beat on the LPD8 pads",
        "②  Press SPACE — the beat loops",
        "③  Overdub (R) — play the starting riff, right hand",
        "④  The riff is now in the loop",
        "⑤  Overdub — add the bass, left hand",
        "⑥  The bass joins the loop",
        "⑦  Now mutate it — change the last note each pass",
        "⑧  Your song — play along and make it yours",
    ],
    "kb_caption": "LPK25 — right hand: the starting riff (amber) · left hand: bass (blue)",
    "pad_caption": "LPD8 — a simple groove: kick · snare · hat",
})

# ------------------------------------------------- 16 Tarantella Napoletana
_reg({
    "folder": "16-tarantella-napoletana",
    "title": "Tarantella Napoletana",
    "artist": "traditional",
    "bpm": 150.0,
    "key_text": "A minor · 6/8",
    "voice": "piano",
    "launch_cmd": "./looper --bpm 150 --click --lead-voice piano --pad-record",
    "video_name": "tarantella-demo.mp4",
    # the "ta-ra-ra-ra-ra-ra" run, a stream of eighths
    "riff": [(0, M("G4")), (2, M("A4")), (4, M("B4")), (6, M("B4")),
             (8, M("B4")), (10, M("A4")), (12, M("G4")), (14, M("B4"))],
    "riff_loop_bars": 1, "riff_len": 0.12,
    # the drone: hold root+fifth low (A+E) for the whole piece
    "bass": [(0, M("A3")), (0, M("E3"))], "bass_len": 1.8,
    "extra": None,
    # tambourine substitute: clap on the beat, hat on the eighths
    "drums": {4: [0, 4, 8, 12], 2: [0, 2, 4, 6, 8, 10, 12, 14]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": None,
    "riff_name": "run", "bass_name": "drone",
    "bar_captions": [
        "①  Press SPACE — record the clap on the beat",
        "②  Press SPACE — the clap loops",
        "③  Overdub (R) — the tarantella run, right hand",
        "④  The run is now in the loop",
        "⑤  Overdub — hold the A+E drone, left hand",
        "⑥  The drone joins the loop",
        "⑦  Play the run faster — it's a showcase",
        "⑧  The full tarantella — play along!",
    ],
    "kb_caption": "LPK25 — right hand: the run (amber) · left hand: the A+E drone (blue)",
    "pad_caption": "LPD8 — tambourine: clap on the beat · hat",
})

# ------------------------------------------------------ 17 The Entertainer
_reg({
    "folder": "17-the-entertainer",
    "title": "The Entertainer",
    "artist": "Scott Joplin",
    "bpm": 120.0,
    "key_text": "C major · 4/4",
    "voice": "piano",
    "launch_cmd": "./looper --bpm 120 --click --lead-voice piano --pad-record",
    "video_name": "entertainer-demo.mp4",
    # the opening melody phrase (D E C A A B G D)
    "riff": [(0, M("D4")), (2, M("E4")), (4, M("C4")), (6, M("A3")),
             (8, M("A3")), (10, M("B3")), (12, M("G3")), (14, M("D4"))],
    "riff_loop_bars": 1, "riff_len": 0.15,
    # stride bass: beat 1 and beat 3
    "bass": [(0, M("C3")), (8, M("G3"))], "bass_len": 0.4,
    # stride chords on beats 2 and 4 (C major, then G major)
    "extra": [(4, M("C4"), "L"), (4, M("E4"), "L"), (4, M("G4"), "L"),
              (12, M("G4"), "L"), (12, M("B4"), "L")],
    "extra_len": 0.30,
    "drums": {},  # silence is correct for this one
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": 6,
    "riff_name": "melody", "bass_name": "stride bass",
    "extra_name": "stride chords",
    "bar_captions": [
        "①  This one is played live — no loop needed",
        "②  Just the click — feel the pulse",
        "③  Right hand — the melody enters",
        "④  The melody is in",
        "⑤  Left hand — the stride bass joins",
        "⑥  Bass + melody together",
        "⑦  Left hand — add the stride chords",
        "⑧  The full rag — both hands, play along!",
    ],
    "kb_caption": "LPK25 — right hand: the melody (amber) · left hand: stride bass + chords (blue)",
    "pad_caption": "LPD8 — none needed (silence is correct)",
})

# --------------------------------------------------------- 18 Organ Donor
_reg({
    "folder": "18-organ-donor",
    "title": "Organ Donor",
    "artist": "DJ Shadow",
    "bpm": 92.0,
    "key_text": "B♭ area · 4/4",
    "voice": "organ",
    "launch_cmd": "./looper --bpm 92 --click --lead-voice organ --pad-record",
    "video_name": "organ-donor-demo.mp4",
    # a sparse, dark "dun dun dun… dun dun" hook, low, a 2-bar loop
    "riff": [(0, M("Bb3")), (4, M("Bb3")), (8, M("G3")), (12, M("Bb3")),
             (16, M("F3")), (20, M("F3")), (24, M("Eb3")), (28, M("G3"))],
    "riff_loop_bars": 2, "riff_len": 0.50,
    # one long low sub root per bar
    "bass": [(0, M("C3"))], "bass_len": 1.5,
    "extra": None,
    # dusty breakbeat: kick 1 + the "and" of 3, snare 2 & 4, hat 8ths
    "drums": {0: [0, 10], 1: [4, 12], 2: [0, 2, 4, 6, 8, 10, 12, 14]},
    "riff_first_bar": 2, "bass_first_bar": 4, "extra_first_bar": None,
    "riff_name": "hook", "bass_name": "sub bass",
    "kb_caption": "LPK25 — right hand: the hook (amber) · left hand: sub bass (blue)",
    "pad_caption": "LPD8 — dusty breakbeat: kick · snare · hat",
})


# --------------------------------------------------------------------- CLI
def ordered_songs():
    return [SONGS[k] for k in sorted(SONGS)]


def main():
    import argparse
    from song_demo_engine import make_video
    ap = argparse.ArgumentParser(description="Generate animated song demo videos.")
    ap.add_argument("songs", nargs="*", help="song folder names (e.g. 01-in-da-club)")
    ap.add_argument("--all", action="store_true", help="every song in the set")
    ap.add_argument("--list", action="store_true", help="list songs and exit")
    args = ap.parse_args()

    if args.list:
        for cfg in ordered_songs():
            print(f"{cfg['folder']:32s} {cfg['title']}")
        return

    if args.all:
        targets = ordered_songs()
    elif args.songs:
        targets = []
        for name in args.songs:
            if name not in SONGS:
                raise SystemExit(f"unknown song: {name} (use --list)")
            targets.append(SONGS[name])
    else:
        ap.print_help()
        return

    for cfg in targets:
        make_video(cfg)


if __name__ == "__main__":
    main()
