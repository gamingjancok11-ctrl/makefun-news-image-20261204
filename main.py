#!/usr/bin/env python3
"""Entry program for news-image-20261204 (Python 3.13, standard library only).

The picture of Friday 4 December 2026's world news ships beside this file as
entry.png (rendered locally by render.py); this program copies those exact
bytes to the output directory. Outside the grader, MAKEFUN_OUTPUT_DIR stands
in for /output, e.g.  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1048576
MAX_SIDE = 1024


def png_dimensions(data):
    """(width, height) from a PNG header, or None if data is not a PNG."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    if not SOURCE.is_file():
        print(f"missing picture beside main.py: {SOURCE.name}", file=sys.stderr)
        return 1
    data = SOURCE.read_bytes()
    dims = png_dimensions(data)
    if dims is None:
        print("entry.png is not a PNG", file=sys.stderr)
    else:
        width, height = dims
        if width < 1 or height < 1:
            print(f"entry.png has empty dimensions {width}x{height}", file=sys.stderr)
        elif len(data) > MAX_BYTES or width > MAX_SIDE or height > MAX_SIDE:
            print(
                f"entry.png is {len(data)} bytes, {width}x{height}px; "
                f"gate allows {MAX_BYTES} bytes, {MAX_SIDE}x{MAX_SIDE}px",
                file=sys.stderr,
            )
    shutil.copyfile(SOURCE, out_dir / "entry.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
