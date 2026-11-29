#!/usr/bin/env python3
"""Asset alias/path lookup — token saver.

assets_map.json is ~474 KB. Reading it into agent context burns tokens on every
cycle. Instead the agent runs this tool and gets back only the matching lines.

Usage:
    python tools/asset_lookup.py <query> [--files] [--limit N]

    <query>   substring, matched case-insensitively against alias names
              (default) or file paths (--files).
    --files   search the full file inventory instead of aliases.
    --limit N max rows to print (default 15).

Examples:
    python tools/asset_lookup.py sword          # aliases containing "sword"
    python tools/asset_lookup.py stat_bar       # all stat bar aliases
    python tools/asset_lookup.py guven --files  # every file path with "guven"

Output: one "alias\tpath" (or just path with --files) per line. Prints the
match count last so the agent knows if it should narrow the query.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAP = os.path.join(HERE, "..", "assets_map.json")


def main() -> int:
    args = [a for a in sys.argv[1:]]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0

    files_mode = "--files" in args
    limit = 15
    if "--limit" in args:
        i = args.index("--limit")
        try:
            limit = int(args[i + 1])
            del args[i : i + 2]
        except (IndexError, ValueError):
            print("--limit needs an integer", file=sys.stderr)
            return 2
    query = " ".join(a for a in args if not a.startswith("--")).strip().lower()
    if not query:
        print("empty query", file=sys.stderr)
        return 2

    try:
        with open(MAP, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"cannot read assets_map.json: {e}", file=sys.stderr)
        return 1

    hits = []
    if files_mode:
        # files may be a list of paths or a list of dicts with a "path" key.
        for entry in data.get("files", []):
            path = entry if isinstance(entry, str) else entry.get("path", "")
            if query in path.lower():
                hits.append(path)
    else:
        for alias, path in data.get("aliases", {}).items():
            if query in alias.lower() or query in str(path).lower():
                hits.append(f"{alias}\t{path}")

    total = len(hits)
    for row in hits[:limit]:
        print(row)
    if total == 0:
        print(f"# no match for '{query}'"
              + ("" if files_mode else " (try --files for full inventory)"),
              file=sys.stderr)
    elif total > limit:
        print(f"# {total} matches, showed {limit} — narrow the query",
              file=sys.stderr)
    else:
        print(f"# {total} match(es)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
