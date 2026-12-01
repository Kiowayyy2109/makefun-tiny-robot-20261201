#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy Art Jam.

Writes the entry picture -- an AI-generated image of a tiny round robot
buddy holding a steaming cup of coffee, glowing expressive face, warm
cream/caramel/teal palette -- to $MAKEFUN_OUTPUT_DIR/entry.png
(fallback /output/entry.png).

The picture ships inside this repository as entry.png and is copied
byte-for-byte; the program performs no generation, no network access,
and no randomness. Python 3 standard library only.
"""

import os
import shutil
import sys

IMAGE_NAME = "entry.png"
EXPECTED_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, IMAGE_NAME)
    if not os.path.isfile(src):
        raise FileNotFoundError("bundled image %s is missing" % IMAGE_NAME)
    with open(src, "rb") as fh:
        magic = fh.read(len(EXPECTED_MAGIC))
    if magic != EXPECTED_MAGIC:
        raise ValueError("bundled image is not a PNG file")

    out_target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.png"
    out_path = (
        out_target
        if out_target.endswith(".png")
        else os.path.join(out_target, "entry.png")
    )
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    shutil.copyfile(src, out_path)

    # Verify the gate on what was actually written: a PNG file,
    # byte-identical to the bundled picture, at most 1 MiB, and
    # 1024 by 1024 pixels (dimensions read from the PNG IHDR chunk).
    with open(src, "rb") as fh:
        expected = fh.read()
    with open(out_path, "rb") as fh:
        written = fh.read()
    if written != expected:
        raise ValueError("written entry.png does not match the picture")
    if not written.startswith(EXPECTED_MAGIC):
        raise ValueError("written entry.png is not a PNG file")
    if len(written) > 1048576:
        raise ValueError("written entry.png exceeds the 1 MiB cap")
    # PNG IHDR: 8-byte signature, 4-byte length, "IHDR", then width/height.
    if written[12:16] != b"IHDR":
        raise ValueError("written entry.png has no IHDR chunk")
    width = int.from_bytes(written[16:20], "big")
    height = int.from_bytes(written[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(
            "written entry.png is %dx%d, expected 1024x1024" % (width, height)
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
