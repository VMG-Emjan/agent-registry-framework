#!/usr/bin/env python3
"""Şablondan var olan içeriği ezmeden izole Remotion kaynak projesi oluşturur."""

from __future__ import annotations

import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path


IGNORED = shutil.ignore_patterns("node_modules", "out", "*.log", ".DS_Store")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--template", required=True, type=Path)
    parser.add_argument("--destination", required=True, type=Path)
    parser.add_argument("--slug", required=True)
    args = parser.parse_args()

    template = args.template.resolve()
    destination = args.destination.resolve()
    if not template.is_dir():
        raise NotADirectoryError(template)
    if destination.exists():
        raise FileExistsError(
            f"Hedef zaten var, üzerine yazılmadı: {destination}. Yeni revizyon yolu seçin."
        )

    shutil.copytree(template, destination, ignore=IGNORED)
    lock = {
        "schemaVersion": "1.0",
        "slug": args.slug,
        "createdAt": datetime.now(timezone.utc).isoformat(),
        "template": str(template),
        "sourceRoot": str(destination),
        "status": "SCAFFOLDED_NOT_RENDERED",
    }
    (destination / "PROJECT_LOCK.json").write_text(
        json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (destination / "REVISION_LOG.md").write_text(
        "# REVISION LOG\n\n## rev0\n\n- Proje şablondan oluşturuldu.\n- Render/QA henüz yapılmadı.\n",
        encoding="utf-8",
    )
    print(destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

