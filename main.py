#!/usr/bin/env python3
"""Night Shift Cashier — copies the bundled entry.png to the output dir.

Stdlib only. Honors MAKEFUN_OUTPUT_DIR (default /output).
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    if not src.is_file():
        raise SystemExit(f"missing bundled image: {src}")
    shutil.copyfile(src, out_dir / "entry.png")
    print(f"wrote {out_dir / 'entry.png'} ({src.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
