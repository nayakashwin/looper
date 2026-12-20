#!/usr/bin/env python3
"""
Animated video tutorial: "The Real Slim Shady" on looper + LPK25 + LPD8.

Shows, in sync:
  - the LPK25 keyboard lighting up (amber = right hand, blue = left hand),
  - the LPD8 pads lighting up on each drum hit,
  - the looper transport (REC / PLAY / OVERDUB, bar/beat counter, status line),
with audio rendered by the looper's own sound engine (piano lead + drums).

Audio + video are generated from one shared score so they stay in lockstep.
"""
from __future__ import annotations

import os
import sys
import types
import wave

import numpy as np

# --- import the looper's pure render functions (stub out the audio backend) ---
sys.modules.setdefault("sounddevice", types.ModuleType("sounddevice"))
sys.path.insert(0, "/home/dietpi/looper/laptop-looper")
import looper  # noqa: E402

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

# --------------------------------------------------------------------------
# constants
# --------------------------------------------------------------------------
SR = 48000
BPM = 104.0
BEAT = 60.0 / BPM                 # seconds per beat
BAR = 4 * BEAT                    # seconds per 4/4 bar
STEP = BAR / 16.0                 # seconds per 16th note
N_BARS = 8
TAIL = 2.0                        # seconds of ring-out after the last bar
DEMO_DUR = N_BARS * BAR + TAIL

FPS = 30
W, H = 1280, 720

CARD1_DUR = 3.5                   # intro card
CARD2_DUR = 3.5                   # setup card
CARD3_DUR = 4.5                   # outro card
TOTAL_DUR = CARD1_DUR + CARD2_DUR + DEMO_DUR + CARD3_DUR

OUT_DIR = "/tmp/opencode/slim_shady_video"
FRAMES_DIR = os.path.join(OUT_DIR, "frames")
AUDIO_WAV = os.path.join(OUT_DIR, "audio.wav")
VIDEO_OUT = "/home/dietpi/looper/song-tutorials/02-the-real-slim-shady/slim-shady-demo.mp4"

# colours
BG = (16, 16, 24)
PANEL = (26, 26, 38)
PANEL_EDGE = (46, 46, 64)
WHITE_KEY = (243, 243, 246)
WHITE_KEY_EDGE = (120, 120, 135)
BLACK_KEY = (24, 24, 30)
BLACK_KEY_EDGE = (60, 60, 72)
AMBER = (255, 176, 0)            # right hand
BLUE = (59, 130, 246)            # left hand
AMBER_DIM = (120, 84, 10)
BLUE_DIM = (30, 62, 120)
TXT = (235, 235, 240)
TXT_DIM = (150, 150, 165)
TXT_FAINT = (105, 105, 120)
RED = (255, 92, 92)
GREEN = (76, 217, 123)
YELLOW = (255, 201, 60)
CYAN = (56, 189, 248)
PINK = (244, 114, 182)
GRAY = (156, 163, 175)

PAD_COLORS = [RED, YELLOW, GREEN, CYAN, PINK, RED, YELLOW, GRAY]
PAD_LABELS = ["1 KICK", "2 SNARE", "3 HAT", "4 OPEN",
              "5 CLAP", "6 REC", "7 OVD", "8 MUTE"]

