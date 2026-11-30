"""Entrypoint: render the front page and write entry.png.

Usage:
    python3 main.py [output-path]

With no argument the image goes to entry.png next to this file.
MAKEFUN_OUTPUT_DIR (or ENTRY_OUTPUT) overrides the destination, which
is how the grader hands the image in: MAKEFUN_OUTPUT_DIR=<dir> writes
<dir>/entry.png. The render is deterministic, so every run writes the
same bytes.
"""

import os
import sys

# The grader runs `python3 -P -s main.py`, which keeps the script's own
# directory off sys.path, so the sibling import below would fail.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import draw_image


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
    target = pick_target(argv)
    image = draw_image.build_page()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    image.save(target, format="PNG")
    print(f"wrote {target} ({image.width}x{image.height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
