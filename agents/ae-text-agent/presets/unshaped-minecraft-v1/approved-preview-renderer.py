#!/usr/bin/env python3
"""B texture ile kelime-zamanlı caption parlama önizlemesi üretir."""

from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


ROOT = Path(r"%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\1-unshaped-senaryo-kurgusu\İngilizce\Türkçe\font deneme")
SOURCE = ROOT.parent / "Türkçe SFX.mp4"
CAPTIONS_JSON = ROOT / "captions-minecraft.json"
CAPTIONS_JSX = ROOT / "build-captions-minecraft.jsx"
TEXTURE_B = ROOT / "texture-preview" / "texture-b-strong.png"
TEXTURE_SELECTED = ROOT / "texture-selected.png"
START = 9.60
DURATION = 8.70
FPS = 30
WIDTH = 540
HEIGHT = 960
SCALE = WIDTH / 1080.0

# Örnekteki yeşil kelime vurgusunun B texture paletine uyarlanmış hali.
VARIANTS = {
    "green": {
        "label": "yeşil",
        "glow": (92, 255, 70),
        "core": (125, 255, 76),
        "glowHex": "#5CFF46",
        "coreHex": "#7DFF4C",
    },
    "sky-blue": {
        "label": "gök mavisi",
        "glow": (55, 194, 255),
        "core": (92, 222, 255),
        "glowHex": "#37C2FF",
        "coreHex": "#5CDEFF",
    },
    "pale-green": {
        "label": "soluk yeşil",
        "glow": (134, 221, 162),
        "core": (183, 233, 175),
        "glowHex": "#86DDA2",
        "coreHex": "#B7E9AF",
    },
    "dark-green": {
        "label": "koyu yeşil",
        "glow": (48, 154, 83),
        "core": (34, 122, 69),
        "glowHex": "#309A53",
        "coreHex": "#227A45",
    },
    "red": {
        "label": "kırmızı",
        "glow": (255, 55, 55),
        "core": (255, 92, 78),
        "glowHex": "#FF3737",
        "coreHex": "#FF5C4E",
    },
}
GLOW_RGB = VARIANTS["green"]["glow"]
CORE_RGB = VARIANTS["green"]["core"]
GLOW_OPACITY = 0.48
CORE_STRENGTH = 0.72
GLOW_RADIUS_FULL = 18.0
FADE_FRAMES = 2
STROKE_RATIO = 0.10
WORD_GAP_RATIO = 0.14
LINE_GAP_RATIO = 0.08

SHEET_TIMES = [9.98, 10.52, 10.98, 11.86, 12.82, 13.42, 14.34, 16.55]


def run_checked(args: list[str]) -> None:
    subprocess.run(args, check=True)


def parse_jsx_data(path: Path) -> list[list]:
    source = path.read_text(encoding="utf-8")
    match = re.search(r"var DATA = \[\s*(.*?)\s*\];", source, re.S)
    if not match:
        raise RuntimeError("JSX içindeki DATA bloğu bulunamadı.")
    rows: list[list] = []
    for raw_line in match.group(1).splitlines():
        line = raw_line.strip().rstrip(",")
        if line.startswith("["):
            rows.append(json.loads(line))
    return rows


def smoothstep(value: float) -> float:
    value = max(0.0, min(1.0, value))
    return value * value * (3.0 - 2.0 * value)


def word_pulse(now: float, start: float, end: float) -> float:
    duration = max(1.0 / FPS, end - start)
    attack = min(2.0 / FPS, duration * 0.30)
    release = min(2.0 / FPS, duration * 0.30)
    if now < start or now >= end:
        return 0.0
    if now < start + attack:
        return smoothstep((now - start) / max(attack, 1e-6))
    if now > end - release:
        return smoothstep((end - now) / max(release, 1e-6))
    return 1.0


def layer_opacity(now: float, start: float, end: float) -> float:
    fade = min(FADE_FRAMES / FPS, max(0.0, end - start) / 2.0)
    if fade <= 0:
        return 1.0
    if now < start + fade:
        return smoothstep((now - start) / fade)
    if now > end - fade:
        return smoothstep((end - now) / fade)
    return 1.0


