#!/usr/bin/env python3
"""news-image-20261129 entry (Python 3.13, standard library only).

The image is entry.png beside this file; the program copies it to
/output/entry.png (or MAKEFUN_OUTPUT_DIR outside the grader). No network,
no randomness, no writes besides the one copy: two runs write
byte-identical output.

Run it with:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"


def picture_refusals(path: Path) -> list[str]:
    """Each gate limit entry.png is past, one line each; empty when within them.

    Reads the PNG signature + IHDR (or a JPEG frame header) from the file's
    first bytes. The gate checks the whole file besides, so passing here is
    no promise — it only shows a local run the problem before submitting.
    """
    data = path.read_bytes()
    found: list[str] = []
    if len(data) > 1_048_576:
        found.append(f"picture cap: entry.png is {len(data):,} bytes (max 1,048,576)")
    size = picture_size(data)
    if size is None:
        found.append("picture: entry.png is neither a PNG nor a JPEG whose size can be read")
    elif size[0] > 1024 or size[1] > 1024:
        found.append(f"picture cap: entry.png is {size[0]}x{size[1]} pixels (max 1024x1024)")
    return found


def picture_size(b: bytes) -> tuple[int, int] | None:
    """A PNG's or JPEG's width and height from its first bytes, or None."""
    if len(b) >= 24 and b[:8] == b"\x89PNG\r\n\x1a\n" and b[12:16] == b"IHDR":
        w = int.from_bytes(b[16:20], "big")
        h = int.from_bytes(b[20:24], "big")
        return (w, h)
    if len(b) < 3 or b[0] != 0xFF or b[1] != 0xD8 or b[2] != 0xFF:
        return None
    at = 2
    while at + 9 <= len(b) and b[at] == 0xFF:
        m = b[at + 1]
        if m == 0xFF:
            at += 1
        elif m == 0x01 or 0xD0 <= m <= 0xD8:
            at += 2
        elif 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
            h = (b[at + 5] << 8) | b[at + 6]
            w = (b[at + 7] << 8) | b[at + 8]
            return (w, h)
        elif m == 0xD9 or m == 0xDA:
            return None
        else:
            at += 2 + ((b[at + 2] << 8) | b[at + 3])
    return None


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    for line in picture_refusals(SRC):
        print(f"main.py: {line}", file=sys.stderr)


if __name__ == "__main__":
    main()
