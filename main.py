#!/usr/bin/env python3
"""Write the bundled front-page image to /output/entry.png.

Deterministic: copies the exact bytes of entry.png shipped in this
repository, so every run produces identical output. No network use.
"""
from pathlib import Path
import shutil


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.png"
    dst = Path("/output/entry.png")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
