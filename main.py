"""news-image-20261206 entry: write the day's front-page image to the output dir.

The image (entry.png beside this file) is an original editorial infographic
summing up Sunday 6 December 2026: Hamas military chief Nafiz Sobaih killed
in an overnight Gaza strike; 12 killed and the Kaniv dam damaged in Ukraine;
Nidal Hasan executed by firing squad at Fort Hood, the first US military
execution since 1961; eight hostages killed in the Reko Diq mine attack in
Pakistan; 26 killed in the Jikeng Tunnel fire in Fujian, China; and Isack
Hadjar taking his maiden F1 pole in Abu Dhabi. The program only copies
those exact bytes, so every run writes an identical file. Python 3.13
standard library only; no network, no randomness, no clock reads.

The poster itself is drawn by draw_infographic.py (Python + PIL), which
runs locally at build time only — the grader's image has no PIL, so the
runtime entrypoint must not import it.

Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()

    if data[:8] != PNG_MAGIC:
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"entry.png is {len(data)} bytes, over the 1 MiB limit",
              file=sys.stderr)
        return 1
    # IHDR chunk: bytes 16-19 are the width, 20-23 the height (big-endian).
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"entry.png is {width}x{height}, over the 1024x1024 limit",
              file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
