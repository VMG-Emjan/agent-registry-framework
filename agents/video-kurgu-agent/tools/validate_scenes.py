#!/usr/bin/env python3
"""İsteğe bağlı scenes.json dosyasını schema/scenes.schema.json ile doğrula.

Bu araç yalnız veri-güdümlü başlangıç kompozisyonu kullanıldığında gereklidir.
Hedefe özel TSX kompozisyonlarında scenes.json zorunlu değildir.
Exit 0 = geçerli, exit 1 = geçersiz.

Usage:
    python tools/validate_scenes.py <path-to-scenes.json>

Uses the `jsonschema` package when available (full check). Falls back to a
stdlib-only check (required fields, types, layout enum, unique scene ids) so the
gate still works with no dependencies installed.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA = os.path.join(HERE, "..", "schema", "scenes.schema.json")

LAYOUTS = {
    "blank-frame", "video-clip", "logo-outro",
    "stat-build-screen", "stat-ramp", "stat-showcase", "stat-final", "strength-curve",
    "dash-scene", "dash-final",
    "stance-scene", "stance-final",
}


def fallback_check(data) -> list:
    errs = []
    if not isinstance(data, dict):
        return ["root must be an object"]
    if "scenes" not in data or not isinstance(data["scenes"], list) or not data["scenes"]:
        errs.append("`scenes` must be a non-empty array")
        return errs
    meta = data.get("meta")
    if not isinstance(meta, dict):
        errs.append("`meta` object is required")
    else:
        for k in ("slug", "fps", "width", "height"):
            if k not in meta:
                errs.append(f"meta.{k} is required")
        for k in ("fps", "width", "height"):
            value = meta.get(k)
            if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
                errs.append(f"meta.{k} must be a positive integer")
    seen = set()
    outro_positions = []
    for idx, sc in enumerate(data["scenes"]):
        if not isinstance(sc, dict):
            errs.append(f"scenes[{idx}] must be an object")
            continue
        sid = sc.get("id")
        if not isinstance(sid, int):
            errs.append(f"scenes[{idx}].id must be an integer")
        elif sid in seen:
            errs.append(f"duplicate scene id {sid} (ids must be unique + stable)")
        else:
            seen.add(sid)
        layout = sc.get("layout")
        if layout not in LAYOUTS:
            errs.append(f"scene id {sid}: unknown layout '{layout}' (not in registry)")
        if layout == "logo-outro":
            outro_positions.append(idx)
            params = sc.get("layoutParams") or {}
            if not isinstance(params, dict):
                errs.append(f"scene id {sid}: layoutParams must be an object")
            elif params.get("src", "Outro.mp4") != "Outro.mp4":
                errs.append(f"scene id {sid}: logo-outro must use Outro.mp4")
        # Global kural 2 (insan, 2026-08-01): güvenin üstüne yazı barı KOYULMAZ.
        # BottomBar kodda kapalı; JSON'da `bar` kalması ölü/yanıltıcı alan olur.
        lp = sc.get("layoutParams")
        if isinstance(lp, dict) and "bar" in lp:
            errs.append(
                f"scene id {sid}: layoutParams.bar YASAK — yazı barı kaldırıldı "
                f"(global kural 2, 2026-08-01). Alanı sil."
            )
        dur = sc.get("duration_s")
        if not isinstance(dur, (int, float)) or dur <= 0:
            errs.append(f"scene id {sid}: duration_s must be a positive number")
    if len(outro_positions) != 1:
        errs.append("exactly one logo-outro scene is required")
    elif outro_positions[0] != len(data["scenes"]) - 1:
        errs.append("logo-outro must be the final scene")
    return errs


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    target = sys.argv[1]
    try:
        with open(target, encoding="utf-8") as f:
            data = json.load(f)
    except OSError as e:
        print(f"cannot read {target}: {e}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as e:
        print(f"INVALID JSON: {e}", file=sys.stderr)
        return 1

    try:
        import jsonschema  # type: ignore
        with open(SCHEMA, encoding="utf-8") as f:
            schema = json.load(f)
        validator = jsonschema.Draft7Validator(schema)
        schema_errs = [f"{'/'.join(map(str, e.path)) or '<root>'}: {e.message}"
                       for e in sorted(validator.iter_errors(data), key=lambda e: e.path)]
        errs = schema_errs + fallback_check(data)
        mode = "jsonschema+custom"
    except ImportError:
        errs = fallback_check(data)
        mode = "stdlib-fallback"

    if errs:
        print(f"INVALID ({mode}):", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print(f"OK ({mode}): {len(data.get('scenes', []))} scenes valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
