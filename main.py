#!/usr/bin/env python3
"""Copy the snowman coffee picture to the output directory.

The entry image lives in this repository as entry.png (a 1024x1024
JPEG, which the bounty gate accepts alongside PNG). This program
validates it against the bounty limits (whole PNG or JPEG, at most
1 MiB, at most 1024x1024) and copies it to /output/entry.png, or to
$MAKEFUN_OUTPUT_DIR/entry.png when that variable is set. Two runs
write identical bytes.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"
MAX_BYTES = 1024 * 1024
MAX_DIM = 1024


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width/height from the IHDR chunk (bytes 16..24)."""
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Scan JPEG markers for a start-of-frame segment."""
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            raise ValueError("entry.png JPEG markers are malformed")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        length = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        pos += 2 + length
    raise ValueError("entry.png has no JPEG start-of-frame segment")


def validate(data: bytes) -> tuple[int, int]:
    """Check the bounty gate: whole PNG/JPEG, <=1 MiB, <=1024x1024.

    Dimensions come from the file header, not an image library, so
    the check runs in the grader's bare Python with no imports
    beyond the standard library.
    """
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over 1 MiB")
    if data.startswith(PNG_MAGIC):
        width, height = png_dimensions(data)
    elif data.startswith(JPEG_MAGIC):
        width, height = jpeg_dimensions(data)
    else:
        raise ValueError("entry.png is neither PNG nor JPEG")
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"entry.png is {width}x{height}, over 1024x1024")
    return width, height


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()
    width, height = validate(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print(f"entry.png {width}x{height} {len(data)} bytes -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
