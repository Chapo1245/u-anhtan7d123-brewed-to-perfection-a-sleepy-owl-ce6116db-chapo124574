"""Sleepy owl barista entry: ship the bundled illustration as /output/entry.png.

The picture lives in this repo as image.png (1024x1024). This program only
copies it into place using the standard library, so the grader needs no
image libraries and no network.
"""

import os
import shutil


def source_path():
    """Locate image.png next to this file, wherever the repo is checked out."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "image.png")
    if os.path.isfile(candidate):
        return candidate
    return os.path.join(os.getcwd(), "image.png")


def main():
    src = source_path()
    if not os.path.isfile(src):
        raise SystemExit(f"image.png not found (looked at {src})")
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    print(f"wrote {dst} ({size} bytes) from {src}")


if __name__ == "__main__":
    main()
