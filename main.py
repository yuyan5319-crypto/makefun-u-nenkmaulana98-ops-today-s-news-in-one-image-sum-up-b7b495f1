#!/usr/bin/env python3
"""Runtime entrypoint: copy the pre-rendered front page to the output dir.

The page (entry.png) is drawn at build time by draw.py and shipped in
this repository. At run time this program only copies that file to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output) and checks the gate:
at most 1024x1024 pixels and at most 1,048,576 bytes. No network,
no fonts, no files outside this repository are read.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_W, MAX_H = 1024, 1024
MAX_BYTES = 1048576


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(SRC):
        print("error: entry.png missing from repository", file=sys.stderr)
        return 1
    shutil.copyfile(SRC, dst)
    size = os.path.getsize(dst)
    if size > MAX_BYTES:
        print("error: entry.png is %d bytes, over the 1 MiB limit"
              % size, file=sys.stderr)
        return 1
    # Read the PNG header (IHDR) to check dimensions without any library.
    with open(dst, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        print("error: entry.png is not a PNG file", file=sys.stderr)
        return 1
    if header[12:16] != b"IHDR":
        print("error: entry.png has no IHDR chunk", file=sys.stderr)
        return 1
    w = int.from_bytes(header[16:20], "big")
    h = int.from_bytes(header[20:24], "big")
    if w > MAX_W or h > MAX_H:
        print("error: entry.png is %dx%d, over the 1024x1024 limit"
              % (w, h), file=sys.stderr)
        return 1
    print("wrote %s (%dx%d, %d bytes)" % (dst, w, h, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
