#!/usr/bin/env python3
"""Parameterised animated video-demo generator (engine).

Shows, in sync: the LPK25 keyboard lighting up (amber = right hand, blue = left
hand), the LPD8 pads lighting up on each drum hit, and the looper transport
(REC / PLAY / OVERDUB, bar/beat counter, status line). Audio is rendered by the
looper's own sound engine (the song's lead voice + drums), so what you hear is
exactly what `./looper --lead-voice <voice>` makes. Audio + video come from one
shared score so they stay in lockstep.

Song data lives in song_configs.py; this module is the reusable machinery.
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
N_BARS = 8
TAIL = 2.0                        # seconds of ring-out after the last bar

FPS = 30
W, H = 1280, 720

CARD1_DUR = 3.5                   # intro card
CARD2_DUR = 3.5                   # setup card
CARD3_DUR = 4.5                   # outro card

OUT_ROOT = "/tmp/opencode/song_videos"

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
COLOR_BY_NAME = {"red": RED, "green": GREEN, "amber": AMBER,
                 "blue": BLUE, "yellow": YELLOW}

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
F_PAD = font("DejaVuSans-Bold.ttf", 17)
F_STATE = font("DejaVuSans-Bold.ttf", 40)
F_PANEL_H = font("DejaVuSans-Bold.ttf", 26)
F_PANEL = font("DejaVuSans.ttf", 19)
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
# note-name helper
# --------------------------------------------------------------------------
_SEMI = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def midi_of(name: str) -> int:
    """'C#4' / 'Eb3' / 'A#3' / 'Bb4' -> MIDI number (C4 = 60)."""
    letter = name[0]
    rest = name[1:]
    acc = 0
    if rest and rest[0] in "#b":
        acc = 1 if rest[0] == "#" else -1
        rest = rest[1:]
    octave = int(rest)
    return 12 * (octave + 1) + _SEMI[letter] + acc


# --------------------------------------------------------------------------
# score  (one shared timeline for audio + video)
# --------------------------------------------------------------------------
def _bar_state(bar: int) -> str:
    """Transport state per bar: REC, then alternating PLAY / OVERDUB."""
    if bar == 0:
        return "REC"
    return "OVERDUB" if bar % 2 == 1 else "PLAY"


def build_events(cfg):
    """Return (lead_events, drum_events) for one song config.

    lead_events:  list of (start_s, dur_s, midi, vel, hand)
    drum_events:  list of (start_s, pad_idx)
    """
    bpm = cfg["bpm"]
    beat = 60.0 / bpm
    bar = 4 * beat
    step = bar / 16.0

    leads, drums = [], []
    riff_loop = cfg.get("riff_loop_bars", 1)
    bass_loop = cfg.get("bass_loop_bars", 1)
    riff = cfg["riff"]
    bass = cfg.get("bass")
    extra = cfg.get("extra")
    drums_pat = cfg.get("drums", {})
    riff_first = cfg.get("riff_first_bar", 2)
    bass_first = cfg.get("bass_first_bar", 4)
    extra_first = cfg.get("extra_first_bar", 6)
    riff_len = cfg.get("riff_len", 0.13)
    bass_len = cfg.get("bass_len", 1.0)
    extra_len = cfg.get("extra_len", 0.25)
    riff_vel = cfg.get("riff_vel", 100)

    for b in range(N_BARS):
        bar_t = b * bar
        # drums: every bar
        for pad, steps in drums_pat.items():
            for s in steps:
                drums.append((bar_t + s * step, pad))
        # riff
        if b >= riff_first:
            loop_bar = b % riff_loop
            for s, m in riff:
                if s // 16 == loop_bar:
                    vel = riff_vel if s == 0 else riff_vel - 5
                    leads.append((bar_t + (s % 16) * step, riff_len, m, vel, "R"))
        # bass
        if bass and bass_first is not None and b >= bass_first:
            loop_bar = b % bass_loop
            for s, m in bass:
                if s // 16 == loop_bar:
                    leads.append((bar_t + (s % 16) * step, bass_len, m, 110, "L"))
        # extra layer (stab / chords)
        if extra and extra_first is not None and b >= extra_first:
            for s, m, hand in extra:
                leads.append((bar_t + s * step, extra_len, m, 100, hand))
    return leads, drums


# --------------------------------------------------------------------------
# audio rendering
# --------------------------------------------------------------------------
def render_audio(cfg, leads, drums) -> np.ndarray:
    bpm = cfg["bpm"]
    beat = 60.0 / bpm
    bar = 4 * beat
    demo_dur = N_BARS * bar + TAIL
    n = int(demo_dur * SR)
    buf = np.zeros(n, dtype=np.float32)
    voice = cfg["voice"]

    def place(seg, start_s):
        i0 = int(start_s * SR)
        if i0 >= n:
            return
        i1 = min(n, i0 + len(seg))
        buf[i0:i1] += seg[: i1 - i0]

    # lead notes (the song's lead voice)
    for start, dur, midi, vel, hand in leads:
        nlen = int(dur * SR)
        seg = looper.render_lead(midi, vel, 0, nlen, nlen, SR, voice)
        place(seg, start)

    # drum hits
    for start, pad in drums:
        nlen = int(SR * looper.PAD_DRUM_LEN[pad])
        seg = looper.render_event("drums", 1 << pad, 0, nlen, nlen, SR)
        place(seg, start)

    # subtle metronome click (the tutorials launch with --click)
    click = looper.make_click(SR, 1000.0, 0.05)
    for b in range(N_BARS):
        for bt in range(4):
            place(click, b * bar + bt * beat)

    # gentle normalisation + edge fades
    peak = float(np.max(np.abs(buf)))
    if peak > 0.98:
        buf *= 0.98 / peak
    fade_in = int(0.01 * SR)
    buf[:fade_in] *= np.linspace(0.0, 1.0, fade_in, dtype=np.float32)
    fade_out = int(0.05 * SR)
    buf[-fade_out:] *= np.linspace(1.0, 0.0, fade_out, dtype=np.float32)
    return buf


def write_wav(cfg, buf: np.ndarray, path: str) -> np.ndarray:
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


def draw_header(draw, cfg, caption, cap_color):
    draw.text((24, 12), cfg["title"], font=F_TITLE, fill=TXT)
    tw = draw.textlength(cfg["title"], font=F_TITLE)
    draw.text((24 + tw + 16, 22), "— " + cfg["artist"], font=F_SUB, fill=TXT_DIM)
    right = cfg["key_text"]
    rw = draw.textlength(right, font=F_SUB)
    draw.text((W - 24 - rw, 24), right, font=F_SUB, fill=TXT_DIM)
    draw.text((24, 60), caption, font=F_CAP, fill=cap_color)


def draw_keyboard(draw, pressed):
    """pressed: dict midi -> hand ('R' or 'L')."""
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
        name = WHITE_NOTES[i]
        lw = draw.textlength(name, font=F_KEY)
        col = (40, 40, 50) if hand else TXT_FAINT
        draw.text((x0 + (WHITE_W - lw) / 2, y1 - 20), name, font=F_KEY, fill=col)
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
    """lit: dict pad_idx -> color."""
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


def draw_looper_panel(draw, cfg, t_demo, audio_buf, card_offset):
    draw.rounded_rectangle([20, 552, 1260, 708], radius=12, fill=PANEL,
                           outline=PANEL_EDGE, width=2)
    bpm = cfg["bpm"]
    bar = 4 * (60.0 / bpm)
    bar_f = t_demo / bar
    b = min(N_BARS - 1, int(bar_f))
    beat = min(3, int((bar_f - b) * 4))
    state = _bar_state(b) if t_demo < N_BARS * bar else "PLAY"

    glyph, color = {
        "REC": ("●", RED),
        "PLAY": ("▶", GREEN),
        "OVERDUB": ("◉", YELLOW),
    }[state]
    draw.text((44, 576), glyph, font=F_STATE, fill=color)
    gw = draw.textlength(glyph, font=F_STATE)
    draw.text((44 + gw + 14, 588), state, font=F_STATE, fill=color)
    draw.text((46, 650), "Track 1", font=F_PANEL, fill=TXT_DIM)

    draw.text((360, 576), f"BAR {b + 1} / {N_BARS}", font=F_PANEL_H, fill=TXT)
    draw.text((360, 612), f"beat {beat + 1}", font=F_PANEL, fill=TXT_DIM)
    for bt in range(4):
        cx = 560 + bt * 40
        cy = 668
        r = 11
        if bt == beat and t_demo < N_BARS * bar:
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=AMBER)
        else:
            draw.ellipse([cx - r, cy - r, cx + r, cy + r],
                         outline=TXT_FAINT, width=2)

    draw.text((900, 572), "midi key+pad+rec", font=F_MONO_B, fill=GREEN)
    status = f"lead: {cfg['voice']}   bpm: {int(bpm)}"
    draw.text((900, 602), status, font=F_PANEL, fill=TXT_DIM)
    i = int((card_offset + t_demo) * SR)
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


def demo_frame(cfg, t_demo, audio_buf, leads, drum_events, card_offset):
    img, draw = new_frame()
    bpm = cfg["bpm"]
    bar = 4 * (60.0 / bpm)

    pressed = {}
    for start, dur, midi, vel, hand in leads:
        if start <= t_demo < start + dur:
            pressed[midi] = hand
    lit = {}
    for start, pad in drum_events:
        if start <= t_demo < start + 0.20:
            lit[pad] = PAD_COLORS[pad]
    bar_f = t_demo / bar
    b = min(N_BARS - 1, int(bar_f))
    if t_demo < N_BARS * bar:
        st = _bar_state(b)
        if st == "REC":
            lit[5] = RED
        elif st == "OVERDUB":
            lit[6] = YELLOW

    captions = cfg.get("bar_captions")
    if captions:
        caption = captions[b] if t_demo < N_BARS * bar else \
            "▶  the full loop — play along!"
    else:
        caption = _default_caption(cfg, b, t_demo < N_BARS * bar)
    cap_color = {"REC": RED, "PLAY": GREEN, "OVERDUB": YELLOW}[_bar_state(b)] \
        if t_demo < N_BARS * bar else GREEN

    draw_header(draw, cfg, caption, cap_color)
    draw.text((24, 84), cfg["kb_caption"], font=F_SMALL, fill=TXT_DIM)
    draw_keyboard(draw, pressed)
    draw.text((24, 348), cfg["pad_caption"], font=F_SMALL, fill=TXT_DIM)
    draw_pads(draw, lit)
    draw_looper_panel(draw, cfg, t_demo, audio_buf, card_offset)
    return np.asarray(img, dtype=np.uint8)


def _default_caption(cfg, b, in_demo):
    """Build the 8 build-up captions from the song's layers."""
    riff = cfg.get("riff_name", "riff")
    bass = cfg.get("bass_name", "bass")
    extra = cfg.get("extra_name", "the extra layer")
    has_bass = bool(cfg.get("bass")) and cfg.get("bass_first_bar") is not None
    has_extra = bool(cfg.get("extra")) and cfg.get("extra_first_bar") is not None
    has_drums = bool(cfg.get("drums"))
    if not in_demo:
        return "▶  the full loop — play along!"
    if not has_drums:
        # live-play piece (e.g. The Entertainer): no beat to record
        seq = [
            "①  This one is played live — no loop needed",
            "②  Left hand: the low notes, beat 1",
            f"③  Right hand — the {riff} enters",
            "④  The melody is in",
            "⑤  Left hand: add the chords",
            "⑥  Both hands together",
            "⑦  Lean into the syncopation",
            "⑧  The full piece — play along!",
        ]
        return seq[b]
    seq = [
        "①  Press SPACE — record the beat on the LPD8 pads",
        "②  Press SPACE — the beat loops",
        f"③  Overdub (R) — play the {riff}, right hand",
        "④  The riff is now in the loop",
    ]
    if has_bass:
        seq += [
            f"⑤  Overdub — add the {bass}, left hand",
            "⑥  The bass joins the loop",
        ]
    else:
        seq += [
            "⑤  The riff loops — listen to it",
            "⑥  Hands off — let it ride",
        ]
    if has_extra:
        seq += [
            f"⑦  Overdub — add the {extra}",
            "⑧  All layers together — the full loop",
        ]
    else:
        seq += [
            "⑦  Play along — the loop is yours",
            "⑧  The full loop — play along!",
        ]
    return seq[b]


