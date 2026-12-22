#!/usr/bin/env python3
"""Build entry.png (1024x1024, <=1 MiB) from the generated source image.

Quantizes to an adaptive palette PNG with PIL, stepping the color count
down until the file fits the 1 MiB gate.
"""
import sys
from pathlib import Path

from PIL import Image

LIMIT = 1024 * 1024
SIZE = (1024, 1024)


def build(src: Path, dst: Path) -> int:
    img = Image.open(src).convert("RGB")
    if img.size != SIZE:
        img = img.resize(SIZE, Image.LANCZOS)
    # Try full palette first; fur gradients quantize well at 256 colors.
    for colors in (256, 224, 192, 160, 128, 96, 64):
        q = img.quantize(colors=colors, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
        q.save(dst, format="PNG", optimize=True)
        size = dst.stat().st_size
        print(f"colors={colors} bytes={size}")
        if size <= LIMIT:
            return size
    raise SystemExit("could not fit entry.png under 1 MiB")


if __name__ == "__main__":
    src = Path(sys.argv[1])
    dst = Path(__file__).resolve().parent / "entry.png"
    print("entry.png bytes:", build(src, dst))
