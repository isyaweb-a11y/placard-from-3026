#!/usr/bin/env python3
"""Placard from 3026 — writes the museum wall card to /output/entry.txt."""

import os

# The line is the whole entry: one deadpan museum wall card from the year 3026
# explaining a 2026 remote control — a ritual object, mostly lost to cushions.
ENTRY = "Remote control, 2026. Ritual object. Humans pressed its buttons to summon light, sound, and arguments about what to watch. Most were lost between couch cushions; this one survived."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
