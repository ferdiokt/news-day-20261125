"""Write the 25 November 2026 world-news page to $MAKEFUN_OUTPUT_DIR/entry.png.

The page is drawn ahead of time by render.py (Pillow) and committed as entry.png;
at grading time this program only copies it, so it needs no network and no packages.
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PNG_SIG = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576  # the gate's limits: 1 MiB, 1024 x 1024
MAX_SIDE = 1024


def check_png(data: bytes) -> None:
    """Refuse to write an image the gate would mark invalid."""
    if not data.startswith(PNG_SIG) or data[12:16] != b"IHDR":
        sys.exit("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        sys.exit(f"entry.png is {len(data)} bytes, over {MAX_BYTES}")
    width, height = struct.unpack(">II", data[16:24])
    if not (0 < width <= MAX_SIDE and 0 < height <= MAX_SIDE):
        sys.exit(f"entry.png is {width}x{height}, over {MAX_SIDE}x{MAX_SIDE}")
    if not data.endswith(b"IEND\xaeB`\x82"):
        sys.exit("entry.png is truncated (no IEND chunk)")


def main() -> None:
    with open(os.path.join(HERE, "entry.png"), "rb") as fh:
        data = fh.read()
    check_png(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