def find_chunk(data: list[list], now: float) -> tuple[int, list] | tuple[None, None]:
    # Manuel overlap durumunda daha yeni caption üstte kabul edilir.
    found: tuple[int, list] | tuple[None, None] = (None, None)
    for index, row in enumerate(data):
        if float(row[0]) <= now < float(row[1]):
            found = (index, row)
    return found


def active_word_index(group: list[int], words: list[list], now: float) -> tuple[int | None, float]:
    for word_index in group:
        start, end = float(words[word_index][0]), float(words[word_index][1])
        pulse = word_pulse(now, start, end)
        if pulse > 0:
            return word_index, pulse
    return None, 0.0


def text_layout(
    text: str,
    group: list[int],
    words: list[list],
    font: ImageFont.FreeTypeFont,
    center_x: float,
    center_y: float,
    stroke_width: int,
) -> tuple[list[dict], tuple[float, float, float, float], dict]:
    lines = text.replace("\r", "\n").split("\n")
    line_tokens = [line.split() for line in lines]
    if sum(len(tokens) for tokens in line_tokens) != len(group):
        raise RuntimeError(f"Kelime/satır eşleşmesi bozuk: {text!r} / {group!r}")

    probe = Image.new("L", (8, 8), 0)
    draw = ImageDraw.Draw(probe)
    space_width = float(draw.textlength(" ", font=font))
    extra_word_gap = font.size * WORD_GAP_RATIO
    min_line_gap = max(1.0, font.size * LINE_GAP_RATIO)

    line_records: list[dict] = []
    cursor = 0
    for line_no, tokens in enumerate(line_tokens):
        word_records: list[dict] = []
        x = 0.0
        for token_no, token in enumerate(tokens):
            word_index = group[cursor]
            expected = str(words[word_index][2])
            if token != expected:
                raise RuntimeError(f"Metin eşleşmedi: JSX={token!r}, JSON={expected!r}")
            bbox = draw.textbbox((x, 0), token, font=font, stroke_width=stroke_width, anchor="ls")
            word_records.append({
                "wordIndex": word_index,
                "text": token,
                "x": x,
                "line": line_no,
                "bbox": tuple(float(value) for value in bbox),
            })
            x += float(draw.textlength(token, font=font))
            if token_no < len(tokens) - 1:
                x += space_width + extra_word_gap
            cursor += 1

        line_left = min(record["bbox"][0] for record in word_records)
        line_top = min(record["bbox"][1] for record in word_records)
        line_right = max(record["bbox"][2] for record in word_records)
        line_bottom = max(record["bbox"][3] for record in word_records)
        line_shift_x = -((line_left + line_right) / 2.0)
        for record in word_records:
            record["x"] += line_shift_x
            left, top, right, bottom = record["bbox"]
            record["bbox"] = (left + line_shift_x, top, right + line_shift_x, bottom)
        line_records.append({
            "words": word_records,
            "relativeTop": line_top,
            "relativeBottom": line_bottom,
        })

    # Satırlar teorik leading ile değil, kontur dahil gerçek kutularıyla dizilir.
    previous_bottom: float | None = None
    for line in line_records:
        if previous_bottom is None:
            baseline = 0.0
        else:
            baseline = previous_bottom + min_line_gap - line["relativeTop"]
        line["baseline"] = baseline
        line["top"] = baseline + line["relativeTop"]
        line["bottom"] = baseline + line["relativeBottom"]
        previous_bottom = line["bottom"]
        for record in line["words"]:
            record["baseline"] = baseline
            left, top, right, bottom = record["bbox"]
            record["bbox"] = (left, top + baseline, right, bottom + baseline)

    positions = [record for line in line_records for record in line["words"]]
    block_left = min(record["bbox"][0] for record in positions)
    block_top = min(record["bbox"][1] for record in positions)
    block_right = max(record["bbox"][2] for record in positions)
    block_bottom = max(record["bbox"][3] for record in positions)
    shift_x = center_x - (block_left + block_right) / 2.0
    shift_y = center_y - (block_top + block_bottom) / 2.0
    for record in positions:
        record["x"] += shift_x
        record["baseline"] += shift_y
        left, top, right, bottom = record["bbox"]
        record["bbox"] = (left + shift_x, top + shift_y, right + shift_x, bottom + shift_y)

    bbox = (
        block_left + shift_x,
        block_top + shift_y,
        block_right + shift_x,
        block_bottom + shift_y,
    )
    metrics = {
        "wordGap": space_width + extra_word_gap,
        "minimumLineGap": min_line_gap,
        "lineCount": len(line_records),
    }
    return positions, bbox, metrics


