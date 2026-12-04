#!/usr/bin/env python3
"""Write the entry image to the output directory.

Standard library only. The image ships in this repository as
entry.png.b64 (base64 of entry.png); this program decodes it and
writes it to /output/entry.png, deterministically, every run.
"""
import base64
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    encoded = (HERE / "entry.png.b64").read_text(encoding="ascii").strip()
    data = base64.b64decode(encoded, validate=True)
    if data[:8] != PNG_MAGIC:
        raise ValueError("decoded data is not a PNG image")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # Clear only the *contents* of the output directory, never the
    # directory itself.
    for child in OUT_DIR.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    out_path = OUT_DIR / "entry.png"
    out_path.write_bytes(data)
    os.chmod(out_path, 0o644)
    # Read back and confirm the written file is exactly what we decoded.
    if out_path.read_bytes() != data:
        raise ValueError("written entry.png does not match decoded data")


if __name__ == "__main__":
    main()
