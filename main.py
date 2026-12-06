#!/usr/bin/env python3
"""Publish the bundled Saturday front page to /output/entry.png.

The finished entry image ships inside this repository. Running this
module copies its exact bytes to the output path, so every run
produces byte-identical output. Standard library only, no network.
"""
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(source.read_bytes())


if __name__ == "__main__":
    main()