def fitted_text_layout(
    text: str,
    group: list[int],
    words: list[list],
    font_path: Path,
    initial_font_size: int,
    zone_width: float,
    center_x: float,
    center_y: float,
) -> tuple[ImageFont.FreeTypeFont, int, list[dict], tuple[float, float, float, float], dict]:
    font_size = initial_font_size
    for _ in range(5):
        font = ImageFont.truetype(str(font_path), font_size)
        stroke_width = max(2, int(round(font_size * STROKE_RATIO)))
        positions, bbox, metrics = text_layout(
            text, group, words, font, center_x, center_y, stroke_width
        )
        visible_width = bbox[2] - bbox[0]
        if visible_width <= zone_width or font_size <= 8:
            return font, stroke_width, positions, bbox, metrics
        font_size = max(8, int(math.floor(font_size * zone_width / visible_width * 0.995)))
    return font, stroke_width, positions, bbox, metrics


def make_texture_canvas(texture: Image.Image, center_x: float, center_y: float) -> Image.Image:
    # 1024 px final doku karesinin yarım çözünürlükteki eşleniği.
    tile_size = int(round(1024 * SCALE))
    tile = texture.resize((tile_size, tile_size), Image.Resampling.LANCZOS).convert("RGB")
    canvas = Image.new("RGB", (WIDTH, HEIGHT), (220, 210, 180))
    left = int(round(center_x - tile_size / 2))
    top = int(round(center_y - tile_size / 2))
    canvas.paste(tile, (left, top))
    return canvas


def render_caption(
    frame: Image.Image,
    now: float,
    data: list[list],
    groups: list[list[int]],
    words: list[list],
    zones: dict,
    font_path: Path,
    texture: Image.Image,
) -> tuple[Image.Image, str]:
    chunk_index, row = find_chunk(data, now)
    if row is None or chunk_index is None:
        return frame, ""

    start, end, x, y, font_size, _zone, text = row
    opacity = layer_opacity(now, float(start), float(end))
    if opacity <= 0:
        return frame, ""

    # Mevcut JSX'teki iki karelik %90 -> %100 pop hareketi.
    pop = 1.0
    pop_end = float(start) + FADE_FRAMES / FPS
    if now < pop_end:
        pop = 0.90 + 0.10 * smoothstep((now - float(start)) / max(pop_end - float(start), 1e-6))

    scaled_font_size = max(8, int(round(float(font_size) * SCALE * pop)))
    center_x = float(x) * SCALE
    center_y = float(y) * SCALE
    group = [int(value) for value in groups[chunk_index]]
    zone_name = str(_zone)
    zone_width = float(zones.get(zone_name, {}).get("w", 960)) * SCALE

    font, stroke_width, positions, _bbox, _metrics = fitted_text_layout(
        str(text), group, words, font_path, scaled_font_size, zone_width, center_x, center_y
    )
    active_index, pulse = active_word_index(group, words, now)

    fill_mask = Image.new("L", (WIDTH, HEIGHT), 0)
    active_mask = Image.new("L", (WIDTH, HEIGHT), 0)
    outline = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    fill_draw = ImageDraw.Draw(fill_mask)
    active_draw = ImageDraw.Draw(active_mask)
    outline_draw = ImageDraw.Draw(outline)
    for record in positions:
        word_index = record["wordIndex"]
        token = record["text"]
        px = record["x"]
        py = record["baseline"]
        fill_draw.text((px, py), token, font=font, fill=255, anchor="ls")
        outline_draw.text(
            (px, py), token, font=font, fill=(0, 0, 0, 255),
            stroke_width=stroke_width, stroke_fill=(0, 0, 0, 255), anchor="ls"
        )
        if word_index == active_index:
            active_draw.text((px, py), token, font=font, fill=255, anchor="ls")

    texture_canvas = make_texture_canvas(texture, center_x, center_y)
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))

    if pulse > 0:
        glow_mask = active_mask.filter(ImageFilter.GaussianBlur(GLOW_RADIUS_FULL * SCALE))
        glow_mask = glow_mask.point(lambda value: int(value * GLOW_OPACITY * pulse))
        glow_layer = Image.new("RGBA", (WIDTH, HEIGHT), (*GLOW_RGB, 0))
        glow_layer.putalpha(glow_mask)
        overlay = Image.alpha_composite(overlay, glow_layer)

    overlay = Image.alpha_composite(overlay, outline)
    texture_rgba = texture_canvas.convert("RGBA")
    texture_rgba.putalpha(fill_mask)
    overlay = Image.alpha_composite(overlay, texture_rgba)

    if pulse > 0:
        base_rgb = texture_canvas
        core_solid = Image.new("RGB", (WIDTH, HEIGHT), CORE_RGB)
        # Doğrudan renk karışımı, açık krem dokuda da aktif kelimeyi net ayırır;
        # kalan doku oranı piksel detayının görünmesini sürdürür.
        bright = Image.blend(base_rgb, core_solid, CORE_STRENGTH * pulse).convert("RGBA")
        bright.putalpha(active_mask.point(lambda value: int(value * pulse)))
        overlay = Image.alpha_composite(overlay, bright)

    if opacity < 0.999:
        alpha = overlay.getchannel("A").point(lambda value: int(value * opacity))
        overlay.putalpha(alpha)

    output = Image.alpha_composite(frame.convert("RGBA"), overlay).convert("RGB")
    active_text = str(words[active_index][2]) if active_index is not None else ""
    return output, active_text


