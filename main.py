#!/usr/bin/env python3
"""Entry program for news-image-20261128.

Copies the repository's own entry.png to the output directory, using the
standard library only. The front page is drawn at build time (draw.py) and
shipped in this repository; nothing is fetched, nothing is installed, and
no font or package is needed at run time.

The output directory is taken from MAKEFUN_OUTPUT_DIR and defaults to
/output. The repository is read-only at grade time, so this program never
writes beside the script.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
