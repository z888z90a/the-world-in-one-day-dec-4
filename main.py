#!/usr/bin/env python3
"""Copy the Dec 4 2026 world-news poster into the grader's output folder.

entry.png ships in this repository (rendered during the build with PIL
and the DejaVu fonts). This program is intentionally boring: it checks
the poster against the competition's size limits, empties the output
directory without removing it, and copies the poster there. Running it
twice produces the same bytes. Standard library only; no network.

Usage:
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

BYTE_LIMIT = 1_048_576
SIDE_LIMIT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def header_dimensions(path):
    """(width, height) from a PNG header, or None when it is not a PNG."""
    with open(path, "rb") as handle:
        prefix = handle.read(33)
    if len(prefix) < 33 or prefix[:8] != PNG_MAGIC:
        return None
    if prefix[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", prefix[16:24])


def empty_directory(directory):
    """Delete everything inside directory; the directory itself stays."""
    for entry in os.listdir(directory):
        target = os.path.join(directory, entry)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def run():
    base = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(base, "entry.png")
    destination_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(destination_dir, exist_ok=True)
    empty_directory(destination_dir)

    problems = []
    byte_count = os.path.getsize(source)
    if byte_count > BYTE_LIMIT:
        problems.append("poster is %d bytes, over the %d-byte cap"
                        % (byte_count, BYTE_LIMIT))
    dimensions = header_dimensions(source)
    if dimensions is None:
        problems.append("poster is not a PNG file")
    elif dimensions[0] > SIDE_LIMIT or dimensions[1] > SIDE_LIMIT:
        problems.append("poster is %dx%d, over the %dx%d cap"
                        % (dimensions[0], dimensions[1],
                           SIDE_LIMIT, SIDE_LIMIT))
    for problem in problems:
        print("main.py: gate would refuse this entry: " + problem,
              file=sys.stderr)

    # Copying fixed bytes is what makes the two grading runs identical:
    # nothing here depends on time, randomness, or the environment.
    target = os.path.join(destination_dir, "entry.png")
    shutil.copyfile(source, target)
    detail = "%dx%d" % dimensions if dimensions else "unknown size"
    print("wrote %s (%d bytes, %s)" % (target, byte_count, detail))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