def make_contact_sheet(samples: list[tuple[float, str, Image.Image]], destination: Path) -> None:
    thumb_w, thumb_h = 270, 480
    label_h = 42
    margin = 12
    columns = 4
    rows = math.ceil(len(samples) / columns)
    sheet = Image.new(
        "RGB",
        (columns * thumb_w + (columns + 1) * margin, rows * (thumb_h + label_h) + (rows + 1) * margin),
        (15, 15, 15),
    )
    label_font = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 20)
    draw = ImageDraw.Draw(sheet)
    for index, (timestamp, word, frame) in enumerate(samples):
        column = index % columns
        row = index // columns
        x = margin + column * (thumb_w + margin)
        y = margin + row * (thumb_h + label_h + margin)
        sheet.paste(frame.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS), (x, y))
        label = f"{timestamp:05.2f}s  {word or '—'}"
        draw.text((x + thumb_w / 2, y + thumb_h + label_h / 2), label, font=label_font, fill=(235, 235, 235), anchor="mm")
    destination.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(destination, format="PNG", optimize=True)


def make_layout_report(
    data: list[list],
    groups: list[list[int]],
    words: list[list],
    zones: dict,
    font_path: Path,
) -> dict:
    chunks: list[dict] = []
    total_collisions = 0
    all_word_gaps: list[float] = []
    all_line_gaps: list[float] = []

    for chunk_index, row in enumerate(data):
        _start, _end, x, y, font_size, zone_name, text = row
        group = [int(value) for value in groups[chunk_index]]
        zone_width = float(zones.get(str(zone_name), {}).get("w", 960)) * SCALE
        font, stroke_width, positions, bbox, _metrics = fitted_text_layout(
            str(text), group, words, font_path,
            max(8, int(round(float(font_size) * SCALE))),
            zone_width, float(x) * SCALE, float(y) * SCALE,
        )

        collisions: list[dict] = []
        for left_index, left in enumerate(positions):
            for right in positions[left_index + 1:]:
                a = left["bbox"]
                b = right["bbox"]
                overlap_x = min(a[2], b[2]) - max(a[0], b[0])
                overlap_y = min(a[3], b[3]) - max(a[1], b[1])
                if overlap_x > 0 and overlap_y > 0:
                    collisions.append({"a": left["text"], "b": right["text"]})

        for line_no in sorted({int(record["line"]) for record in positions}):
            line_words = sorted(
                [record for record in positions if int(record["line"]) == line_no],
                key=lambda record: record["bbox"][0],
            )
            for left, right in zip(line_words, line_words[1:]):
                all_word_gaps.append((right["bbox"][0] - left["bbox"][2]) / SCALE)

        line_boxes: list[tuple[float, float]] = []
        for line_no in sorted({int(record["line"]) for record in positions}):
            line_words = [record for record in positions if int(record["line"]) == line_no]
            line_boxes.append((
                min(record["bbox"][1] for record in line_words),
                max(record["bbox"][3] for record in line_words),
            ))
        for upper, lower in zip(line_boxes, line_boxes[1:]):
            all_line_gaps.append((lower[0] - upper[1]) / SCALE)

        total_collisions += len(collisions)
        chunks.append({
            "index": chunk_index,
            "text": str(text).replace("\r", " / "),
            "fontSizeAt1080": round(font.size / SCALE, 2),
            "strokeAt1080": round(stroke_width / SCALE, 2),
            "bboxAt1080": [round(value / SCALE, 2) for value in bbox],
            "collisions": collisions,
        })

    return {
        "engine": "shared-baseline-real-bounds-v1",
        "chunkCount": len(chunks),
        "collisionCount": total_collisions,
        "minimumWordGapAt1080": round(min(all_word_gaps), 2) if all_word_gaps else None,
        "minimumLineGapAt1080": round(min(all_line_gaps), 2) if all_line_gaps else None,
        "wordGapRatio": WORD_GAP_RATIO,
        "lineGapRatio": LINE_GAP_RATIO,
        "chunks": chunks,
    }


