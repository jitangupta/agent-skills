#!/usr/bin/env python3
"""Compose a thumbnail from a simple layer manifest."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def parse_color(value: str) -> tuple[int, int, int, int]:
    value = value.strip()
    if value.startswith("#") and len(value) in (7, 9):
        r = int(value[1:3], 16)
        g = int(value[3:5], 16)
        b = int(value[5:7], 16)
        a = int(value[7:9], 16) if len(value) == 9 else 255
        return r, g, b, a
    raise ValueError(f"Unsupported color: {value}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Compose a thumbnail from manifest.json.")
    parser.add_argument("manifest", help="Path to manifest.json")
    args = parser.parse_args()

    try:
        from PIL import Image
    except ImportError:
        print("Pillow is required for manifest composition. Install pillow or compose manually.")
        return 2

    manifest_path = Path(args.manifest)
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    base_dir = manifest_path.parent
    canvas_data = data.get("canvas", {})
    width = int(canvas_data.get("width", 1280))
    height = int(canvas_data.get("height", 720))
    bg = parse_color(canvas_data.get("background", "#000000"))
    canvas = Image.new("RGBA", (width, height), bg)

    for layer in data.get("layers", []):
        layer_path = base_dir / layer["path"]
        image = Image.open(layer_path).convert("RGBA")
        target_w = layer.get("width")
        target_h = layer.get("height")
        if target_w and target_h:
            image = image.resize((int(target_w), int(target_h)), Image.LANCZOS)
        elif target_w:
            ratio = int(target_w) / image.width
            image = image.resize((int(target_w), round(image.height * ratio)), Image.LANCZOS)
        elif target_h:
            ratio = int(target_h) / image.height
            image = image.resize((round(image.width * ratio), int(target_h)), Image.LANCZOS)

        opacity = float(layer.get("opacity", 1))
        if opacity < 1:
            alpha = image.getchannel("A").point(lambda p: int(p * opacity))
            image.putalpha(alpha)

        x = int(layer.get("x", 0))
        y = int(layer.get("y", 0))
        canvas.alpha_composite(image, (x, y))

    output = base_dir / data.get("output", "final.png")
    canvas.convert("RGB").save(output)
    print(f"Created thumbnail: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
