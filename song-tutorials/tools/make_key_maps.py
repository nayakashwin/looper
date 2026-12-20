#!/usr/bin/env python3
"""
Generate LPK25 keyboard maps for the song tutorials.

Outputs, into ../keys/ :
  - lpk25-map.png        the full 25-key reference map (every key labelled)
  - <song>.png           per-song "keys to press" maps (RH amber, LH blue)
  - <song>.txt           the same info as an ASCII map (terminal fallback)

Usage:  python3 make_key_maps.py
"""
import os
import re
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "keys")
os.makedirs(OUT, exist_ok=True)

FONT_DIR = "/usr/share/matplotlib/mpl-data/fonts/ttf"
F_TITLE = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_LABEL = os.path.join(FONT_DIR, "DejaVuSans.ttf")
F_SMALL = os.path.join(FONT_DIR, "DejaVuSans.ttf")

# ---------------------------------------------------------------- keyboard ---
# White keys, low -> high (the LPK25 spans C3..C5, 25 keys total).
WHITE = ["C3", "D3", "E3", "F3", "G3", "A3", "B3",
         "C4", "D4", "E4", "F4", "G4", "A4", "B4", "C5"]
# Black keys: (name, index of the white key to their LEFT).
BLACK = [("C#3", 0), ("D#3", 1), ("F#3", 3), ("G#3", 4), ("A#3", 5),
         ("C#4", 7), ("D#4", 8), ("F#4", 10), ("G#4", 11), ("A#4", 12)]
ALL_KEYS = set(WHITE) | {b[0] for b in BLACK}

FLAT2SHARP = {"Db": "C#", "Eb": "D#", "Gb": "F#", "Ab": "G#", "Bb": "A#"}


def canon(note):
    """Normalise a note name to the canonical sharp spelling, e.g. Eb4 -> D#4."""
    note = note.strip().replace("♯", "#").replace("♭", "b")
    m = re.match(r"^([A-Ga-g])(#|b)?(\d)$", note)
    if not m:
        raise ValueError(f"bad note: {note!r}")
    letter, acc, octv = m.group(1).upper(), m.group(2) or "", m.group(3)
    if acc == "b":
        rep = FLAT2SHARP.get(letter + "b")
        if rep:
            letter, acc = rep[0], "#"
    name = f"{letter}{acc}{octv}"
    if name not in ALL_KEYS:
        raise ValueError(f"note {note!r} -> {name!r} is off the LPK25 (C3..C5)")
    return name


# ------------------------------------------------------------------- PNG ----
WW, WH = 64, 300          # white key width / height
BW, BH = 40, 186          # black key width / height
ML, MT = 34, 86           # left margin, top margin (title space)
CANVAS_W = ML * 2 + 15 * WW
CANVAS_H = MT + WH + 118  # + legend / middle-C caption

AMBER = (255, 152, 0)     # right hand
BLUE = (33, 150, 243)     # left hand
AMBER_D = (190, 110, 0)
BLUE_D = (20, 110, 180)
W_FILL = (252, 252, 252)
W_LINE = (140, 140, 140)
B_FILL = (38, 38, 38)
B_LINE = (0, 0, 0)


def _font(path, size):
    return ImageFont.truetype(path, size)