# --------------------------------------------------------------------------
# fonts (loaded once)
# --------------------------------------------------------------------------
_FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(os.path.join(_FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 34)
F_SUB = font("DejaVuSans.ttf", 21)
F_CAP = font("DejaVuSans-Bold.ttf", 23)
F_SMALL = font("DejaVuSans.ttf", 15)
F_KEY = font("DejaVuSans.ttf", 13)
F_KEY_B = font("DejaVuSans-Bold.ttf", 13)
F_PAD = font("DejaVuSans-Bold.ttf", 17)
F_PAD_NUM = font("DejaVuSans-Bold.ttf", 13)
F_STATE = font("DejaVuSans-Bold.ttf", 40)
F_PANEL_H = font("DejaVuSans-Bold.ttf", 26)
F_PANEL = font("DejaVuSans.ttf", 19)
F_MONO = font("DejaVuSansMono.ttf", 19)
F_MONO_B = font("DejaVuSansMono-Bold.ttf", 19)
F_CARD_H = font("DejaVuSans-Bold.ttf", 52)
F_CARD_SUB = font("DejaVuSans.ttf", 26)
F_CARD_B = font("DejaVuSans-Bold.ttf", 24)
F_CARD = font("DejaVuSans.ttf", 22)
F_CARD_MONO = font("DejaVuSansMono.ttf", 21)

# --------------------------------------------------------------------------
# keyboard geometry  (LPK25 spans C3..C5)
# --------------------------------------------------------------------------
WHITE_NOTES = ["C3", "D3", "E3", "F3", "G3", "A3", "B3",
               "C4", "D4", "E4", "F4", "G4", "A4", "B4", "C5"]
WHITE_MIDI = [48, 50, 52, 53, 55, 57, 59, 60, 62, 64, 65, 67, 69, 71, 72]
# (white-key index the black key sits after, midi, name)
BLACK_KEYS = [(0, 49, "C#3"), (1, 51, "D#3"), (3, 54, "F#3"), (4, 56, "G#3"),
              (5, 58, "A#3"), (7, 61, "C#4"), (8, 63, "D#4"), (10, 66, "F#4"),
              (11, 68, "G#4"), (12, 70, "A#4")]

KB_X0, KB_X1 = 20, 1260
KB_Y0, KB_Y1 = 104, 324
WHITE_W = (KB_X1 - KB_X0) / 15.0
BLACK_W = 48
BLACK_H = 132


def white_key_rect(i: int):
    x0 = KB_X0 + i * WHITE_W
    return (x0, KB_Y0, x0 + WHITE_W, KB_Y1)


def black_key_rect(after_i: int):
    xc = KB_X0 + (after_i + 1) * WHITE_W
    return (xc - BLACK_W / 2, KB_Y0, xc + BLACK_W / 2, KB_Y0 + BLACK_H)


# midi -> rect map for highlighting
KEY_RECT = {}
for _i, _m in enumerate(WHITE_MIDI):
    KEY_RECT[_m] = white_key_rect(_i)
for _after, _m, _n in BLACK_KEYS:
    KEY_RECT[_m] = black_key_rect(_after)

# --------------------------------------------------------------------------
# pad geometry  (LPD8, 2 rows x 4)
# --------------------------------------------------------------------------
PAD_W, PAD_H = 150, 84
PAD_GAP_X, PAD_GAP_Y = 24, 18
PAD_TOTAL_W = 4 * PAD_W + 3 * PAD_GAP_X
PAD_X0 = (W - PAD_TOTAL_W) // 2
PAD_ROW_Y = [372, 372 + PAD_H + PAD_GAP_Y]


def pad_rect(idx: int):
    row, col = divmod(idx, 4)
    x = PAD_X0 + col * (PAD_W + PAD_GAP_X)
    y = PAD_ROW_Y[row]
    return (x, y, x + PAD_W, y + PAD_H)


# --------------------------------------------------------------------------
# score  (one shared timeline for audio + video)
# --------------------------------------------------------------------------
# right-hand riff, per bar: (step, midi).  staccato
RIFF = [(0, 60), (2, 63), (4, 67), (6, 68), (8, 72),
        (10, 68), (12, 67), (13, 68), (14, 72), (15, 68)]
RIFF_LEN = 0.13
# Cm stab (G3-C4-Eb4) on step 8 of the last two bars
STAB = [(8, 55), (8, 60), (8, 63)]
STAB_LEN = 0.25
# left-hand bass root C3 on beat 1
BASS_MIDI = 48
BASS_LEN = 1.0
# drums per bar: kick on 1 & 3 + pickup on the "and" of 4; snare on 2 & 4;
# hats on 8ths
DRUMS = {
    0: [0, 8, 14],          # kick
    1: [4, 12],             # snare
    2: [0, 2, 4, 6, 8, 10, 12, 14],   # closed hat
}
PAD_DRUM_LEN = looper.PAD_DRUM_LEN   # {0:0.45, 1:0.35, 2:0.12, ...}

# layer activation per bar (0-indexed): which layers are audible
#   drums: all bars;  riff: bars 2+;  bass: bars 4+;  stab: bars 6+
RIFF_FIRST_BAR = 2
BASS_FIRST_BAR = 4
STAB_FIRST_BAR = 6

# transport state per bar
BAR_STATE = ["REC", "PLAY", "OVERDUB", "PLAY",
             "OVERDUB", "PLAY", "OVERDUB", "PLAY"]
BAR_CAPTION = [
    "①  Press SPACE — record the beat on the LPD8 pads",
    "②  Press SPACE — the beat loops",
    "③  Overdub (R) — play the riff, right hand",
    "④  The riff is now in the loop",
    "⑤  Overdub — add the bass, left hand",
    "⑥  The bass joins the loop",
    "⑦  Overdub — add the Cm stab",
    "⑧  All three together — the full loop",
]


def build_events():
    """Return (lead_events, drum_events).

    lead_events:  list of (start_s, dur_s, midi, vel, hand)
    drum_events:  list of (start_s, pad_idx)
    """
    leads, drums = [], []
    for bar in range(N_BARS):
        bar_t = bar * BAR
        # drums: every bar
        for pad, steps in DRUMS.items():
            for s in steps:
                drums.append((bar_t + s * STEP, pad))
        # riff: from RIFF_FIRST_BAR
        if bar >= RIFF_FIRST_BAR:
            for s, midi in RIFF:
                vel = 105 if s == 0 else 100
                leads.append((bar_t + s * STEP, RIFF_LEN, midi, vel, "R"))
        # stab: from STAB_FIRST_BAR
        if bar >= STAB_FIRST_BAR:
            for s, midi in STAB:
                leads.append((bar_t + s * STEP, STAB_LEN, midi, 100, "R"))
        # bass: from BASS_FIRST_BAR
        if bar >= BASS_FIRST_BAR:
            leads.append((bar_t, BASS_LEN, BASS_MIDI, 110, "L"))
    return leads, drums


# --------------------------------------------------------------------------
# audio rendering
# --------------------------------------------------------------------------
def render_audio(leads, drums) -> np.ndarray:
    n = int(DEMO_DUR * SR)
    buf = np.zeros(n, dtype=np.float32)

    def place(seg, start_s):
        i0 = int(start_s * SR)
        if i0 >= n:
            return
        i1 = min(n, i0 + len(seg))
        buf[i0:i1] += seg[: i1 - i0]

    # lead notes (piano voice, as the tutorial's --lead-voice piano)
    for start, dur, midi, vel, hand in leads:
        nlen = int(dur * SR)
        seg = looper.render_lead(midi, vel, 0, nlen, nlen, SR, "piano")
        place(seg, start)

    # drum hits
    for start, pad in drums:
        nlen = int(SR * PAD_DRUM_LEN[pad])
        seg = looper.render_event("drums", 1 << pad, 0, nlen, nlen, SR)
        place(seg, start)

    # subtle metronome click (the tutorial launches with --click)
    click = looper.make_click(SR, 1000.0, 0.05)
    for bar in range(N_BARS):
        for beat in range(4):
            place(click, bar * BAR + beat * BEAT)

    # gentle normalisation + edge fades
    peak = float(np.max(np.abs(buf)))
    if peak > 0.98:
        buf *= 0.98 / peak
    fade_in = int(0.01 * SR)
    buf[:fade_in] *= np.linspace(0.0, 1.0, fade_in, dtype=np.float32)
    fade_out = int(0.05 * SR)
    buf[-fade_out:] *= np.linspace(1.0, 0.0, fade_out, dtype=np.float32)
    return buf


def write_wav(buf: np.ndarray, path: str):
    # pad with silence for the intro/setup cards (front) and outro card (back)
    pre = np.zeros(int(CARD1_DUR * SR + CARD2_DUR * SR), dtype=np.float32)
    post = np.zeros(int(CARD3_DUR * SR), dtype=np.float32)
    full = np.concatenate([pre, buf, post])
    data = (np.clip(full, -1.0, 1.0) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())
    return full


# --------------------------------------------------------------------------
# video frame rendering
# --------------------------------------------------------------------------
def new_frame():
    img = Image.new("RGB", (W, H), BG)
    return img, ImageDraw.Draw(img)


def draw_header(draw, caption, cap_color):
    draw.text((24, 12), "The Real Slim Shady", font=F_TITLE, fill=TXT)
    draw.text((24 + 380, 22), "— Eminem", font=F_SUB, fill=TXT_DIM)
    right = "104 BPM  ·  C minor  ·  4/4"
    tw = draw.textlength(right, font=F_SUB)
    draw.text((W - 24 - tw, 24), right, font=F_SUB, fill=TXT_DIM)
    # caption strip
    draw.text((24, 60), caption, font=F_CAP, fill=cap_color)


def draw_keyboard(draw, pressed):
    """pressed: dict midi -> hand ('R' or 'L')."""
    # white keys
    for i, midi in enumerate(WHITE_MIDI):
        x0, y0, x1, y1 = white_key_rect(i)
        hand = pressed.get(midi)
        if hand == "R":
            fill = AMBER
        elif hand == "L":
            fill = BLUE
        else:
            fill = WHITE_KEY
        draw.rectangle([x0 + 1, y0, x1 - 1, y1], fill=fill)
        draw.rectangle([x0 + 1, y0, x1 - 1, y1], outline=WHITE_KEY_EDGE, width=1)
        # note label
        name = WHITE_NOTES[i]
        lw = draw.textlength(name, font=F_KEY)
        col = (40, 40, 50) if hand else TXT_FAINT
        draw.text((x0 + (WHITE_W - lw) / 2, y1 - 20), name, font=F_KEY, fill=col)
    # black keys (drawn on top)
    for after, midi, name in BLACK_KEYS:
        x0, y0, x1, y1 = black_key_rect(after)
        hand = pressed.get(midi)
        if hand == "R":
            fill = AMBER
        elif hand == "L":
            fill = BLUE
        else:
            fill = BLACK_KEY
        draw.rectangle([x0, y0, x1, y1], fill=fill)
        draw.rectangle([x0, y0, x1, y1], outline=BLACK_KEY_EDGE, width=1)


def draw_pads(draw, lit):
    """lit: dict pad_idx -> color (or None)."""
    for idx in range(8):
        x0, y0, x1, y1 = pad_rect(idx)
        color = lit.get(idx)
        if color is not None:
            fill = color
            edge = tuple(min(255, c + 60) for c in color)
            txt = (20, 20, 26)
        else:
            fill = (35, 35, 46)
            edge = PANEL_EDGE
            txt = TXT_DIM
        draw.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=fill,
                               outline=edge, width=2)
        label = PAD_LABELS[idx]
        lw = draw.textlength(label, font=F_PAD)
        draw.text((x0 + (PAD_W - lw) / 2, y0 + (PAD_H - 20) / 2),
                  label, font=F_PAD, fill=txt)


