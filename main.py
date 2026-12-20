#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist (remake, wordless image).

The picture beside this file is a flat, bold-outlined cartoon: the
guard dog has joined the gang. Security cap still on, burglar mask
over his eyes, tongue out and tail wagging, he holds an enormous
sack wide open with both paws while a tiny raccoon on the kitchen
counter tips a giant cookie jar and pours an avalanche of cookies,
pretzels, sausages and cheese straight into it. A cookie bounces
off the dog's nose; he could not be prouder. No text, captions,
labels or lettering anywhere in the frame.
"""

import os
import shutil
import sys

PICTURE = "entry.png"
MAX_BYTES = 1_048_576  # gate: at most 1 MiB, at most 1024x1024


def find_picture() -> str:
    """Locate the picture beside this file, else in the cwd."""
    beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), PICTURE)
    for candidate in (beside, PICTURE):
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError(f"{PICTURE} not found beside main.py")


def check_gate(path: str) -> int:
    """Verify the PNG signature and the 1 MiB size gate."""
    with open(path, "rb") as handle:
        signature = handle.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry is not a whole PNG")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"entry is {size} bytes, gate is {MAX_BYTES}")
    return size


def main() -> int:
    source = find_picture()
    size = check_gate(source)
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    destination = os.path.join(directory, PICTURE)
    shutil.copyfile(source, destination)
    print(f"copied {size}/{MAX_BYTES} bytes to {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
