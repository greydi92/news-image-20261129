"""Entrypoint: hand in the pre-rendered front page as entry.png.

Usage:
    python3 main.py [output-path]

With no argument the image goes to entry.png next to this file.
MAKEFUN_OUTPUT_DIR (or ENTRY_OUTPUT) overrides the destination, which
is how the grader hands the image in: MAKEFUN_OUTPUT_DIR=<dir> writes
<dir>/entry.png.

The image itself is rendered by draw_image.py (Pillow) and shipped in
this repo as entry.png; every render writes the same bytes, so the
shipped file is the entry. This entrypoint is stdlib-only on purpose:
the grader runs a bare python3 with no Pillow and no system fonts, so
it only copies the shipped PNG to the destination instead of rendering.
"""

import os
import shutil
import sys


def pick_target(argv):
    """Where the PNG goes: CLI arg, then env, then beside this file."""
    if len(argv) > 1:
        return argv[1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.png")
    env_out = os.environ.get("ENTRY_OUTPUT")
    if env_out:
        if env_out.lower().endswith((".png", ".jpg", ".jpeg")):
            return env_out
        return os.path.join(env_out, "entry.png")
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    target = pick_target(argv)
    # No-arg local run: target is the shipped file itself, nothing to do.
    if os.path.abspath(source) == os.path.abspath(target):
        print(f"entry.png already at {target}")
        return 0
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    print(f"wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
