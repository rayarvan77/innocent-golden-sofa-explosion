"""Emit the golden retriever picture for the make.fun image bounty.

The artwork ships beside this file as entry.png. Running the program
copies those exact bytes to /output/entry.png, so every run produces
the identical 1024x1024 image the judge should see.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET = os.path.join(os.sep, "output", "entry.png")


def check_picture(path):
    """Refuse to ship anything but a 1024x1024 PNG within 1 MiB."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, expected 1024x1024")
    if os.path.getsize(path) > 1024 * 1024:
        raise SystemExit("entry.png exceeds the 1 MiB limit")


def main():
    check_picture(SOURCE)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({os.path.getsize(TARGET)} bytes)")


if __name__ == "__main__":
    main()
