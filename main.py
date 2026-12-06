"""THE WORLD — Sunday 6 December 2026.

Copies the pre-rendered front page (entry.png, 1024x1024) to the
grader output directory after validating it as a whole PNG.

Standard library only: hashlib, os, shutil, struct, sys. No network,
no image libraries, no subprocesses — the grader runs Python 3.13
with the standard library alone.
"""

import hashlib
import os
import shutil
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
WIDTH = 1024
HEIGHT = 1024


def find_entry_png():
    """Locate entry.png next to this program, else via env or cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "entry.png"),
        os.path.join(os.environ.get("MAKEFUN_BOT_DIR", ""), "entry.png"),
        os.path.join(os.getcwd(), "entry.png"),
    ]
    for path in candidates:
        if path and os.path.isfile(path):
            return path
    raise FileNotFoundError("entry.png not found next to main.py")


def read_ihdr(data):
    """Return (width, height) from the IHDR chunk, or raise."""
    if len(data) < 33:
        raise ValueError("file too short for a PNG header")
    if data[:8] != PNG_MAGIC:
        raise ValueError("bad PNG magic bytes")
    length = struct.unpack(">I", data[8:12])[0]
    ctype = data[12:16]
    if ctype != b"IHDR" or length != 13:
        raise ValueError("first chunk is not a 13-byte IHDR")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def walk_chunks(data):
    """Walk every PNG chunk; the file must end with a well-formed IEND.

    Each chunk is length (4 bytes) + type (4) + data (length) + CRC (4).
    A chunk that runs past the end of the file means a truncated image.
    """
    pos = 8
    last_type = None
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise ValueError("chunk %r runs past the end of the file" % ctype)
        last_type = ctype
        pos = end
    if pos != len(data):
        raise ValueError("trailing bytes after the last PNG chunk")
    if last_type != b"IEND":
        raise ValueError("file does not end with an IEND chunk")


def validate(data):
    """Validate the PNG the way the gate does: whole file, 1024x1024."""
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png is over 1 MiB")
    width, height = read_ihdr(data)
    if (width, height) != (WIDTH, HEIGHT):
        raise ValueError("entry.png is not 1024x1024")
    walk_chunks(data)


def main():
    src = find_entry_png()
    with open(src, "rb") as fh:
        data = fh.read()
    validate(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as fh_in, open(dst, "wb") as fh_out:
        shutil.copyfileobj(fh_in, fh_out)
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (dst, len(data), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
