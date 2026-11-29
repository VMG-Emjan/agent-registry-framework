#!/usr/bin/env python3
"""Asset klasörünü hash ve temel medya metadata bilgileriyle envanterler."""

from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import subprocess
from pathlib import Path

from PIL import Image


IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".tif", ".tiff"}
MEDIA_EXTENSIONS = {".mp4", ".mov", ".webm", ".mkv", ".avi", ".wav", ".mp3", ".flac", ".ogg"}


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def image_info(path: Path) -> dict:
    with Image.open(path) as image:
        info = {
            "width": image.width,
            "height": image.height,
            "mode": image.mode,
            "frames": int(getattr(image, "n_frames", 1)),
            "hasAlpha": "A" in image.getbands() or "transparency" in image.info,
        }
        if info["frames"] > 1:
            durations = []
            for index in range(info["frames"]):
                image.seek(index)
                durations.append(int(image.info.get("duration", 100)))
            info["durationsMs"] = durations
            info["loop"] = image.info.get("loop")
        return info


def media_info(path: Path) -> dict:
    process = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_streams",
            "-show_format",
            "-of",
            "json",
            str(path),
        ],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return json.loads(process.stdout)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    root = args.root.resolve()
    if not root.is_dir():
        raise NotADirectoryError(root)

    assets = []
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        entry = {
            "relativePath": path.relative_to(root).as_posix(),
            "bytes": path.stat().st_size,
            "sha256": file_sha256(path),
            "mime": mimetypes.guess_type(path.name)[0],
        }
        suffix = path.suffix.lower()
        try:
            if suffix in IMAGE_EXTENSIONS:
                entry["image"] = image_info(path)
            elif suffix in MEDIA_EXTENSIONS:
                entry["media"] = media_info(path)
        except Exception as error:  # Envanter tamamlanır; hata kayda geçer.
            entry["inspectionError"] = f"{type(error).__name__}: {error}"
        assets.append(entry)

    payload = {
        "schemaVersion": "1.0",
        "root": str(root),
        "assetCount": len(assets),
        "assets": assets,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"{len(assets)} asset yazıldı: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

