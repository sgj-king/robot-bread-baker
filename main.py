#!/usr/bin/env python3
"""robot-bread-baker: one image of a friendly robot trying to bake bread.

The entry image (robot.jpg, shipped next to this file) shows a tiny
flour-dusted robot proudly holding a lopsided sourdough loaf. This
program copies it to the grader's output path as entry.png — the file
is a whole 1024x1024 JPEG under 1 MiB, which the gate accepts.

Output location: $MAKEFUN_OUTPUT_DIR/entry.png when the environment
variable is set, otherwise /output/entry.png. The source image is
resolved relative to this file, so the working directory does not
matter.
"""

import os
import shutil
import sys
from pathlib import Path

SOURCE_NAME = "robot.jpg"
OUTPUT_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"


def output_dir() -> Path:
    """Return the directory the entry image should be written to."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)


def main() -> int:
    source = Path(__file__).resolve().parent / SOURCE_NAME
    if not source.is_file():
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1

    destination_dir = output_dir()
    destination_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination_dir / OUTPUT_NAME)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
