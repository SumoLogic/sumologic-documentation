#!/usr/bin/env python3
"""Flag screenshots that break the Screenshots guidance in the style guide.

Checks each image path passed on the command line:
  * Large empty horizontal band in the middle of the image
    (the middle should be cropped out).
  * File size over 2MB.

Emits GitHub Actions annotations: errors with --strict (exit 1 if anything is
flagged), warnings without it (exit 0).
"""
import os
import sys

import numpy as np
from PIL import Image

MAX_BYTES = 2 * 1024 * 1024
# A pixel is an "edge" when it differs from its neighbor by more than this (0-255 grayscale).
EDGE_DELTA = 12
# A row or column with at most this many edges counts as empty (borders only, no content).
MAX_EDGES_EMPTY = 12
# An empty band is flagged when it is at least this fraction of the image and this many pixels.
MIN_BAND_FRACTION = 0.30
MIN_BAND_PIXELS = 150
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def empty_bands(gray, axis):
    """Return (start, end) runs of empty rows (axis=0) or columns (axis=1), excluding the edges."""
    arr = gray if axis == 0 else gray.T
    edges = (np.abs(np.diff(arr.astype(np.int16), axis=1)) > EDGE_DELTA).sum(axis=1)
    empty = edges <= MAX_EDGES_EMPTY
    runs, start = [], None
    for i, is_empty in enumerate(empty):
        if is_empty and start is None:
            start = i
        elif not is_empty and start is not None:
            runs.append((start, i))
            start = None
    if start is not None:
        runs.append((start, len(empty)))
    # Margins touching the image edge are not "middle" space.
    return [(s, e) for s, e in runs if s > 0 and e < len(empty)]


def check(path):
    problems = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        problems.append(f"File is {size / 1024 / 1024:.1f}MB. Keep images under 2MB.")
    try:
        img = Image.open(path)
        gray = np.asarray(img.convert("L"))
    except Exception as exc:  # unreadable or unsupported file
        return [f"Could not analyze image: {exc}"]
    height = gray.shape[0]
    # Horizontal bands only. Vertical gutters between side-by-side panels are normal UI layout.
    for start, end in empty_bands(gray, 0):
        length = end - start
        if length >= MIN_BAND_PIXELS and length / height >= MIN_BAND_FRACTION:
            problems.append(
                f"Empty horizontal band of {length}px ({length / height:.0%} of the image) "
                f"at {start}-{end}px. Crop out the empty space in the middle and join the remaining parts."
            )
    return problems


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    strict = "--strict" in sys.argv
    level = "error" if strict else "warning"
    flagged = 0
    for path in args:
        if os.path.splitext(path)[1].lower() not in IMAGE_EXTS or not os.path.isfile(path):
            continue
        problems = check(path)
        for problem in problems:
            print(f"::{level} file={path}::{path}: {problem} See https://www.sumologic.com/help/docs/contributing/style-guide/#screenshots")
        if problems:
            flagged += 1
        else:
            print(f"OK {path}")
    print(f"{flagged} image(s) flagged.")
    return 1 if strict and flagged else 0


if __name__ == "__main__":
    sys.exit(main())
