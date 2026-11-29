#!/usr/bin/env python3
"""Minecraft caption planını gerçek glyph sınırlarıyla doğrular."""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

from PIL import ImageFont


Rect = tuple[float, float, float, float]


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def intersects(a: Rect, b: Rect) -> bool:
    return min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1])


def union(rects: list[Rect]) -> Rect:
    return (
        min(r[0] for r in rects),
        min(r[1] for r in rects),
        max(r[2] for r in rects),
        max(r[3] for r in rects),
    )


def move(rect: Rect, dx: float, dy: float) -> Rect:
    return rect[0] + dx, rect[1] + dy, rect[2] + dx, rect[3] + dy


def layout_text(
    text: str,
    font_path: Path,
    font_size: int,
    stroke_ratio: float,
    word_gap_ratio: float,
    line_gap_ratio: float,
) -> dict[str, Any]:
    font = ImageFont.truetype(str(font_path), font_size)
    stroke = max(1, round(font_size * stroke_ratio))
    line_gap = max(1.0, font_size * line_gap_ratio)
    word_gap = max(1.0, float(font.getlength(" ")) + font_size * word_gap_ratio)
    all_words: list[dict[str, Any]] = []
    line_rects: list[Rect] = []
    y_top = 0.0

    for line_index, raw_line in enumerate(text.split("\n")):
        words = raw_line.split()
        if not words:
            continue
        measured: list[tuple[str, Rect]] = []
        for word in words:
            bbox = font.getbbox(word, anchor="ls", stroke_width=stroke)
            measured.append((word, tuple(float(v) for v in bbox)))

        relative: list[tuple[str, Rect]] = []
        cursor_x = 0.0
        for word, bbox in measured:
            painted = move(bbox, cursor_x, 0.0)
            relative.append((word, painted))
            cursor_x += float(font.getlength(word)) + word_gap

        raw_line_box = union([r for _, r in relative])
        line_shift_x = -((raw_line_box[0] + raw_line_box[2]) / 2.0)
        relative = [(word, move(rect, line_shift_x, 0.0)) for word, rect in relative]
        raw_line_box = union([r for _, r in relative])
        baseline = y_top - raw_line_box[1]
        positioned = [(word, move(rect, 0.0, baseline)) for word, rect in relative]
        line_box = union([r for _, r in positioned])
        line_rects.append(line_box)
        for word_index, (word, rect) in enumerate(positioned):
            all_words.append({
                "text": word,
                "line": line_index,
                "word": word_index,
                "bbox": rect,
            })
        y_top = line_box[3] + line_gap

    if not all_words:
        raise ValueError("Caption metni boş.")

    bounds = union([item["bbox"] for item in all_words])
    return {
        "fontSize": font_size,
        "stroke": stroke,
        "wordGap": word_gap,
        "lineGap": line_gap,
        "words": all_words,
        "lineBounds": line_rects,
        "bounds": bounds,
    }


def fit_layout(
    caption: dict[str, Any],
    zone: dict[str, Any],
    font_path: Path,
    preset: dict[str, Any],
) -> dict[str, Any]:
    layout_cfg = preset["layout"]
    stroke_ratio = float(preset["outline"]["ratioToFontSize"])
    size = int(round(float(caption["fontSize"])))
    min_size = int(caption.get("minFontSize", 24))

    while size >= min_size:
        result = layout_text(
            str(caption["text"]),
            font_path,
            size,
            stroke_ratio,
            float(layout_cfg["wordGapRatio"]),
            float(layout_cfg["lineGapRatio"]),
        )
        bounds = result["bounds"]
        width = bounds[2] - bounds[0]
        height = bounds[3] - bounds[1]
        if width <= float(zone["w"]) and height <= float(zone["h"]):
            break
        size -= 1
    else:
        raise ValueError(f"{caption['id']}: minFontSize ile zone'a sığmadı.")

    bounds = result["bounds"]
    dx = float(caption.get("x", zone["x"])) - (bounds[0] + bounds[2]) / 2.0
    dy = float(caption.get("y", zone["y"])) - (bounds[1] + bounds[3]) / 2.0
    for item in result["words"]:
        item["bbox"] = move(item["bbox"], dx, dy)
    result["lineBounds"] = [move(rect, dx, dy) for rect in result["lineBounds"]]
    result["bounds"] = move(bounds, dx, dy)
    return result


def validate(plan: dict[str, Any], preset: dict[str, Any], preset_path: Path) -> dict[str, Any]:
    font_path = Path(str(preset["font"]["file"]))
    if not font_path.is_absolute():
        font_path = preset_path.parent / font_path
    if not font_path.exists():
        raise FileNotFoundError(font_path)

    collisions: list[dict[str, Any]] = []
    overflows: list[dict[str, Any]] = []
    caption_reports: list[dict[str, Any]] = []
    word_gaps: list[float] = []
    line_gaps: list[float] = []

    for caption in plan["captions"]:
        zone = plan["zones"][caption["zone"]]
        result = fit_layout(caption, zone, font_path, preset)
        words = result["words"]
        for i, first in enumerate(words):
            for second in words[i + 1 :]:
                if intersects(first["bbox"], second["bbox"]):
                    collisions.append({
                        "caption": caption["id"],
                        "first": first["text"],
                        "second": second["text"],
                    })

        for line_index in sorted({int(w["line"]) for w in words}):
            line_words = [w for w in words if int(w["line"]) == line_index]
            line_words.sort(key=lambda item: item["bbox"][0])
            for first, second in zip(line_words, line_words[1:]):
                word_gaps.append(second["bbox"][0] - first["bbox"][2])
        for first, second in zip(result["lineBounds"], result["lineBounds"][1:]):
            line_gaps.append(second[1] - first[3])

        effective_x = float(caption.get("x", zone["x"]))
        effective_y = float(caption.get("y", zone["y"]))
        zone_rect = (
            effective_x - float(zone["w"]) / 2.0,
            effective_y - float(zone["h"]) / 2.0,
            effective_x + float(zone["w"]) / 2.0,
            effective_y + float(zone["h"]) / 2.0,
        )
        bounds = result["bounds"]
        if bounds[0] < zone_rect[0] or bounds[1] < zone_rect[1] or bounds[2] > zone_rect[2] or bounds[3] > zone_rect[3]:
            overflows.append({"caption": caption["id"], "bounds": bounds, "zoneBounds": zone_rect})

        caption_reports.append({
            "id": caption["id"],
            "text": str(caption["text"]).replace("\n", " / "),
            "fontSize": result["fontSize"],
            "stroke": result["stroke"],
            "bbox": [round(v, 2) for v in bounds],
        })

    return {
        "engine": preset["layout"]["engine"],
        "preset": preset["id"],
        "captionCount": len(caption_reports),
        "collisionCount": len(collisions),
        "zoneOverflowCount": len(overflows),
        "minimumWordGapAt1080": round(min(word_gaps), 2) if word_gaps else None,
        "minimumLineGapAt1080": round(min(line_gaps), 2) if line_gaps else None,
        "collisions": collisions,
        "zoneOverflows": overflows,
        "captions": caption_reports,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--preset", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()

    plan = read_json(args.plan)
    preset = read_json(args.preset)
    report = validate(plan, preset, args.preset)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "captionCount": report["captionCount"],
        "collisionCount": report["collisionCount"],
        "zoneOverflowCount": report["zoneOverflowCount"],
        "report": str(args.report),
    }, ensure_ascii=False))
    return 0 if report["collisionCount"] == 0 and report["zoneOverflowCount"] == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