def main() -> None:
    global GLOW_RGB, CORE_RGB, START, DURATION, SHEET_TIMES
    parser = argparse.ArgumentParser()
    parser.add_argument("--variant", choices=sorted(VARIANTS), default="green")
    parser.add_argument("--full", action="store_true", help="Videonun tamamını render et")
    args = parser.parse_args()
    variant = VARIANTS[args.variant]
    GLOW_RGB = variant["glow"]
    CORE_RGB = variant["core"]
    suffix = "" if args.variant == "green" else f"-{args.variant}"
    if args.full:
        START = 0.0
        DURATION = 34.50
        SHEET_TIMES = [
            4.50, 5.50, 6.50, 7.50, 8.90, 10.50, 11.90, 13.50,
            14.40, 15.60, 16.50, 17.50, 18.50, 19.30, 20.50, 21.80,
            22.80, 24.00, 25.50, 26.50, 27.50, 28.80, 29.80, 31.00,
            32.00, 32.70, 33.50,
        ]
        suffix += "-final"
    output_video = ROOT / "texture-preview" / f"preview-b-word-glow{suffix}.mp4"
    output_sheet = ROOT / "texture-preview" / f"preview-b-word-glow{suffix}-contact-sheet.png"
    output_settings = ROOT / "texture-preview" / f"preview-b-word-glow{suffix}-settings.json"
    output_layout_report = ROOT / "texture-preview" / f"preview-b-word-glow{suffix}-layout-report.json"

    for path in (SOURCE, CAPTIONS_JSON, CAPTIONS_JSX, TEXTURE_B):
        if not path.exists():
            raise FileNotFoundError(path)

    config = json.loads(CAPTIONS_JSON.read_text(encoding="utf-8"))
    words = config["words"]
    groups = config["groups"]
    data = parse_jsx_data(CAPTIONS_JSX)
    if len(data) != len(groups):
        raise RuntimeError(f"Chunk sayısı uyuşmuyor: JSX={len(data)}, JSON={len(groups)}")

    font_path = Path(config["fontFile"])
    if not font_path.exists():
        font_path = ROOT / "Minecraft-TR.ttf"
    if not font_path.exists():
        raise FileNotFoundError(font_path)

    layout_report = make_layout_report(data, groups, words, config["zones"], font_path)
    output_layout_report.write_text(
        json.dumps(layout_report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    if layout_report["collisionCount"] != 0:
        raise RuntimeError(f"Yerleşim çakışması bulundu: {layout_report['collisionCount']}")

    output_video.parent.mkdir(parents=True, exist_ok=True)
    source_texture = Image.open(TEXTURE_B).convert("RGB")
    # Kaynak üretimde sağ altta bulunan küçük parıltı işaretini dışarıda bırakır
    # ve planlanan 1024x1024 seçili texture ölçüsünü sabitler.
    crop_size = min(1024, source_texture.width, source_texture.height)
    crop_left = (source_texture.width - crop_size) // 2
    crop_top = (source_texture.height - crop_size) // 2
    texture = source_texture.crop((crop_left, crop_top, crop_left + crop_size, crop_top + crop_size))
    texture.save(TEXTURE_SELECTED, format="PNG", optimize=True)

    decoder = subprocess.Popen(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{START:.6f}",
            "-i", str(SOURCE), "-t", f"{DURATION:.6f}", "-vf", f"scale={WIDTH}:{HEIGHT},fps={FPS}",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    encoder = subprocess.Popen(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS), "-i", "pipe:0",
            "-ss", f"{START:.6f}", "-t", f"{DURATION:.6f}", "-i", str(SOURCE),
            "-map", "0:v:0", "-map", "1:a:0?", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", str(output_video),
        ],
        stdin=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    if decoder.stdout is None or encoder.stdin is None:
        raise RuntimeError("FFmpeg pipe açılamadı.")

    frame_bytes = WIDTH * HEIGHT * 3
    samples: list[tuple[float, str, Image.Image]] = []
    wanted = list(SHEET_TIMES)
    frame_index = 0
    while True:
        raw = decoder.stdout.read(frame_bytes)
        if len(raw) != frame_bytes:
            break
        now = START + frame_index / FPS
        frame = Image.frombytes("RGB", (WIDTH, HEIGHT), raw)
        rendered, active_text = render_caption(frame, now, data, groups, words, config["zones"], font_path, texture)
        encoder.stdin.write(rendered.tobytes())
        while wanted and now >= wanted[0] - 0.5 / FPS:
            samples.append((now, active_text, rendered.copy()))
            wanted.pop(0)
        frame_index += 1

    decoder.stdout.close()
    encoder.stdin.close()
    decoder_code = decoder.wait()
    encoder_code = encoder.wait()
    if decoder_code != 0 or encoder_code != 0:
        raise RuntimeError(f"FFmpeg hata kodu: decoder={decoder_code}, encoder={encoder_code}")

    make_contact_sheet(samples, output_sheet)
    settings = {
        "reference": "https://www.instagram.com/p/DGTjB4auOaD/",
        "style": f"B texture + active-word {variant['label']} glow",
        "variant": args.variant,
        "preview": {"start": START, "duration": DURATION, "fps": FPS, "size": [WIDTH, HEIGHT]},
        "glow": {
            "color": variant["glowHex"],
            "coreColor": variant["coreHex"],
            "opacity": GLOW_OPACITY,
            "coreStrength": CORE_STRENGTH,
            "radiusAt1080": GLOW_RADIUS_FULL,
            "attackFrames": 2,
            "releaseFrames": 2,
        },
        "strokeRatio": STROKE_RATIO,
        "layout": {
            "engine": layout_report["engine"],
            "wordGapRatio": WORD_GAP_RATIO,
            "lineGapRatio": LINE_GAP_RATIO,
            "collisionCount": layout_report["collisionCount"],
            "minimumWordGapAt1080": layout_report["minimumWordGapAt1080"],
            "minimumLineGapAt1080": layout_report["minimumLineGapAt1080"],
        },
        "texture": str(TEXTURE_SELECTED),
        "source": str(SOURCE),
        "framesRendered": frame_index,
    }
    output_settings.write_text(json.dumps(settings, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "variant": args.variant,
        "video": str(output_video),
        "sheet": str(output_sheet),
        "layoutReport": str(output_layout_report),
        "collisions": layout_report["collisionCount"],
        "frames": frame_index,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
