"""Build assets_map.json for video-kurgu-agent materials/.

Indexes every media file under materials/ (Yedek + ExampleStudio), records
dimensions and alpha-channel presence for PNGs, and emits a curated `aliases`
section mapping logical asset names used in scenes.json to real paths.
"""
import json
import os
import struct
import sys

ROOT = r"%USERPROFILE%\Desktop\Veri Analizi\Agent Dosyaları\agents\video-kurgu-agent\materials"
OUT = r"%USERPROFILE%\Desktop\Veri Analizi\Agent Dosyaları\agents\video-kurgu-agent\assets_map.json"

EXTS = {".png", ".gif", ".jpg", ".jpeg", ".webp", ".mp4", ".mov", ".wav", ".mp3", ".otf", ".ttf"}
SKIP_DIRS = {"__MACOSX", "Library", "Temp", "obj", ".git"}


def png_info(path):
    """Return (w, h, has_alpha) for a PNG, or None on parse failure."""
    try:
        with open(path, "rb") as f:
            sig = f.read(8)
            if sig != b"\x89PNG\r\n\x1a\n":
                return None
            # IHDR
            f.read(4)  # length
            if f.read(4) != b"IHDR":
                return None
            w, h = struct.unpack(">II", f.read(8))
            bit_depth, color_type = struct.unpack(">BB", f.read(2))
            has_alpha = color_type in (4, 6)
            if color_type == 3 and not has_alpha:
                # palette: alpha only if tRNS chunk exists before IDAT
                f.read(3 + 4)  # rest of IHDR + CRC
                while True:
                    head = f.read(8)
                    if len(head) < 8:
                        break
                    length, ctype = struct.unpack(">I4s", head)
                    if ctype == b"tRNS":
                        has_alpha = True
                        break
                    if ctype == b"IDAT":
                        break
                    f.seek(length + 4, 1)
            return w, h, has_alpha
    except OSError:
        return None


def gif_info(path):
    try:
        with open(path, "rb") as f:
            head = f.read(10)
            if head[:3] != b"GIF":
                return None
            w, h = struct.unpack("<HH", head[6:10])
            return w, h
    except OSError:
        return None


def main():
    entries = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            ext = os.path.splitext(name)[1].lower()
            if ext not in EXTS:
                continue
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, ROOT).replace("\\", "/")
            e = {"path": rel, "ext": ext[1:], "kb": round(os.path.getsize(full) / 1024, 1)}
            if ext == ".png":
                info = png_info(full)
                if info:
                    e["w"], e["h"], e["alpha"] = info[0], info[1], info[2]
            elif ext == ".gif":
                info = gif_info(full)
                if info:
                    e["w"], e["h"] = info
            entries.append(e)

    entries.sort(key=lambda e: e["path"])

    by_path = {e["path"]: e for e in entries}

    def pick(*fragments):
        """First entry whose path contains all fragments (case-insensitive)."""
        frags = [f.lower() for f in fragments]
        for e in entries:
            p = e["path"].lower()
            if all(f in p for f in frags):
                return e["path"]
        return None

    aliases = {
        # stat bars — transparent RGBA versions (colorkey fix)
        "stat_bar_physic_rgba": pick("stats_icons/x400", "stat_bar_physic"),
        "stat_bar_magic_rgba": pick("stats_icons/x400", "stat_bar_magic"),
        "stat_bar_dexterity_rgba": pick("stats_icons/x400", "stat_bar_dexterity"),
        "stat_bar_endurance_rgba": pick("stats_icons/x400", "stat_bar_endurance"),
        "stat_bar_empty": pick("stats_icons", "stat_bar_empty"),
        # stat icons
        "stat_icon_physic": pick("stats_icons/x400", "physic_01"),
        "stat_icon_magic": pick("stats_icons/x400", "magic_01"),
        "stat_icon_dexterity": pick("stats_icons/x400", "dexterity_01"),
        "stat_icon_endurance": pick("stats_icons/x400", "endurance_01"),
        # corner emblem candidates
        "amblem_crystal": pick("game logo", "crystal_icon_01_outlined_x500"),
        "amblem_crystal_alt": pick("game logo", "crystal_icon_02_outline_x500"),
        "logo_primary": pick("game logo", "primary_01_x500"),
        "logo_wordmark": pick("game logo", "wordmark_01_x500"),
        # dialog frame 9-slice source (Craftpix interface tileset)
        "dialog_frame_tilemap": pick("1 interface", "tilemap.png"),
        # pixel font (example-video candidate)
        "pixel_font_craftpix": pick("tinyfontcraftpixpixel"),
        # intro background video
        "intro_background": pick("i̇ntro.mp4") or pick("intro.mp4"),
    }
    aliases = {k: v for k, v in aliases.items() if v}

    stats = {
        "total": len(entries),
        "png": sum(1 for e in entries if e["ext"] == "png"),
        "png_alpha": sum(1 for e in entries if e.get("alpha")),
        "gif": sum(1 for e in entries if e["ext"] == "gif"),
    }

    out = {
        "_generated": "2026-07-07",
        "_root": "materials/",
        "_note": "Logical name -> path in aliases; full inventory in files. Regenerate with scratchpad/build_assets_map.py after materials change.",
        "stats": stats,
        "aliases": aliases,
        "files": entries,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(json.dumps(stats))
    print(json.dumps(aliases, ensure_ascii=False, indent=1))
    print("size_kb:", round(os.path.getsize(OUT) / 1024))


if __name__ == "__main__":
    sys.exit(main())
