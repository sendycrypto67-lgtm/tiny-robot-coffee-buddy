#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy — make.fun entry.

Writes the entry artwork to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).

The artwork is a single square PNG of the cutest tiny robot buddy holding a
cup of coffee: a round cream-and-copper robot with huge glossy eyes, a
hand-knitted mustard scarf, both hands wrapped around a big steaming
terracotta mug, sitting on a giant roasted coffee bean. Warm cozy palette,
clean tidy edges, one clear subject that reads as a game icon at small size.

This program does no drawing and no network access. It ships the finished
artwork as entry.png beside it, checks the competition gate itself (whole
PNG, at most 1 MiB, exactly 1024 by 1024), and copies it byte for byte to
the output directory, verifying the copy is identical before it reports
success.
"""

import hashlib
import os
import shutil
import struct
import sys
import tempfile

MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(path):
    """Return (width, height) parsed from a PNG file's IHDR chunk."""
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file: bad magic bytes")
    if header[12:16] != b"IHDR":
        raise ValueError("not a PNG file: first chunk is not IHDR")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    # The grader sets MAKEFUN_OUTPUT_DIR; local runs default to /output,
    # which matches the competition's "/output/entry.png" requirement.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dest = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(source):
        print("entry.png missing beside main.py", file=sys.stderr)
        return 1

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1

    width, height = read_png_size(source)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(
            f"entry.png is {width}x{height}, gate needs "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}",
            file=sys.stderr,
        )
        return 1

    with open(source, "rb") as f:
        digest = hashlib.md5(f.read()).hexdigest()

    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".png")
    try:
        with os.fdopen(fd, "wb") as tmp:
            with open(source, "rb") as src:
                shutil.copyfileobj(src, tmp)
        with open(tmp_path, "rb") as f:
            if hashlib.md5(f.read()).hexdigest() != digest:
                raise ValueError("copy is not byte-identical to entry.png")
        os.replace(tmp_path, dest)
    except Exception:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    print(f"gate: {width}x{height}, {size} bytes, inside the gate")
    print(f"wrote {dest} (md5 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
