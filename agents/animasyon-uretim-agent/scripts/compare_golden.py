#!/usr/bin/env python3
"""Şeffaf actual PNG karelerini golden karelerle alfa-duyarlı karşılaştırır."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops


def load_rgba(path: Path) -> np.ndarray:
    return np.asarray(Image.open(path).convert("RGBA"), dtype=np.float32)


def bbox(mask: np.ndarray) -> list[int] | None:
    ys, xs = np.where(mask)
    if not len(xs):
        return None
    return [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]


def compare_pair(golden_path: Path, actual_path: Path) -> dict:
    golden = load_rgba(golden_path)
    actual = load_rgba(actual_path)
    if golden.shape != actual.shape:
        return {
            "status": "FAIL",
            "reason": f"Boyut farklı: golden={golden.shape}, actual={actual.shape}",
        }

    golden_alpha = golden[:, :, 3]
    actual_alpha = actual[:, :, 3]
    golden_mask = golden_alpha > 0
    actual_mask = actual_alpha > 0
    union = np.logical_or(golden_mask, actual_mask)
    intersection = np.logical_and(golden_mask, actual_mask)
    union_count = int(union.sum())
    iou = 1.0 if union_count == 0 else float(intersection.sum() / union_count)

    golden_bbox = bbox(golden_mask)
    actual_bbox = bbox(actual_mask)
    if golden_bbox is None and actual_bbox is None:
        bbox_delta = [0, 0, 0, 0]
    elif golden_bbox is None or actual_bbox is None:
        bbox_delta = [9999, 9999, 9999, 9999]
    else:
        bbox_delta = [abs(a - b) for a, b in zip(golden_bbox, actual_bbox)]

    if union_count:
        golden_premul = golden[:, :, :3] * (golden_alpha[:, :, None] / 255.0)
        actual_premul = actual[:, :, :3] * (actual_alpha[:, :, None] / 255.0)
        rgb_mae = float(np.abs(golden_premul - actual_premul)[union].mean())
    else:
        rgb_mae = 0.0
    alpha_mae = float(np.abs(golden_alpha - actual_alpha).mean())

    return {
        "status": "MEASURED",
        "alphaIou": round(iou, 6),
        "goldenBbox": golden_bbox,
        "actualBbox": actual_bbox,
        "bboxEdgeDeltaPx": bbox_delta,
        "visiblePremultipliedRgbMae255": round(rgb_mae, 6),
        "canvasAlphaMae255": round(alpha_mae, 6),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--golden-dir", required=True, type=Path)
    parser.add_argument("--actual-dir", required=True, type=Path)
    parser.add_argument("--frames", help="Opsiyonel virgüllü kare listesi; ör. 30,60,90")
    parser.add_argument("--mode", default="MATCH_REFERENCE", choices=["MATCH_REFERENCE", "ADAPT_REFERENCE"])
    parser.add_argument("--alpha-iou-min", type=float, default=0.94)
    parser.add_argument("--bbox-delta-max", type=int, default=4)
    parser.add_argument("--rgb-mae-max", type=float, default=10.0)
    parser.add_argument("--diff-dir", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()

    golden_files = {path.name: path for path in args.golden_dir.glob("frame_*.png")}
    actual_files = {path.name: path for path in args.actual_dir.glob("frame_*.png")}
    if args.frames:
        selected = {f"frame_{int(value.strip()):04d}.png" for value in args.frames.split(",") if value.strip()}
        golden_files = {name: path for name, path in golden_files.items() if name in selected}
        actual_files = {name: path for name, path in actual_files.items() if name in selected}
    failures: list[str] = []
    frames: dict[str, dict] = {}

    missing_actual = sorted(set(golden_files) - set(actual_files))
    extra_actual = sorted(set(actual_files) - set(golden_files))
    if missing_actual:
        failures.append(f"Actual eksik kareler: {missing_actual}")

    if args.diff_dir:
        args.diff_dir.mkdir(parents=True, exist_ok=True)

    for name in sorted(set(golden_files) & set(actual_files)):
        metrics = compare_pair(golden_files[name], actual_files[name])
        frames[name] = metrics
        if metrics.get("status") == "FAIL":
            failures.append(f"{name}: {metrics['reason']}")
        else:
            if metrics["alphaIou"] < args.alpha_iou_min:
                failures.append(f"{name}: alpha IoU {metrics['alphaIou']} < {args.alpha_iou_min}")
            if max(metrics["bboxEdgeDeltaPx"]) > args.bbox_delta_max:
                failures.append(
                    f"{name}: bbox farkı {max(metrics['bboxEdgeDeltaPx'])} px > {args.bbox_delta_max}"
                )
            if metrics["visiblePremultipliedRgbMae255"] > args.rgb_mae_max:
                failures.append(
                    f"{name}: görünür RGB MAE {metrics['visiblePremultipliedRgbMae255']} > {args.rgb_mae_max}"
                )

        if args.diff_dir:
            golden_image = Image.open(golden_files[name]).convert("RGBA")
            actual_image = Image.open(actual_files[name]).convert("RGBA")
            ImageChops.difference(golden_image, actual_image).save(args.diff_dir / name)

    enforced_failures = failures if args.mode == "MATCH_REFERENCE" else []
    result = {
        "status": "PASS" if not enforced_failures else "FAIL",
        "mode": args.mode,
        "thresholds": {
            "alphaIouMin": args.alpha_iou_min,
            "bboxEdgeDeltaMaxPx": args.bbox_delta_max,
            "visiblePremultipliedRgbMaeMax255": args.rgb_mae_max,
        },
        "missingActual": missing_actual,
        "extraActual": extra_actual,
        "frames": frames,
        "diagnosticFailures": failures,
    }
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if not enforced_failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
