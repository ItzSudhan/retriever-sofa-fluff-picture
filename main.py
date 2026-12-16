#!/usr/bin/env python3
"""Sofa Fluff Denial entry: the haloed golden retriever in the burst cushion.

The cartoon is drawn by hand in art/scene.svg and was rendered once to
art/entry.png. This script reads that PNG, makes sure it is the square
1024x1024 picture the contest expects, and writes it to the output folder
as entry.png. Standard library only, no network, same bytes every run.
"""
import os
import struct
import sys

REPO_DIR = os.path.dirname(os.path.abspath(__file__))
HALO_DOG_PNG = os.path.join(REPO_DIR, "art", "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
PNG_END = b"IEND\xaeB`\x82"
EXPECTED_SIDE = 1024
MAX_BYTES = 1024 * 1024  # the scorer's 1 MiB limit


def read_halo_dog_picture(path):
    """Return the raw PNG bytes of the retriever cartoon."""
    with open(path, "rb") as handle:
        return handle.read()


def png_dimensions(picture_bytes):
    """Read width and height from the PNG's IHDR chunk."""
    if not picture_bytes.startswith(PNG_MAGIC):
        raise ValueError("art/entry.png is not a PNG file")
    if picture_bytes[12:16] != b"IHDR":
        raise ValueError("art/entry.png has no IHDR chunk where expected")
    return struct.unpack(">II", picture_bytes[16:24])


def check_halo_dog_picture(picture):
    """Raise ValueError with a plain message if the scorer would reject it."""
    width, height = png_dimensions(picture)
    if (width, height) != (EXPECTED_SIDE, EXPECTED_SIDE):
        raise ValueError("expected 1024x1024, found %dx%d" % (width, height))
    if len(picture) > MAX_BYTES:
        raise ValueError("picture is %d bytes, over the 1 MiB (%d byte) limit"
                         % (len(picture), MAX_BYTES))
    if not picture.endswith(PNG_END):
        raise ValueError("art/entry.png is cut short (no IEND chunk at the end)")


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        picture = read_halo_dog_picture(HALO_DOG_PNG)
        check_halo_dog_picture(picture)
    except (OSError, ValueError) as problem:
        sys.stderr.write("cannot write the halo retriever entry: %s\n" % problem)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.png")
    with open(entry_path, "wb") as handle:
        handle.write(picture)
    print("halo retriever written to %s (%d bytes)" % (entry_path, len(picture)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
