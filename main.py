#!/usr/bin/env python3
"""News-image entry: copy the front page to /output/entry.png.

The image (entry.png, 1024x1024) was drawn for this entry: it sums up the
world news of Friday 4 December 2026 as a newspaper front page. This program
uses only the Python standard library, takes no network, and writes the same
bytes on every run, because it copies one fixed file.

Run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Width and height from the PNG header, or None when it is not a PNG.

    Also refuses a truncated file: a whole PNG ends with the IEND chunk.
    """
    with open(path, "rb") as fh:
        head = fh.read(33)
        fh.seek(-12, os.SEEK_END)
        tail = fh.read(12)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    if tail[4:8] != b"IEND":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    size = os.path.getsize(src)
    dims = png_size(src)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes (max {MAX_BYTES})", file=sys.stderr)
        return 1
    if dims is None or dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        print(f"entry.png size {dims} is past the {MAX_SIDE}x{MAX_SIDE} cap",
              file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({size} bytes, {dims[0]}x{dims[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
