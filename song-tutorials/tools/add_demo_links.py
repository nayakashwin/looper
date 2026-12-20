#!/usr/bin/env python3
"""Insert a **Demo:** video link into each song tutorial's header (idempotent).

The link goes right after the existing `> **Video:**` line. A song is only
linked once its .mp4 actually exists on disk, and songs that already carry a
**Demo:** line are skipped, so this is safe to re-run.
"""
import os

BASE = "/home/dietpi/looper/song-tutorials"

# folder -> video filename (must match song_configs.py video_name)
VIDEOS = {
    "01-in-da-club": "in-da-club-demo.mp4",
    "02-the-real-slim-shady": "slim-shady-demo.mp4",
    "03-still-dre": "still-dre-demo.mp4",
    "04-take-on-me": "take-on-me-demo.mp4",
    "05-axel-f": "axel-f-demo.mp4",
    "06-jump": "jump-demo.mp4",
    "07-sandstorm": "sandstorm-demo.mp4",
    "08-better-off-alone": "better-off-alone-demo.mp4",
    "09-everytime-we-touch": "everytime-we-touch-demo.mp4",
    "10-heaven": "heaven-demo.mp4",
    "11-yeah": "yeah-demo.mp4",
    "12-blinding-lights": "blinding-lights-demo.mp4",
    "13-humble": "humble-demo.mp4",
    "14-blue-da-ba-dee": "blue-da-ba-dee-demo.mp4",
    "15-cyran-original": "cyran-original-demo.mp4",
    "16-tarantella-napoletana": "tarantella-demo.mp4",
    "17-the-entertainer": "entertainer-demo.mp4",
    "18-organ-donor": "organ-donor-demo.mp4",
}

DEMO_LINES = [
    "> **Demo:** [{v}]({v}) — animated walkthrough:",
    "> LPK25 keys, LPD8 pads and the looper transport, all in sync with the part.",
]


def main():
    for folder, video in VIDEOS.items():
        path = os.path.join(BASE, folder, "TUTORIAL.md")
        if not os.path.exists(path):
            print(f"MISSING tutorial: {path}")
            continue
        with open(path) as f:
            text = f.read()
        if "**Demo:**" in text:
            print(f"skip (already linked): {folder}")
            continue
        vpath = os.path.join(BASE, folder, video)
        if not os.path.exists(vpath):
            print(f"WARN: video missing, not linking: {vpath}")
            continue
        lines = text.split("\n")
        out = []
        inserted = False
        for line in lines:
            out.append(line)
            if not inserted and line.startswith("> **Video:**"):
                out.extend(dl.format(v=video) for dl in DEMO_LINES)
                inserted = True
        if not inserted:
            print(f"WARN: no '> **Video:**' line found in {folder}")
            continue
        with open(path, "w") as f:
            f.write("\n".join(out))
        print(f"linked: {folder} -> {video}")


if __name__ == "__main__":
    main()
