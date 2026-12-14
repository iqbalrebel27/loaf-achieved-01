#!/usr/bin/env python3
"""Loaf Achieved entry: verify entry.png and copy it to the output directory.

The artwork is an original PIL illustration of a flour-dusted kitchen robot
hoisting a lopsided sourdough loaf. This program is deterministic: it only
validates the bundled PNG (signature, dimensions, size) and copies it to
MAKEFUN_OUTPUT_DIR/entry.png (default: output/entry.png).
"""
import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576  # 1 MiB gate
EXPECTED = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def verify_png(path: Path) -> tuple[int, int, int]:
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED:
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")
    if b"IEND" not in data[-16:]:
        raise ValueError("entry.png is truncated: no IEND chunk at the end")
    return width, height, len(data)


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    width, height, size = verify_png(source)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(source, dest)
    print(f"entry.png {width}x{height} {size} bytes -> {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
