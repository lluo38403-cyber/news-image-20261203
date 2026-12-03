"""News picture entry (Python 3.13, standard library only).

The picture beside this program, entry.png, is a newspaper-style poster
summing up the world's news of Thursday 3 December 2026 in one image: five
headlines from that day, laid out as a front page with a masthead. It is
1024 by 1024 pixels and under the 1 MiB gate cap.

The grader runs this program twice, with no network, and both runs must
write the same bytes. The program therefore only copies the finished
poster into the output directory, after checking that it really is a PNG
inside the gate's size and dimension caps; it never re-encodes the image.

Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_SIDE = 1024


def check_png(path):
    """Return (width, height) if path is a PNG inside the caps, else None."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > MAX_SIDE or height > MAX_SIDE:
        return None
    return width, height


def main() -> int:
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1
    dims = check_png(SOURCE)
    if dims is None:
        print("entry.png is not a PNG inside the caps", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    with open(SOURCE, "rb") as handle:
        source_digest = hashlib.sha256(handle.read()).hexdigest()
    with open(target, "rb") as handle:
        digest = hashlib.sha256(handle.read()).hexdigest()
    if digest != source_digest:
        print("copied file does not match the source", file=sys.stderr)
        return 1
    print(f"wrote {target} ({size} bytes, {dims[0]}x{dims[1]}, "
          f"sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
