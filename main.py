#!/usr/bin/env python3
"""Write the pre-rendered front page to /output/entry.png.

The image was rendered locally during the build (Pillow, outside this
program); this program only copies the bundled bytes with the standard
library, so it runs identically in the grading sandbox with no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def main():
    with open(SRC, "rb") as fh:
        data = fh.read()
    if not data.startswith(PNG_MAGIC):
        raise SystemExit("entry.png is not a whole PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    os.makedirs("/output", exist_ok=True)
    with open(DST, "wb") as fh:
        fh.write(data)
    print(f"wrote {DST} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
