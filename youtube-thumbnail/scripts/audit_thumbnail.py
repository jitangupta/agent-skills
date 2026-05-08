#!/usr/bin/env python3
"""Audit a YouTube thumbnail image for basic upload and readability constraints."""

from __future__ import annotations

import argparse
import os
import struct
import sys
from pathlib import Path


MAX_VIDEO_BYTES = 2 * 1024 * 1024
TARGET_WIDTH = 1280
TARGET_HEIGHT = 720
MIN_WIDTH = 640


def png_size(path: Path) -> tuple[int, int] | None:
    with path.open("rb") as f:
        header = f.read(24)
    if len(header) >= 24 and header.startswith(b"\x89PNG\r\n\x1a\n"):
        return struct.unpack(">II", header[16:24])
    return None


def image_kind(path: Path) -> str:
    with path.open("rb") as f:
        header = f.read(16)
    if header.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png"
    if header.startswith(b"GIF87a") or header.startswith(b"GIF89a"):
        return "gif"
    if header.startswith(b"\xff\xd8"):
        return "jpeg"
    return "unknown"


def gif_size(path: Path) -> tuple[int, int] | None:
    with path.open("rb") as f:
        header = f.read(10)
    if len(header) >= 10 and header[:6] in (b"GIF87a", b"GIF89a"):
        return struct.unpack("<HH", header[6:10])
    return None


def jpeg_size(path: Path) -> tuple[int, int] | None:
    with path.open("rb") as f:
        if f.read(2) != b"\xff\xd8":
            return None
        while True:
            marker_prefix = f.read(1)
            if not marker_prefix:
                return None
            if marker_prefix != b"\xff":
                continue
            marker = f.read(1)
            while marker == b"\xff":
                marker = f.read(1)
            if marker in (b"\xc0", b"\xc1", b"\xc2", b"\xc3", b"\xc5", b"\xc6", b"\xc7", b"\xc9", b"\xca", b"\xcb", b"\xcd", b"\xce", b"\xcf"):
                length = struct.unpack(">H", f.read(2))[0]
                data = f.read(length - 2)
                if len(data) >= 5:
                    height, width = struct.unpack(">HH", data[1:5])
                    return width, height
                return None
            if marker in (b"\xd8", b"\xd9"):
                continue
            length_bytes = f.read(2)
            if len(length_bytes) != 2:
                return None
            length = struct.unpack(">H", length_bytes)[0]
            f.seek(length - 2, os.SEEK_CUR)


def image_size(path: Path) -> tuple[int, int] | None:
    kind = image_kind(path)
    if kind == "png":
        return png_size(path)
    if kind == "gif":
        return gif_size(path)
    if kind in ("jpeg", "jpg"):
        return jpeg_size(path)
    return None


def audit(path: Path) -> int:
    if not path.exists():
        print(f"FAIL: file not found: {path}")
        return 2

    kind = image_kind(path)
    size = image_size(path)
    bytes_size = path.stat().st_size
    failures: list[str] = []
    warnings: list[str] = []

    print(f"file: {path}")
    print(f"format: {kind}")
    print(f"size_bytes: {bytes_size}")

    if size:
        width, height = size
        print(f"dimensions: {width}x{height}")
        aspect = width / height if height else 0
        print(f"aspect_ratio: {aspect:.3f}")
        if width < MIN_WIDTH:
            failures.append(f"width is below YouTube minimum guidance ({MIN_WIDTH}px)")
        if (width, height) != (TARGET_WIDTH, TARGET_HEIGHT):
            warnings.append(f"default target is {TARGET_WIDTH}x{TARGET_HEIGHT}; export exact size unless there is a reason")
        if abs(aspect - (16 / 9)) > 0.01:
            failures.append("aspect ratio is not 16:9")
    else:
        failures.append("could not read image dimensions")

    if kind not in {"jpeg", "jpg", "png", "gif"}:
        failures.append("format is not JPG, PNG, or GIF")
    if bytes_size >= MAX_VIDEO_BYTES:
        failures.append("file is 2 MB or larger for a normal video thumbnail")

    if warnings:
        print("\nwarnings:")
        for item in warnings:
            print(f"- {item}")
    if failures:
        print("\nfailures:")
        for item in failures:
            print(f"- {item}")
        return 1

    print("\nPASS: basic YouTube thumbnail checks passed")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a YouTube thumbnail image.")
    parser.add_argument("image", help="Path to a JPG, PNG, or GIF thumbnail")
    args = parser.parse_args()
    return audit(Path(args.image))


if __name__ == "__main__":
    raise SystemExit(main())
