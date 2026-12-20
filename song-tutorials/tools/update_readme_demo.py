#!/usr/bin/env python3
"""Add a "Demo" column to the song-tutorials README index (idempotent).

Appends a `▶ demo` link to each song's row in "The set, in video order" table,
pointing at that song's animated demo .mp4. A row is only linked once its video
actually exists on disk; rows that already carry a demo link are skipped, so
this is safe to re-run. Use --dry-run to preview without writing.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from add_demo_links import VIDEOS  # folder -> video filename

BASE = "/home/dietpi/looper/song-tutorials"
README = os.path.join(BASE, "README.md")

def demo_cell(folder: str) -> str:
    video = VIDEOS.get(folder)
    if not video:
        return ""
    if not os.path.exists(os.path.join(BASE, folder, video)):
        return ""
    return f" [▶ demo]({folder}/{video}) |"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    with open(README) as f:
        lines = f.read().split("\n")

    out = []
    in_table = False
    header_done = False
    changed = 0
    for line in lines:
        stripped = line.strip()
        # detect the table header / separator
        if stripped.startswith("| # | Folder |") and "Demo" not in stripped:
            out.append(line.rstrip() + " Demo |")
            in_table = True
            header_done = False
            continue
        if in_table and not header_done and re.match(r"^\|[-| ]+\|$", stripped):
            out.append(line.rstrip() + "------|")
            header_done = True
            continue
        # data row?
        if in_table and header_done and re.match(r"^\|\s*\d+\s*\|", stripped):
            m = re.search(r"\[`?([a-z0-9-]+)`?\]\(", line)
            folder = m.group(1) if m else None
            if folder and "▶ demo" not in line:
                cell = demo_cell(folder)
                if cell:
                    out.append(line.rstrip() + cell)
                    changed += 1
                    continue
            out.append(line)
            continue
        # end of table (blank or non-table line after we started)
        if in_table and header_done and stripped and not stripped.startswith("|"):
            in_table = False
        out.append(line)

    if args.dry_run:
        print(f"[dry-run] would update {changed} rows")
        for line in out:
            if "▶ demo" in line or "Demo" in line:
                print("  " + line)
        return

    with open(README, "w") as f:
        f.write("\n".join(out))
    print(f"README updated: {changed} rows now have a demo link")


if __name__ == "__main__":
    main()