def draw_looper_panel(draw, t_demo, audio_buf):
    # panel background
    draw.rounded_rectangle([20, 552, 1260, 708], radius=12, fill=PANEL,
                           outline=PANEL_EDGE, width=2)

    bar_f = t_demo / BAR
    bar = min(N_BARS - 1, int(bar_f))
    beat = min(3, int((bar_f - bar) * 4))
    state = BAR_STATE[bar] if t_demo < N_BARS * BAR else "PLAY"

    # --- left: transport state ---
    glyph, color = {
        "REC": ("●", RED),
        "PLAY": ("▶", GREEN),
        "OVERDUB": ("◉", YELLOW),
    }[state]
    draw.text((44, 576), glyph, font=F_STATE, fill=color)
    gw = draw.textlength(glyph, font=F_STATE)
    draw.text((44 + gw + 14, 588), state, font=F_STATE, fill=color)
    draw.text((46, 650), "Track 1", font=F_PANEL, fill=TXT_DIM)

    # --- centre: bar / beat ---
    draw.text((360, 576), f"BAR {bar + 1} / {N_BARS}", font=F_PANEL_H, fill=TXT)
    draw.text((360, 612), f"beat {beat + 1}", font=F_PANEL, fill=TXT_DIM)
    # beat dots
    for b in range(4):
        cx = 560 + b * 40
        cy = 668
        r = 11
        if b == beat and t_demo < N_BARS * BAR:
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=AMBER)
        else:
            draw.ellipse([cx - r, cy - r, cx + r, cy + r],
                         outline=TXT_FAINT, width=2)

    # --- right: status + level meter ---
    draw.text((900, 572), "midi key+pad+rec", font=F_MONO_B, fill=GREEN)
    draw.text((900, 602), "lead: piano   bpm: 104", font=F_PANEL, fill=TXT_DIM)
    # level meter from the audio buffer at this instant
    i = int((CARD1_DUR + CARD2_DUR + t_demo) * SR)
    if 0 <= i < len(audio_buf):
        win = audio_buf[max(0, i - 240): i + 240]
        rms = float(np.sqrt(np.mean(win ** 2))) if len(win) else 0.0
    else:
        rms = 0.0
    level = min(1.0, rms * 6.0)
    mx0, my0, mx1, my1 = 900, 640, 1236, 660
    draw.rounded_rectangle([mx0, my0, mx1, my1], radius=5,
                           outline=PANEL_EDGE, width=1)
    fill_w = int((mx1 - mx0 - 4) * level)
    if fill_w > 2:
        draw.rounded_rectangle([mx0 + 2, my0 + 2, mx0 + 2 + fill_w, my1 - 2],
                               radius=4, fill=GREEN if level < 0.7 else YELLOW)


