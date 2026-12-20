#!/usr/bin/env python3
"""Emit the judged picture for the snack-heist remake.

One frame, no words in it: the guard dog has defected. Cap and vest
say security; the burglar mask, the wagging tail and the enormous
sack he is holding open say accomplice. Above him on the counter a
raccoon empties a cookie jar in a falling avalanche of snacks, and
the dog, cookie bouncing off his nose, has never been prouder.

This program only has to hand that picture to the scorer intact,
so it checks the two gate facts itself (a whole PNG, at most
1 MiB, at most 1024 by 1024) before copying a single byte.
"""

import os
import struct
import sys

GATE_BYTES = 1_048_576
GATE_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def picture_path():
    """The PNG lives next to this file; fall back to the cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    for candidate in (os.path.join(here, "entry.png"), "entry.png"):
        if os.path.exists(candidate):
            return candidate
    raise SystemExit("entry.png is missing")


def read_header(path):
    """Return (width, height, size) from the PNG IHDR chunk."""
    with open(path, "rb") as handle:
        head = handle.read(24)
    if len(head) < 24 or head[:8] != PNG_MAGIC or head[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a whole PNG")
    width, height = struct.unpack(">II", head[16:24])
    return width, height, os.path.getsize(path)


def enforce_gate(width, height, size):
    """Refuse anything the scorer would mark invalid."""
    if size > GATE_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over {GATE_BYTES}")
    if width > GATE_SIDE or height > GATE_SIDE:
        raise SystemExit(f"entry.png is {width}x{height}, over {GATE_SIDE}")


def emit(source):
    """Copy the picture bytes to the output directory, unchanged."""
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    with open(source, "rb") as reader:
        payload = reader.read()
    with open(target, "wb") as writer:
        writer.write(payload)
    return target, len(payload)


def main():
    # Deterministic by construction: same input file, same bytes out,
    # no network, no clock, no randomness anywhere in this program.
    source = picture_path()
    width, height, size = read_header(source)
    enforce_gate(width, height, size)
    target, written = emit(source)
    print(f"entry.png {width}x{height} {written} bytes -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
