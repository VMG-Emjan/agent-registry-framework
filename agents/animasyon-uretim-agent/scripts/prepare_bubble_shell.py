#!/usr/bin/env python3
"""Referans düşünce balonu PNG'sini ölçülü main/middle/small parçalara ayırır."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image


TARGETS = [
    {"name": "main", "x": 330, "y": 281, "width": 526, "height": 436},
    {"name": "middle", "x": 308, "y": 649, "width": 74, "height": 82},
    {"name": "small", "x": 224, "y": 743, "width": 52, "height": 56},
]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--golden-frame", type=Path, help="Varsa kabul edilmiş tam-form kare; alfa maskesi exact kullanılır.")
    parser.add_argument("--flip-horizontal", action="store_true")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    if args.output.exists() and any(args.output.iterdir()) and not args.overwrite:
        raise FileExistsError(f"Hedef boş değil: {args.output}")
    args.output.mkdir(parents=True, exist_ok=True)

    source = Image.open(args.input).convert("RGBA")

    if args.golden_frame:
        golden = np.asarray(Image.open(args.golden_frame).convert("RGBA"), dtype=np.uint8)
        golden_mask = (golden[:, :, 3] > 0).astype(np.uint8)
        count, labels, stats, _ = cv2.connectedComponentsWithStats(golden_mask, connectivity=8)
        indexed = sorted(
            [(index, tuple(int(value) for value in stats[index])) for index in range(1, count) if stats[index, cv2.CC_STAT_AREA] >= 100],
            key=lambda item: item[1][cv2.CC_STAT_AREA],
            reverse=True,
        )
        if len(indexed) < 3:
            raise RuntimeError(f"Golden karede üç balon bileşeni bulunamadı: {args.golden_frame}")

        manifest_components = []
        outline_widths = {"main": 18.0, "middle": 10.0, "small": 8.0}
        for name, (label_index, component) in zip(("main", "middle", "small"), indexed[:3]):
            x, y, width, height, area = component
            component_mask = (labels[y : y + height, x : x + width] == label_index).astype(np.uint8)
            distance = cv2.distanceTransform(component_mask, cv2.DIST_L2, 5)
            outline = np.logical_and(component_mask > 0, distance <= outline_widths[name])
            pixels = np.zeros((height, width, 4), dtype=np.uint8)
            pixels[component_mask > 0, :3] = (255, 255, 255)
            pixels[outline, :3] = (26, 22, 20)
            pixels[:, :, 3] = component_mask * 255
            destination = args.output / f"{name}.png"
            Image.fromarray(pixels, mode="RGBA").save(destination, format="PNG", optimize=False)
            manifest_components.append(
                {
                    "name": name,
                    "x": x,
                    "y": y,
                    "width": width,
                    "height": height,
                    "file": destination.name,
                    "goldenArea": area,
                    "outlineWidthPx": outline_widths[name],
                }
            )

        manifest = {
            "schemaVersion": "1.0",
            "source": str(args.input.resolve()),
            "goldenFrame": str(args.golden_frame.resolve()),
            "flipHorizontal": False,
            "alphaPolicy": "exact-golden-binary",
            "components": manifest_components,
        }
        (args.output / "manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        print(json.dumps(manifest, ensure_ascii=False, indent=2))
        return 0

    rgba = np.asarray(source, dtype=np.uint8).copy()
    mask = (rgba[:, :, 3] > 0).astype(np.uint8)
    count, labels, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
    components = sorted(
        [tuple(int(value) for value in stats[index]) for index in range(1, count) if stats[index, cv2.CC_STAT_AREA] >= 100],
        key=lambda item: item[cv2.CC_STAT_AREA],
        reverse=True,
    )
    if len(components) < 3:
        raise RuntimeError(f"En az üç balon bileşeni bekleniyordu, bulunan: {len(components)}")

    manifest_components = []
    for target, component in zip(TARGETS, components[:3]):
        x, y, width, height, area = component
        crop = source.crop((x, y, x + width, y + height))
        pixels = np.asarray(crop, dtype=np.uint8).copy()
        pixels[:, :, 3] = np.where(pixels[:, :, 3] > 0, 255, 0).astype(np.uint8)
        crop = Image.fromarray(pixels, mode="RGBA")
        if args.flip_horizontal:
            crop = crop.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        crop = crop.resize((target["width"], target["height"]), Image.Resampling.NEAREST)
        destination = args.output / f"{target['name']}.png"
        crop.save(destination, format="PNG", optimize=False)
        manifest_components.append(
            {
                **target,
                "file": destination.name,
                "sourceBbox": [x, y, width, height],
                "sourceArea": area,
            }
        )

    manifest = {
        "schemaVersion": "1.0",
        "source": str(args.input.resolve()),
        "flipHorizontal": args.flip_horizontal,
        "alphaPolicy": "binary-nearest",
        "components": manifest_components,
    }
    (args.output / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
