#!/usr/bin/env python3
"""
Crop an image centered on a target pixel location to a specified size.

Usage:
    python crop_target.py <image> <x> <y> <width> <height> <output>

Example:
    python crop_target.py image.png 1200 1000 256 256 cropped.png
"""

import argparse
import sys
from pathlib import Path
from PIL import Image


def crop_around(image_path: str, cx: int, cy: int, width: int, height: int, output_path: str | None = None) -> str:
    img = Image.open(image_path)
    iw, ih = img.size

    half_w = width // 2
    half_h = height // 2

    left   = cx - half_w
    top    = cy - half_h
    right  = left + width
    bottom = top + height

    # Clamp to image bounds
    left   = max(0, left)
    top    = max(0, top)
    right  = min(iw, right)
    bottom = min(ih, bottom)

    cropped = img.crop((left, top, right, bottom))

    if output_path is None:
        src = Path(image_path)
        output_path = str(src.with_stem(f"{src.stem}_crop_{cx}_{cy}_{width}x{height}"))

    cropped.save(output_path)
    print(f"Saved {cropped.size[0]}x{cropped.size[1]} crop -> {output_path}")
    return output_path


def main():
    parser = argparse.ArgumentParser(description="Crop an image centered on a target pixel.")
    parser.add_argument("image",   help="Input image path")
    parser.add_argument("x",       type=int, help="Center X pixel")
    parser.add_argument("y",       type=int, help="Center Y pixel")
    parser.add_argument("width",   type=int, help="Crop width in pixels")
    parser.add_argument("height",  type=int, help="Crop height in pixels")
    parser.add_argument("output",  help="Output image path")
    args = parser.parse_args()

    if not Path(args.image).exists():
        print(f"Error: file not found: {args.image}", file=sys.stderr)
        sys.exit(1)

    crop_around(args.image, args.x, args.y, args.width, args.height, args.output)


if __name__ == "__main__":
    main()
