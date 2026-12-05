#!/usr/bin/env python3
"""Entrypoint: write the front-page image to /output/entry.png.

The page itself is drawn by draw.py (Pillow) at build time and shipped
in this repository as entry.png. The grader sandbox (python:3.13-slim)
has no Pillow and no network, so this entrypoint is standard-library
only: it copies the shipped PNG to the output directory and checks it
against the competition gate (PNG, at most 1024x1024, at most 1 MiB).

Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys
import zlib

MAX_BYTES = 1_048_576
MAX_W = MAX_H = 1024


def read_png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png is missing from the repository", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    width, height = read_png_size(dst)
    problems = []
    if width > MAX_W or height > MAX_H:
        problems.append(f"image is {width}x{height}, over 1024x1024")
    size = os.path.getsize(dst)
    if size > MAX_BYTES:
        problems.append(f"image is {size} bytes, over 1 MiB")
    if problems:
        print("entry.png fails the gate: " + "; ".join(problems),
              file=sys.stderr)
        return 1
    print(f"entry.png -> {dst} ({width}x{height}, {size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
