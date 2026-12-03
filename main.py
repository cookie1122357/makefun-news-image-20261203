#!/usr/bin/env python3
"""Entry for make.fun: "Sum up 3 December's world news in one image".

The entry image is bundled in this repository as entry.png (a 1024x1024
infographic drawn for this bounty: three stories from Thursday 3 December
2026). Running this program copies that image to the output directory as
entry.png, byte for byte. No network access, no randomness, no timestamps:
every run writes identical bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_path():
    """Where the graded image goes: /output on the grader, or the local
    override when testing outside it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.png")


def main():
    # The grader runs this program twice; both runs must produce the
    # same bytes, which a plain copy guarantees.
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(SOURCE, dest)


if __name__ == "__main__":
    main()
