#!/usr/bin/env python3
"""Entry program for 'One Image: The Fridge at 3 A.M.'.

Writes the entry image to /output/entry.png. The image is drawn by
build.py (PIL shapes, supersampled 2x) and shipped as entry.png in this
repository; this program is the deterministic copier the harness runs
twice — both runs write identical bytes.
"""
import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "entry.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
