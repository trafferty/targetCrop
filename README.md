# targetCrop

A command-line utility to crop an image centered on a target pixel location to a specified size.

## Requirements

- Python 3.10+
- Pillow (`pip install Pillow`)

## Usage

```
python crop_target.py <image> <x> <y> <width> <height> <output>
```

| Argument | Description |
|----------|-------------|
| `image`  | Path to the input image |
| `x`      | Center X coordinate (pixels) |
| `y`      | Center Y coordinate (pixels) |
| `width`  | Width of the crop region (pixels) |
| `height` | Height of the crop region (pixels) |
| `output` | Path for the output (cropped) image |

## Example

```
python crop_target.py wafer.png 1200 1000 256 256 cropped.png
```

Crops a 256×256 region centered on pixel (1200, 1000) and saves it to `cropped.png`.

> If the crop region extends beyond the image boundary, it is clamped to the image edges.
