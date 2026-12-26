#!/usr/bin/env python3
"""Deliver the wordless hamster-and-croissant rescue illustration.

The shipped image sits beside this script. Running the script copies those
exact bytes to the harness output location, so every run is deterministic
and needs nothing beyond the Python standard library.
"""

from pathlib import Path
import shutil
import sys


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file() or source.stat().st_size == 0:
        # A missing or empty croissant would sink the whole rescue, so fail
        # loudly instead of handing the harness a blank picture.
        print(f"missing or empty shipped image: {source}", file=sys.stderr)
        return 1

    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