def demo_frame(t_demo, audio_buf):
    img, draw = new_frame()

    # which keys / pads are lit at this instant
    pressed = {}
    for start, dur, midi, vel, hand in LEADS:
        if start <= t_demo < start + dur:
            pressed[midi] = hand
    lit = {}
    for start, pad in DRUM_EVENTS:
        if start <= t_demo < start + 0.20:
            lit[pad] = PAD_COLORS[pad]
    # transport pads glow with the bar state
    bar_f = t_demo / BAR
    bar = min(N_BARS - 1, int(bar_f))
    if t_demo < N_BARS * BAR:
        st = BAR_STATE[bar]
        if st == "REC":
            lit[5] = RED
        elif st == "OVERDUB":
            lit[6] = YELLOW

    caption = BAR_CAPTION[bar] if t_demo < N_BARS * BAR else \
        "▶  the full loop — play along!"
    cap_color = {"REC": RED, "PLAY": GREEN, "OVERDUB": YELLOW}[BAR_STATE[bar]] \
        if t_demo < N_BARS * BAR else GREEN

    draw_header(draw, caption, cap_color)

    # section labels
    draw.text((24, 84), "LPK25  —  right hand: riff (amber)   ·   left hand: bass (blue)",
              font=F_SMALL, fill=TXT_DIM)
    draw_keyboard(draw, pressed)

    draw.text((24, 348), "LPD8  —  boom-bap beat:  kick · snare · hat",
              font=F_SMALL, fill=TXT_DIM)
    draw_pads(draw, lit)

    draw_looper_panel(draw, t_demo, audio_buf)
    return np.asarray(img, dtype=np.uint8)