# --------------------------------------------------------------------------
# cards
# --------------------------------------------------------------------------
def intro_card(cfg):
    img, draw = new_frame()
    for i in range(15):
        x0 = 140 + i * 68
        draw.rectangle([x0, 470, x0 + 66, 600], outline=(40, 40, 56), width=2)
    for r in range(2):
        for c in range(4):
            x = 400 + c * 120
            y = 630 + r * 50
            draw.rounded_rectangle([x, y, x + 100, y + 38], radius=6,
                                   outline=(40, 40, 56), width=2)
    title = cfg["title"]
    tw = draw.textlength(title, font=F_CARD_H)
    draw.text(((W - tw) / 2, 150), title, font=F_CARD_H, fill=TXT)
    sub = cfg["artist"] + "  ·  looper + LPK25 + LPD8"
    sw = draw.textlength(sub, font=F_CARD_SUB)
    draw.text(((W - sw) / 2, 230), sub, font=F_CARD_SUB, fill=AMBER)
    bpm = int(cfg["bpm"])
    meta = f"{bpm} BPM   ·   {cfg['key_text']}"
    mw = draw.textlength(meta, font=F_CARD)
    draw.text(((W - mw) / 2, 285), meta, font=F_CARD, fill=TXT_DIM)
    tag = "a Cyran-style “every hit song on piano” tutorial"
    gw = draw.textlength(tag, font=F_SMALL)
    draw.text(((W - gw) / 2, 340), tag, font=F_SMALL, fill=TXT_FAINT)
    return np.asarray(img, dtype=np.uint8)


