#!/usr/bin/env python3
"""Create a contact sheet for thumbnail A/B variants."""

from __future__ import annotations

import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a contact sheet from thumbnail variants.")
    parser.add_argument("images", nargs="+", help="Image paths to compare")
    parser.add_argument("-o", "--output", default="thumbnail-contact-sheet.jpg", help="Output image path")
    parser.add_argument("--thumb-width", type=int, default=320, help="Preview width per variant")
    args = parser.parse_args()

    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("Pillow is required for contact sheets. Install pillow or compare variants manually.")
        return 2

    images = [Path(p) for p in args.images]
    missing = [str(p) for p in images if not p.exists()]
    if missing:
        print("Missing files:")
        for item in missing:
            print(f"- {item}")
        return 1

    loaded = [Image.open(p).convert("RGB") for p in images]
    thumb_w = args.thumb_width
    thumb_h = round(thumb_w * 9 / 16)
    label_h = 32
    padding = 16
    cols = min(3, len(loaded))
    rows = (len(loaded) + cols - 1) // cols
    sheet_w = cols * thumb_w + (cols + 1) * padding
    sheet_h = rows * (thumb_h + label_h) + (rows + 1) * padding

    sheet = Image.new("RGB", (sheet_w, sheet_h), "white")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()

    for idx, (img, path) in enumerate(zip(loaded, images)):
        row = idx // cols
        col = idx % cols
        x = padding + col * (thumb_w + padding)
        y = padding + row * (thumb_h + label_h + padding)
        img.thumbnail((thumb_w, thumb_h))
        canvas = Image.new("RGB", (thumb_w, thumb_h), (245, 245, 245))
        offset = ((thumb_w - img.width) // 2, (thumb_h - img.height) // 2)
        canvas.paste(img, offset)
        sheet.paste(canvas, (x, y))
        draw.text((x, y + thumb_h + 8), path.name[:48], fill=(20, 20, 20), font=font)

    output = Path(args.output)
    sheet.save(output, quality=92)
    print(f"Created contact sheet: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
