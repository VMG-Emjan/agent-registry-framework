#!/usr/bin/env python3
"""Kaynak, props, asset ve toolchain fingerprint manifesti üretir."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path


EXCLUDED_PARTS = {"node_modules", "out", ".git", "qa", "validation"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def tree_sha256(root: Path) -> tuple[str, list[dict]]:
    digest = hashlib.sha256()
    files = []
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        relative = path.relative_to(root)
        if any(part in EXCLUDED_PARTS for part in relative.parts):
            continue
        item_hash = sha256(path)
        normalized = relative.as_posix()
        digest.update(normalized.encode("utf-8"))
        digest.update(b"\0")
        digest.update(item_hash.encode("ascii"))
        digest.update(b"\n")
        files.append({"path": normalized, "sha256": item_hash, "bytes": path.stat().st_size})
    return digest.hexdigest(), files


def version(command: list[str]) -> str:
    try:
        process = subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        return (process.stdout or process.stderr).splitlines()[0].strip()
    except Exception as error:
        return f"UNAVAILABLE: {type(error).__name__}: {error}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", required=True, type=Path)
    parser.add_argument("--props", required=True, type=Path)
    parser.add_argument("--assets-manifest", type=Path)
    parser.add_argument("--command", action="append", default=[])
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    root = args.source_root.resolve()
    tree_hash, files = tree_sha256(root)
    package = json.loads((root / "package.json").read_text(encoding="utf-8"))
    remotion_version = package.get("dependencies", {}).get("remotion")
    payload = {
        "schemaVersion": "1.0",
        "createdAt": datetime.now(timezone.utc).isoformat(),
        "sourceRoot": str(root),
        "sourceTreeSha256": tree_hash,
        "sourceFiles": files,
        "props": {"path": str(args.props.resolve()), "sha256": sha256(args.props)},
        "assetsManifest": None,
        "toolchain": {
            "node": version(["node", "--version"]),
            "npm": version(["npm", "--version"]),
            "remotion": remotion_version,
            "ffmpeg": version(["ffmpeg", "-version"]),
        },
        "commands": args.command,
    }
    if args.assets_manifest:
        payload["assetsManifest"] = {
            "path": str(args.assets_manifest.resolve()),
            "sha256": sha256(args.assets_manifest),
        }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