def setup_card(cfg):
    img, draw = new_frame()
    draw.text((80, 60), "Setup", font=F_CARD_H, fill=TXT)
    draw.rounded_rectangle([80, 160, 1200, 300], radius=10, fill=(10, 10, 16),
                           outline=PANEL_EDGE, width=2)
    draw.text((104, 184), "$ cd ~/looper/laptop-looper", font=F_CARD_MONO, fill=GREEN)
    draw.text((104, 224), "$ " + cfg["launch_cmd"], font=F_CARD_MONO, fill=TXT)
    draw.text((104, 264), "# status line must read:  midi key+pad+rec",
              font=F_CARD_MONO, fill=TXT_FAINT)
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


def outro_card(cfg):
    img, draw = new_frame()
    draw.text((80, 56), "The workflow", font=F_CARD_H, fill=TXT)
    steps = _outro_steps(cfg)
    y = 160
    for i, (text, col_name) in enumerate(steps):
        col = COLOR_BY_NAME[col_name]
        num = str(i + 1)
        draw.rounded_rectangle([88, y, 128, y + 40], radius=8, fill=col)
        nw = draw.textlength(num, font=F_CARD_B)
        draw.text((88 + (40 - nw) / 2, y + 6), num, font=F_CARD_B, fill=(20, 20, 26))
        draw.text((150, y + 6), text, font=F_CARD, fill=TXT)
        y += 66
    draw.text((88, y + 30),
              f"Full notes:  song-tutorials/{cfg['folder']}/TUTORIAL.md",
              font=F_SMALL, fill=TXT_FAINT)
    return np.asarray(img, dtype=np.uint8)