# --------------------------------------------------------------------------
# cards
# --------------------------------------------------------------------------
def card_base():
    img, draw = new_frame()
    return img, draw


def intro_card():
    img, draw = card_base()
    # faint keyboard + pad motif
    for i in range(15):
        x0 = 140 + i * 68
        draw.rectangle([x0, 470, x0 + 66, 600], outline=(40, 40, 56), width=2)
    for r in range(2):
        for c in range(4):
            x = 400 + c * 120
            y = 630 + r * 50
            draw.rounded_rectangle([x, y, x + 100, y + 38], radius=6,
                                   outline=(40, 40, 56), width=2)
    title = "The Real Slim Shady"
    tw = draw.textlength(title, font=F_CARD_H)
    draw.text(((W - tw) / 2, 150), title, font=F_CARD_H, fill=TXT)
    sub = "Eminem  ·  looper + LPK25 + LPD8"
    sw = draw.textlength(sub, font=F_CARD_SUB)
    draw.text(((W - sw) / 2, 230), sub, font=F_CARD_SUB, fill=AMBER)
    meta = "104 BPM   ·   C minor   ·   4/4 boom-bap"
    mw = draw.textlength(meta, font=F_CARD)
    draw.text(((W - mw) / 2, 285), meta, font=F_CARD, fill=TXT_DIM)
    tag = "a Cyran-style “every hit song on piano” tutorial"
    gw = draw.textlength(tag, font=F_SMALL)
    draw.text(((W - gw) / 2, 340), tag, font=F_SMALL, fill=TXT_FAINT)
    return np.asarray(img, dtype=np.uint8)


def setup_card():
    img, draw = card_base()
    draw.text((80, 60), "Setup", font=F_CARD_H, fill=TXT)
    # command block
    draw.rounded_rectangle([80, 160, 1200, 300], radius=10, fill=(10, 10, 16),
                           outline=PANEL_EDGE, width=2)
    draw.text((104, 184), "$ cd ~/looper/laptop-looper", font=F_CARD_MONO, fill=GREEN)
    draw.text((104, 224), "$ ./looper --bpm 104 --click --lead-voice piano --pad-record",
              font=F_CARD_MONO, fill=TXT)
    draw.text((104, 264), "# status line must read:  midi key+pad+rec",
              font=F_CARD_MONO, fill=TXT_FAINT)
    # bullets
    bullets = [
        ("Plug in the LPK25 and the LPD8 — each on its own USB port.", TXT),
        ("Headphones on: the mic is live and speakers feed back.", TXT),
        ("SPACE = record / loop      R = overdub      V = cycle lead voice", AMBER),
        ("Pads 1–5 play the beat; pads 6–8 are transport (rec / ovd / mute).", TXT),
    ]
    y = 350
    for text, col in bullets:
        draw.ellipse([88, y + 9, 98, y + 19], fill=col)
        draw.text((116, y), text, font=F_CARD, fill=col)
        y += 56
    return np.asarray(img, dtype=np.uint8)


