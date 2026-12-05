#!/usr/bin/env python3
"""make.fun news-image-20261204 entry (Python 3.13, standard library only).

The image is entry.png beside this file: a newspaper front-page
infographic summing up the world news of Friday 4 December 2026,
drawn by gen_image.py (PIL, run at build time) and shipped here.
This program copies it to /output/entry.png.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_dimensions(path):
    """(width, height) from a PNG's IHDR, or None when it is not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def check(path):
    """Every gate limit the picture breaks, as plain strings."""
    size = os.path.getsize(path)
    dims = png_dimensions(path)
    found = []
    if size > MAX_BYTES:
        found.append(f"picture cap: entry.png is {size:,} bytes "
                     f"(max {MAX_BYTES:,})")
    if dims is None:
        found.append("picture: entry.png is not a PNG")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        found.append(f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels "
                     f"(max {MAX_SIDE}x{MAX_SIDE})")
    return size, dims, found


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)

    # The gate's limits, checked here so a local run shows a refusal early.
    size, dims, problems = check(dest)
    if problems:
        print(f"main.py: copied entry.png ({size:,} bytes), but the gate "
              f"refuses it ({len(problems)} reason"
              f"{'s' if len(problems) != 1 else ''}):", file=sys.stderr)
        for problem in problems:
            print(f"  {problem}", file=sys.stderr)
        return 1
    print(f"main.py: wrote {dest} ({size:,} bytes, {dims[0]}x{dims[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
