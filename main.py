#!/usr/bin/env python3
"""Saturday 5 December 2026 in one picture: thirteen numbered
story cards with drawn pictograms, a pin map, a numbers strip,
eight briefs and a date-check box. The lead card is a dark
night panel on Russia's barrage against Ukraine's power grid,
so the day's biggest story reads first even at thumbnail size.

The finished artwork ships beside this program as entry.png
(1024x1024 PNG, under 1 MiB). Running the program copies those
exact bytes to /output/entry.png. It reads no clock, uses no
randomness and touches no network, so repeated runs produce
identical files.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARTWORK = os.path.join(HERE, "entry.png")
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.png")


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def publish():
    """Copy the shipped artwork into the output folder."""
    if not os.path.isfile(ARTWORK):
        sys.stderr.write("entry.png not found next to main.py\n")
        return 1
    with open(ARTWORK, "rb") as fh:
        head = fh.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        sys.stderr.write("entry.png is not a PNG file\n")
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(ARTWORK, OUTPUT_FILE)
    return 0


def main():
    status = publish()
    if status == 0:
        size = os.path.getsize(OUTPUT_FILE)
        print("entry.png published (%d bytes)" % size)
    return status


if __name__ == "__main__":
    raise SystemExit(main())