def _outro_steps(cfg):
    riff = cfg.get("riff_name", "riff")
    bass = cfg.get("bass_name", "bass")
    extra = cfg.get("extra_name", "the extra layer")
    has_bass = bool(cfg.get("bass")) and cfg.get("bass_first_bar") is not None
    has_extra = bool(cfg.get("extra")) and cfg.get("extra_first_bar") is not None
    has_drums = bool(cfg.get("drums"))
    steps = []
    if has_drums:
        steps.append(("Press SPACE — record the beat on the LPD8 pads", "red"))
        steps.append(("Press SPACE — the beat loops", "green"))
    steps.append((f"Overdub (R) — play the {riff}, right hand", "amber"))
    if has_bass:
        steps.append((f"Overdub — add the {bass}, left hand", "blue"))
    if has_extra:
        steps.append((f"Overdub — add the {extra}, then play it all together",
                      "yellow"))
    else:
        steps.append(("Play it all together — the full loop", "yellow"))
    return steps


# --------------------------------------------------------------------------
# assembly
# --------------------------------------------------------------------------
def make_video(cfg, out_path=None, frames_root=None):
    """Render one song's demo video. Returns the output path."""
    bpm = cfg["bpm"]
    beat = 60.0 / bpm
    bar = 4 * beat
    demo_dur = N_BARS * bar + TAIL
    total_dur = CARD1_DUR + CARD2_DUR + demo_dur + CARD3_DUR

    folder = cfg["folder"]
    work = os.path.join(frames_root or OUT_ROOT, folder)
    frames_dir = os.path.join(work, "frames")
    audio_wav = os.path.join(work, "audio.wav")
    if out_path is None:
        out_path = os.path.join(
            "/home/dietpi/looper/song-tutorials", folder, cfg["video_name"])

    print(f"=== {cfg['title']} ({folder}) ===")
    os.makedirs(frames_dir, exist_ok=True)
    leads, drum_events = build_events(cfg)
    print(f"score: {len(leads)} lead notes, {len(drum_events)} drum hits")

    demo_audio = render_audio(cfg, leads, drum_events)
    full_audio = write_wav(cfg, demo_audio, audio_wav)
    print(f"audio: {len(full_audio) / SR:.2f}s")

    intro = intro_card(cfg)
    setup = setup_card(cfg)
    outro = outro_card(cfg)

    n_intro = int(CARD1_DUR * FPS)
    n_setup = int(CARD2_DUR * FPS)
    n_demo = int(demo_dur * FPS)
    n_outro = int(CARD3_DUR * FPS)
    total_frames = n_intro + n_setup + n_demo + n_outro
    print(f"video: {total_frames} frames @ {FPS}fps  ({total_frames / FPS:.2f}s)")

    card_offset = CARD1_DUR + CARD2_DUR
    fade_in_n = int(0.5 * FPS)
    fade_out_n = int(0.5 * FPS)

    for f in range(total_frames):
        if f < n_intro:
            frame = intro
        elif f < n_intro + n_setup:
            frame = setup
        elif f < n_intro + n_setup + n_demo:
            t_demo = (f - n_intro - n_setup) / FPS
            frame = demo_frame(cfg, t_demo, demo_audio, leads, drum_events,
                               card_offset)
        else:
            frame = outro
        if f < fade_in_n:
            frame = (frame.astype(np.float32) * (f / fade_in_n)).astype(np.uint8)
        elif f >= total_frames - fade_out_n:
            k = (total_frames - 1 - f) / fade_out_n
            frame = (frame.astype(np.float32) * k).astype(np.uint8)
        Image.fromarray(frame).save(os.path.join(frames_dir, f"f{f:05d}.png"))
        if f % 150 == 0:
            print(f"  frame {f}/{total_frames}")

    print("frames done — encoding with ffmpeg")
    import subprocess
    cmd = [
        "ffmpeg", "-y",
        "-framerate", str(FPS), "-i", os.path.join(frames_dir, "f%05d.png"),
        "-i", audio_wav,
        "-c:v", "libx264", "-preset", "medium", "-crf", "19",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        "-shortest",
        out_path,
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL,
                   stderr=subprocess.DEVNULL)
    print(f"video written: {out_path}")
    return out_path
