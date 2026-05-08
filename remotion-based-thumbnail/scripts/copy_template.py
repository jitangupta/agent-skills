#!/usr/bin/env python3
"""Copy the bundled Remotion thumbnail template into a project folder."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Copy the Remotion thumbnail template.")
    parser.add_argument("destination", help="Destination project folder")
    parser.add_argument("--force", action="store_true", help="Allow copying into an existing folder")
    args = parser.parse_args()

    skill_dir = Path(__file__).resolve().parents[1]
    template = skill_dir / "assets" / "remotion-thumbnail-template"
    destination = Path(args.destination).resolve()

    if destination.exists() and any(destination.iterdir()) and not args.force:
        print(f"Destination is not empty: {destination}")
        print("Use --force to merge the template into this folder.")
        return 1

    if not template.exists():
        print(f"Template not found: {template}")
        return 2

    shutil.copytree(template, destination, dirs_exist_ok=args.force)
    print(f"Copied Remotion thumbnail template to: {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
