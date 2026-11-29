#!/usr/bin/env python3
"""Şeffaf kilit kareleri çoklu zemin üzerinde etiketli contact sheet'e dönüştürür."""

from __future__ import annotations

import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


COLORS = {
    "black": (0, 0, 0, 255),
    "white": (255, 255, 255, 255),
    "gray": (119, 119, 119, 255),
    "magenta": (255, 0, 255, 255),
}


def background(name: str, size: tuple[int, int]) -> Image.Image:
    if name != "checkerboard":
        if name not in COLORS:
            raise ValueError(f"Bilinmeyen zemin: {name}")
        return Image.new("RGBA", size, COLORS[name])
    image = Image.new("RGBA", size, (225, 225, 225, 255))
    draw = ImageDraw.Draw(image)
    step = max(8, size[0] // 16)
    for y in range(0, size[1], step):
        for x in range(0, size[0], step):
            if (x // step + y // step) % 2:
                draw.rectangle((x, y, x + step - 1, y + step - 1), fill=(180, 180, 180, 255))
    return image


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--backgrounds", default="checkerboard,black,white,gray,magenta")
    parser.add_argument("--columns", type=int, default=4)
    parser.add_argument("--thumb", type=int, default=240)
    parser.add_argument(
        "--pattern",
        default="frame_*.png",
        help="Girdi dosyası glob'u; placement referansları için ör. '*_parent_*.png'",
    )
    args = parser.parse_args()

    frames = sorted(args.input_dir.glob(args.pattern))
    if not frames:
        raise FileNotFoundError(f"Kare bulunamadı: {args.input_dir}")
    backgrounds = [item.strip() for item in args.backgrounds.split(",") if item.strip()]
    entries = [(frame, backdrop) for frame in frames for backdrop in backgrounds]
    columns = max(1, args.columns)
    rows = math.ceil(len(entries) / columns)
    label_height = 28
    gap = 8
    cell_width = args.thumb + gap * 2
    cell_height = args.thumb + label_height + gap * 2
    sheet = Image.new("RGB", (columns * cell_width, rows * cell_height), (28, 28, 28))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()

    for index, (frame_path, backdrop_name) in enumerate(entries):
        row, column = divmod(index, columns)
        x = column * cell_width + gap
        y = row * cell_height + gap
        foreground = Image.open(frame_path).convert("RGBA")
        foreground.thumbnail((args.thumb, args.thumb), Image.Resampling.LANCZOS)
        tile = background(backdrop_name, (args.thumb, args.thumb))
        offset = ((args.thumb - foreground.width) // 2, (args.thumb - foreground.height) // 2)
        tile.alpha_composite(foreground, offset)
        sheet.paste(tile.convert("RGB"), (x, y))
        label = f"{frame_path.stem} | {backdrop_name}"
        draw.text((x, y + args.thumb + 6), label, fill=(245, 245, 245), font=font)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(args.output, format="PNG")
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