def draw_keyboard(rh, lh, title, outpath, caption=None):
    rh = {canon(n) for n in rh}
    lh = {canon(n) for n in lh} - rh  # right hand wins on overlap

    img = Image.new("RGB", (CANVAS_W, CANVAS_H), (250, 250, 248))
    d = ImageDraw.Draw(img)

    f_title = _font(F_TITLE, 30)
    f_lab = _font(F_LABEL, 17)
    f_black = _font(F_SMALL, 12)
    f_leg = _font(F_LABEL, 17)
    f_small = _font(F_SMALL, 14)

    # title
    tw = d.textlength(title, font=f_title)
    d.text(((CANVAS_W - tw) / 2, 22), title, fill=(30, 30, 30), font=f_title)
    if caption:
        cw = d.textlength(caption, font=f_small)
        d.text(((CANVAS_W - cw) / 2, 58), caption, fill=(110, 110, 110), font=f_small)

    # white keys
    for i, wn in enumerate(WHITE):
        x0 = ML + i * WW
        x1 = x0 + WW
        y0, y1 = MT, MT + WH
        if wn in rh:
            fill, line = AMBER, AMBER_D
        elif wn in lh:
            fill, line = BLUE, BLUE_D
        else:
            fill, line = W_FILL, W_LINE
        d.rectangle([x0, y0, x1, y1], fill=fill, outline=line, width=2)
        # label near the bottom of the white key
        lw = d.textlength(wn, font=f_lab)
        col = (20, 20, 20)
        d.text((x0 + (WW - lw) / 2, y1 - 30), wn, fill=col, font=f_lab)

    # black keys (drawn on top)
    for bn, wi in BLACK:
        cx = ML + (wi + 1) * WW
        x0, x1 = cx - BW // 2, cx + BW // 2
        y0, y1 = MT, MT + BH
        if bn in rh:
            fill, line = AMBER, AMBER_D
        elif bn in lh:
            fill, line = BLUE, BLUE_D
        else:
            fill, line = B_FILL, B_LINE
        d.rectangle([x0, y0, x1, y1], fill=fill, outline=line, width=2)
        lw = d.textlength(bn, font=f_black)
        col = (255, 255, 255) if fill == B_FILL else (20, 20, 20)
        d.text((cx - lw / 2, y1 - 22), bn, fill=col, font=f_black)

    # middle-C marker
    c4_x = ML + 7 * WW + WW // 2
    d.line([c4_x, MT + WH + 4, c4_x, MT + WH + 16], fill=(200, 0, 0), width=3)
    d.text((c4_x + 8, MT + WH + 2), "middle C (C4)", fill=(200, 0, 0), font=f_small)

    # legend
    ly = MT + WH + 44
    lx = ML
    def swatch(x, color, text):
        d.rectangle([x, ly, x + 20, ly + 20], fill=color, outline=(80, 80, 80))
        d.text((x + 28, ly - 1), text, fill=(40, 40, 40), font=f_leg)
        return x + 28 + d.textlength(text, font=f_leg) + 34
    lx = swatch(lx, AMBER, "right hand — melody / riff")
    if lh:
        lx = swatch(lx, BLUE, "left hand — bass / chords")
    else:
        d.text((lx, ly - 1), "(no separate left-hand notes)", fill=(150, 150, 150), font=f_leg)

    img.save(outpath)
    return outpath


# ------------------------------------------------------------------ ASCII ---
def ascii_map(rh, lh):
    """A compact full-keyboard ASCII map. ^ = right hand, o = left hand."""
    rh = {canon(n) for n in rh}
    lh = {canon(n) for n in lh} - rh
    W = 74
    bkmark = [" "] * W
    bklabel = [" "] * W
    wklabel = [" "] * W
    wkmark = [" "] * W

    for i, wn in enumerate(WHITE):
        col = 5 * i
        for j, ch in enumerate(wn):
            wklabel[col + j] = ch
        if wn in rh:
            wkmark[col + 1] = "^"
        elif wn in lh:
            wkmark[col + 1] = "o"

    for bn, wi in BLACK:
        center = 5 * wi + 3          # middle of the gap after white key wi
        start = center - 1
        for j, ch in enumerate(bn):
            if 0 <= start + j < W:
                bklabel[start + j] = ch
        if bn in rh:
            bkmark[center] = "^"
        elif bn in lh:
            bkmark[center] = "o"

    lines = [
        "".join(bkmark).rstrip(),
        "".join(bklabel).rstrip(),
        "".join(wklabel).rstrip(),
        "".join(wkmark).rstrip(),
        "^ = right hand    o = left hand    (blank = don't press)",
    ]
    return "\n".join(lines)


