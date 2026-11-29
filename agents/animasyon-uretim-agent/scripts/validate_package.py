#!/usr/bin/env python3
"""Agent Setup paketinin yapısını, UTF-8 metinlerini ve kilitli sürümlerini doğrular."""

from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path


TEXT_EXTENSIONS = {".md", ".json", ".py", ".ps1", ".ts", ".tsx", ".js", ".txt"}
REQUIRED = [
    "00_README_FIRST.md",
    "01_CLAUDE_INSTALL_PROMPT.md",
    "02_AGENT_TASK_TEMPLATE.md",
    "PACKAGE_MANIFEST.json",
    "VERIFY_PACKAGE.ps1",
    "agent-package/claude-native/animasyon-uretim-agent.md",
    "agent-package/contract/AGENT.md",
    "agent-package/contract/RULES.md",
    "agent-package/contract/HEARTBEAT.md",
    "agent-package/contract/MEMORY.md",
    "agent-package/contract/skills/INTAKE_ASSET_AUDIT.md",
    "agent-package/contract/skills/REFERENCE_MEASURE.md",
    "agent-package/contract/skills/MOTION_QUALITY.md",
    "agent-package/contract/skills/REMOTION_BUILD.md",
    "agent-package/contract/skills/REVISION_PATCH.md",
    "agent-package/contract/skills/ALPHA_RENDER.md",
    "agent-package/contract/skills/VISUAL_QA.md",
    "agent-package/contract/skills/PLACEMENT_QA.md",
    "agent-package/contract/skills/DELIVERY.md",
    "agent-package/contract/templates/job-spec.template.json",
    "agent-package/contract/templates/assets-manifest.template.json",
    "agent-package/contract/templates/animation-spec.schema.json",
    "agent-package/contract/templates/QA_REPORT.template.md",
    "agent-package/contract/templates/REVISION_LOG.template.md",
    "agent-package/contract/templates/render-manifest.template.json",
    "agent-package/contract/templates/revision-scope.template.json",
    "remotion-template/package.json",
    "remotion-template/package-lock.json",
    "remotion-template/src/index.ts",
    "remotion-template/src/Root.tsx",
    "references/QUALITY_TARGET.md",
    "references/GOLDEN_REFERENCE_SPEC.json",
    "references/SOURCE_ASSET_MANIFEST.json",
    "references/DELIVERY_AND_REVISION_PROTOCOL.md",
    "scripts/prepare_gif_frames.py",
    "scripts/prepare_bubble_shell.py",
    "scripts/verify_render.py",
    "scripts/compare_golden.py",
    "scripts/compare_revision.py",
    "scripts/contact_sheet.py",
    "scripts/render_fingerprint.py",
    "scripts/render_stills.ps1",
    "scripts/render_alpha.ps1",
    "scripts/preflight.ps1",
]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    failures: list[str] = []
    checks: list[str] = []

    if not root.is_dir():
        raise NotADirectoryError(root)

    for relative in REQUIRED:
        target = root / relative
        if not target.exists():
            failures.append(f"Eksik: {relative}")
        else:
            checks.append(f"Var: {relative}")

    forbidden = list(root.rglob("node_modules"))
    if forbidden:
        failures.append("Paket içinde node_modules bulunuyor.")

    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        if path.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        relative = path.relative_to(root).as_posix()
        try:
            content = path.read_text(encoding="utf-8", errors="strict")
        except UnicodeDecodeError as error:
            failures.append(f"UTF-8 değil: {relative}: {error}")
            continue
        if path.suffix.lower() == ".json":
            try:
                json.loads(content)
            except json.JSONDecodeError as error:
                failures.append(f"JSON bozuk: {relative}: {error}")
        elif path.suffix.lower() == ".py":
            try:
                ast.parse(content, filename=str(path))
            except SyntaxError as error:
                failures.append(f"Python sözdizimi bozuk: {relative}: {error}")

    package_path = root / "remotion-template" / "package.json"
    if package_path.is_file():
        package = json.loads(package_path.read_text(encoding="utf-8"))
        all_dependencies = {**package.get("dependencies", {}), **package.get("devDependencies", {})}
        expected = {
            "@remotion/cli": "4.0.242",
            "remotion": "4.0.242",
            "react": "18.3.1",
            "react-dom": "18.3.1",
            "typescript": "5.6.3",
        }
        for name, version in expected.items():
            if all_dependencies.get(name) != version:
                failures.append(
                    f"Sürüm kilidi yanlış: {name}={all_dependencies.get(name)!r}, beklenen={version}"
                )
        for name, version in all_dependencies.items():
            if name.startswith("@remotion/") and str(version).startswith(("^", "~")):
                failures.append(f"Remotion sürümü aralık olamaz: {name}={version}")

    result = {
        "status": "PASS" if not failures else "FAIL",
        "root": str(root),
        "checks": checks,
        "failures": failures,
    }
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
