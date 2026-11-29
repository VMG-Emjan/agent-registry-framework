#!/usr/bin/env python3
"""İzin verilen kare aralığı dışındaki revizyon değişikliklerini yakalar."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path


FRAME_PATTERN = re.compile(r"frame_(\d+)\.png$")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_ranges(value: str) -> list[tuple[int, int]]:
    ranges = []
    for item in (part.strip() for part in value.split(",") if part.strip()):
        if "-" in item:
            start, end = item.split("-", 1)
            ranges.append((int(start), int(end)))
        else:
            frame = int(item)
            ranges.append((frame, frame))
    return ranges


def allowed(frame: int, ranges: list[tuple[int, int]]) -> bool:
    return any(start <= frame <= end for start, end in ranges)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--before-dir", required=True, type=Path)
    parser.add_argument("--after-dir", required=True, type=Path)
    parser.add_argument("--allowed-frames", default="")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()

    ranges = parse_ranges(args.allowed_frames)
    before = {path.name: path for path in args.before_dir.glob("frame_*.png")}
    after = {path.name: path for path in args.after_dir.glob("frame_*.png")}
    unexpected = []
    allowed_changes = []

    for name in sorted(set(before) | set(after)):
        match = FRAME_PATTERN.match(name)
        if not match:
            continue
        frame = int(match.group(1))
        changed = name not in before or name not in after or digest(before[name]) != digest(after[name])
        if changed:
            (allowed_changes if allowed(frame, ranges) else unexpected).append(name)

    result = {
        "status": "PASS" if not unexpected else "FAIL",
        "allowedRanges": ranges,
        "allowedChanges": allowed_changes,
        "unexpectedChanges": unexpected,
    }
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if not unexpected else 1


if __name__ == "__main__":
    raise SystemExit(main())

