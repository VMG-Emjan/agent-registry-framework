#!/usr/bin/env python3
"""GIF'i Remotion için deterministik, sabit-FPS RGBA PNG dizisine dönüştürür."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_color(value: str | None) -> tuple[int, int, int] | None:
    if value is None:
        return None
    normalized = value.strip().lstrip("#")
    if len(normalized) != 6:
        raise ValueError("--key-color #RRGGBB biçiminde olmalıdır.")
    return tuple(int(normalized[index : index + 2], 16) for index in (0, 2, 4))


def apply_color_key(
    frame: Image.Image, key_color: tuple[int, int, int] | None, tolerance: int
) -> Image.Image:
    if key_color is None:
        return frame
    pixels = np.asarray(frame.convert("RGBA"), dtype=np.uint8).copy()
    difference = np.max(
        np.abs(pixels[:, :, :3].astype(np.int16) - np.asarray(key_color, dtype=np.int16)),
        axis=2,
    )
    pixels[:, :, 3] = np.where(difference <= tolerance, 0, pixels[:, :, 3])
    return Image.fromarray(pixels, mode="RGBA")


def extract(
    source: Path,
    destination: Path,
    fps: int,
    overwrite: bool,
    key_color: tuple[int, int, int] | None,
    key_tolerance: int,
) -> dict:
    if destination.exists() and any(destination.iterdir()) and not overwrite:
        raise FileExistsError(
            f"Hedef boş değil: {destination}. Bilinçli yenileme için --overwrite kullanın."
        )
    destination.mkdir(parents=True, exist_ok=True)

    image = Image.open(source)
    source_frames: list[Image.Image] = []
    durations_ms: list[int] = []
    for index in range(getattr(image, "n_frames", 1)):
        image.seek(index)
        source_frames.append(
            apply_color_key(image.convert("RGBA").copy(), key_color, key_tolerance)
        )
        durations_ms.append(max(10, int(image.info.get("duration", 100))))

    cumulative: list[int] = []
    running = 0
    for duration in durations_ms:
        running += duration
        cumulative.append(running)

    total_frames = max(1, round(running * fps / 1000))
    source_indices: list[int] = []
    for output_index in range(total_frames):
        sample_ms = ((output_index + 0.5) / fps) * 1000
        source_index = next(
            (index for index, end_ms in enumerate(cumulative) if sample_ms < end_ms),
            len(source_frames) - 1,
        )
        source_indices.append(source_index)
        target = destination / f"frame_{output_index:04d}.png"
        source_frames[source_index].save(target, format="PNG", optimize=False)

    metadata = {
        "schemaVersion": "1.0",
        "source": str(source.resolve()),
        "sourceSha256": sha256(source),
        "width": image.width,
        "height": image.height,
        "sourceFrameCount": len(source_frames),
        "sourceDurationsMs": durations_ms,
        "sourceTotalDurationMs": running,
        "targetFps": fps,
        "outputFrameCount": total_frames,
        "loop": int(image.info.get("loop", 0)),
        "colorKey": list(key_color) if key_color else None,
        "colorKeyTolerance": key_tolerance,
        "sourceFrameForOutput": source_indices,
    }
    (destination / "manifest.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return metadata


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--fps", type=int, default=60)
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--key-color", help="Opsiyonel opak arka plan anahtarı, ör. #707070")
    parser.add_argument("--key-tolerance", type=int, default=0)
    args = parser.parse_args()

    if args.fps <= 0 or not math.isfinite(args.fps):
        raise ValueError("FPS pozitif olmalıdır.")
    if not args.input.is_file():
        raise FileNotFoundError(args.input)

    if args.key_tolerance < 0 or args.key_tolerance > 255:
        raise ValueError("--key-tolerance 0-255 aralığında olmalıdır.")
    result = extract(
        args.input,
        args.output,
        args.fps,
        args.overwrite,
        parse_color(args.key_color),
        args.key_tolerance,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