def outro_card():
    img, draw = card_base()
    draw.text((80, 56), "The workflow", font=F_CARD_H, fill=TXT)
    steps = [
        ("1", "Press SPACE — record the beat on the LPD8 pads", RED),
        ("2", "Press SPACE — the beat loops", GREEN),
        ("3", "Overdub (R) — play the riff, right hand", AMBER),
        ("4", "Overdub — add the bass, left hand", BLUE),
        ("5", "Overdub — add the stab, then play all three together", YELLOW),
    ]
    y = 160
    for num, text, col in steps:
        draw.rounded_rectangle([88, y, 128, y + 40], radius=8, fill=col)
        nw = draw.textlength(num, font=F_CARD_B)
        draw.text((88 + (40 - nw) / 2, y + 6), num, font=F_CARD_B, fill=(20, 20, 26))
        draw.text((150, y + 6), text, font=F_CARD, fill=TXT)
        y += 66
    draw.text((88, y + 30), "Full notes:  song-tutorials/02-the-real-slim-shady/TUTORIAL.md",
              font=F_SMALL, fill=TXT_FAINT)
    return np.asarray(img, dtype=np.uint8)


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------
def main():
    global LEADS, DRUM_EVENTS
    LEADS, DRUM_EVENTS = build_events()
    print(f"score: {len(LEADS)} lead notes, {len(DRUM_EVENTS)} drum hits")

    # audio
    demo_audio = render_audio(LEADS, DRUM_EVENTS)
    full_audio = write_wav(demo_audio, AUDIO_WAV)
    print(f"audio: {AUDIO_WAV}  ({len(full_audio) / SR:.2f}s)")

    # frames
    intro = intro_card()
    setup = setup_card()
    outro = outro_card()

    n_intro = int(CARD1_DUR * FPS)
    n_setup = int(CARD2_DUR * FPS)
    n_demo = int(DEMO_DUR * FPS)
    n_outro = int(CARD3_DUR * FPS)
    total_frames = n_intro + n_setup + n_demo + n_outro
    print(f"video: {total_frames} frames @ {FPS}fps  ({total_frames / FPS:.2f}s)")

    os.makedirs(FRAMES_DIR, exist_ok=True)
    fade_in_n = int(0.5 * FPS)
    fade_out_n = int(0.5 * FPS)

    fi = 0
    for f in range(total_frames):
        t = f / FPS
        if f < n_intro:
            frame = intro
        elif f < n_intro + n_setup:
            frame = setup
        elif f < n_intro + n_setup + n_demo:
            t_demo = (f - n_intro - n_setup) / FPS
            frame = demo_frame(t_demo, demo_audio)
        else:
            frame = outro
        # global fade in / out
        if f < fade_in_n:
            frame = (frame.astype(np.float32) * (f / fade_in_n)).astype(np.uint8)
        elif f >= total_frames - fade_out_n:
            k = (total_frames - 1 - f) / fade_out_n
            frame = (frame.astype(np.float32) * k).astype(np.uint8)
        Image.fromarray(frame).save(os.path.join(FRAMES_DIR, f"f{f:05d}.png"))
        fi += 1
        if f % 150 == 0:
            print(f"  frame {f}/{total_frames}")

    print("frames done — encoding with ffmpeg")
    encode()


def encode():
    import subprocess
    cmd = [
        "ffmpeg", "-y",
        "-framerate", str(FPS), "-i", os.path.join(FRAMES_DIR, "f%05d.png"),
        "-i", AUDIO_WAV,
        "-c:v", "libx264", "-preset", "medium", "-crf", "19",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        "-shortest",
        VIDEO_OUT,
    ]
    print(" ".join(cmd))
    subprocess.run(cmd, check=True)
    print(f"video written: {VIDEO_OUT}")


if __name__ == "__main__":
    main()