# ------------------------------------------------------------------ songs ---
# (folder, title, right-hand notes, left-hand notes)
SONGS = [
    ("01-in-da-club", "In Da Club", ["C#4", "E4"], ["C#3", "D#3", "F#3"]),
    ("02-the-real-slim-shady", "The Real Slim Shady",
     ["C4", "Eb4", "G4", "Ab4", "C5"], ["C3", "G3"]),
    ("03-still-dre", "Still D.R.E.",
     ["E3", "G3", "B3", "D4", "E4", "G4"], ["E3", "A3", "B3"]),
    ("04-take-on-me", "Take On Me",
     ["B3", "D4", "E4", "F#4", "G#4", "A4", "B4"], ["A3", "E3"]),
    ("05-axel-f", "Axel F",
     ["C4", "C#4", "Eb4", "F4", "G4", "G#4", "Bb4"], ["F3", "Eb3"]),
    ("06-jump", "Jump", ["C4", "D4", "E4", "G4", "A4"], ["C3", "G3", "F3"]),
    ("07-sandstorm", "Sandstorm", ["E4", "F4", "B4"], ["E3"]),
    ("08-better-off-alone", "Better Off Alone",
     ["C3", "E3", "G3", "A3", "B3"], []),
    ("09-everytime-we-touch", "Every Time We Touch",
     ["F3", "Ab3", "Bb3", "C4", "F4"], ["F3"]),
    ("10-heaven", "Heaven", ["C4", "D4", "E4", "F4", "G4"], ["C3"]),
    ("11-yeah", "Yeah!", ["D4", "A#3", "A4", "Bb4"], ["G3"]),
    ("12-blinding-lights", "Blinding Lights",
     ["Bb4", "F4", "G4", "Eb4", "C4"], ["C3"]),
    ("13-humble", "HUMBLE.", ["Eb4", "Ab4"], ["Eb3", "Ab3"]),
    ("14-blue-da-ba-dee", "Blue (Da Ba Dee)",
     ["Bb3", "D4", "G4", "C4", "F4", "A4", "Eb4"], ["G3", "F3", "Eb3", "C3"]),
    ("15-cyran-original", "Cyran's Original — suggested riff",
     ["A4", "C5", "B4", "E4"], ["A3"]),
    ("16-tarantella-napoletana", "Tarantella Napoletana",
     ["G4", "A4", "B4"], ["A3", "E4"]),
    ("17-the-entertainer", "The Entertainer",
     ["D4", "E4", "C4", "A4", "B4", "G4", "Eb4"], ["C3", "G3"]),
    # Organ Donor: no transcription exists — show the low region the hook lives in.
    ("18-organ-donor", "Organ Donor — ear skeleton",
     ["C3", "D3", "D#3", "E3", "F3", "F#3", "G3", "G#3", "A3", "A#3"], []),
]


def main():
    # master reference map (no highlights)
    draw_keyboard([], [], "The Akai LPK25 — all 25 keys (C3 to C5)",
                  os.path.join(OUT, "lpk25-map.png"),
                  caption="every key labelled — left = low, right = high")
    with open(os.path.join(OUT, "lpk25-map.txt"), "w") as f:
        f.write(ascii_map([], []) + "\n")

    for folder, title, rh, lh in SONGS:
        png = os.path.join(OUT, f"{folder}.png")
        cap = None
        if folder == "18-organ-donor":
            cap = "no transcription exists — the hook lives in this low region; find it by ear"
        draw_keyboard(rh, lh, f"{title} — keys to press", png, caption=cap)
        txt = ascii_map(rh, lh)
        with open(os.path.join(OUT, f"{folder}.txt"), "w") as f:
            f.write(txt + "\n")
        print(f"  {folder}: {len({canon(n) for n in rh})} RH + "
              f"{len({canon(n) for n in lh})} LH keys")

    print(f"\nWrote {len(SONGS) + 1} maps to {os.path.normpath(OUT)}")


if __name__ == "__main__":
    main()