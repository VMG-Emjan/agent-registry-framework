#!/usr/bin/env python3
"""Renderı codec, kare, BT.709, ses ve gerçek alfa düzlemi açısından doğrular."""

from __future__ import annotations

import argparse
import json
import subprocess
from fractions import Fraction
from pathlib import Path


def run_json(command: list[str]) -> dict:
    process = subprocess.run(
        command,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return json.loads(process.stdout)


def fraction(value: str | None) -> Fraction | None:
    if not value or value in {"0/0", "N/A"}:
        return None
    return Fraction(value)


def decode_alpha(path: Path, codec: str, frame: int, width: int, height: int) -> dict:
    command = ["ffmpeg", "-hide_banner", "-loglevel", "error"]
    if codec == "vp9":
        command.extend(["-c:v", "libvpx-vp9"])
    command.extend(
        [
            "-i",
            str(path),
            "-vf",
            f"select=eq(n\\,{frame}),alphaextract",
            "-frames:v",
            "1",
            "-pix_fmt",
            "gray",
            "-f",
            "rawvideo",
            "pipe:1",
        ]
    )
    process = subprocess.run(command, check=True, capture_output=True)
    payload = process.stdout
    expected = width * height
    if len(payload) < expected:
        raise RuntimeError(
            f"Alfa düzlemi eksik decode edildi: {len(payload)} byte, beklenen en az {expected}."
        )
    plane = payload[:expected]
    minimum = min(plane)
    maximum = max(plane)
    nonzero = sum(value > 0 for value in plane)
    nonopaque = sum(value < 255 for value in plane)
    return {
        "sampleFrame": frame,
        "min": minimum,
        "max": maximum,
        "nonzeroPixels": nonzero,
        "nonopaquePixels": nonopaque,
        "hasVisibleContent": maximum > 0,
        "hasTransparency": minimum < 255,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True, type=Path)
    parser.add_argument("--kind", required=True, choices=["vp9-alpha", "prores4444-alpha"])
    parser.add_argument("--width", required=True, type=int)
    parser.add_argument("--height", required=True, type=int)
    parser.add_argument("--fps", required=True, type=Fraction)
    parser.add_argument("--frames", required=True, type=int)
    parser.add_argument(
        "--audio-policy",
        default="none",
        choices=["none", "silent-48k-stereo", "provided-audio"],
    )
    parser.add_argument("--sample-frame", type=int)
    parser.add_argument("--require-bt709", action="store_true")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()

    target = args.file.resolve()
    if not target.is_file():
        raise FileNotFoundError(target)

    probe = run_json(
        [
            "ffprobe",
            "-v",
            "error",
            "-count_frames",
            "-show_streams",
            "-show_format",
            "-of",
            "json",
            str(target),
        ]
    )
    video_streams = [stream for stream in probe.get("streams", []) if stream.get("codec_type") == "video"]
    audio_streams = [stream for stream in probe.get("streams", []) if stream.get("codec_type") == "audio"]
    failures: list[str] = []

    if len(video_streams) != 1:
        failures.append(f"Tam bir video stream bekleniyordu, bulunan: {len(video_streams)}")
        video = video_streams[0] if video_streams else {}
    else:
        video = video_streams[0]

    actual_frames_raw = video.get("nb_read_frames") or video.get("nb_frames")
    try:
        actual_frames = int(actual_frames_raw)
    except (TypeError, ValueError):
        actual_frames = None

    actual_fps = fraction(video.get("avg_frame_rate")) or fraction(video.get("r_frame_rate"))
    tags = {str(key).lower(): str(value) for key, value in video.get("tags", {}).items()}
    codec = video.get("codec_name")
    profile = str(video.get("profile", ""))
    pix_fmt = str(video.get("pix_fmt", ""))

    if video.get("width") != args.width or video.get("height") != args.height:
        failures.append(
            f"Boyut yanlış: {video.get('width')}x{video.get('height')}, beklenen {args.width}x{args.height}."
        )
    if actual_fps != args.fps:
        failures.append(f"FPS yanlış: {actual_fps}, beklenen {args.fps}.")
    if actual_frames != args.frames:
        failures.append(f"Kare sayısı yanlış: {actual_frames}, beklenen {args.frames}.")

    if args.kind == "vp9-alpha":
        if codec != "vp9":
            failures.append(f"Codec VP9 değil: {codec}")
        if tags.get("alpha_mode") != "1":
            failures.append(f"WebM alpha_mode=1 değil: {tags.get('alpha_mode')!r}")
    else:
        if codec != "prores":
            failures.append(f"Codec ProRes değil: {codec}")
        if "4444" not in profile:
            failures.append(f"ProRes profili 4444 değil: {profile}")
        if not pix_fmt.startswith("yuva444p"):
            failures.append(f"ProRes decode pix_fmt alfa 4:4:4 değil: {pix_fmt}")

    if args.audio_policy == "none" and audio_streams:
        failures.append(f"Ses politikası none; {len(audio_streams)} audio stream bulundu.")
    elif args.audio_policy == "silent-48k-stereo":
        if len(audio_streams) != 1:
            failures.append("48 kHz stereo için tam bir audio stream bekleniyordu.")
        else:
            audio = audio_streams[0]
            if int(audio.get("sample_rate", 0)) != 48000 or int(audio.get("channels", 0)) != 2:
                failures.append("Audio stream 48 kHz stereo değil.")
    elif args.audio_policy == "provided-audio" and not audio_streams:
        failures.append("provided-audio istendi ancak audio stream yok.")

    if args.require_bt709:
        color_fields = {
            str(video.get("color_space", "")).lower(),
            str(video.get("color_primaries", "")).lower(),
        }
        if "bt709" not in color_fields:
            failures.append(
                f"BT.709 etiketi yok: space={video.get('color_space')}, primaries={video.get('color_primaries')}"
            )

    sample_frame = args.sample_frame if args.sample_frame is not None else min(args.frames - 1, max(0, args.frames // 2))
    alpha = None
    try:
        alpha = decode_alpha(target, codec or "", sample_frame, args.width, args.height)
        if not alpha["hasVisibleContent"]:
            failures.append(f"Örnek karede görünür alfa içeriği yok: {sample_frame}")
        if not alpha["hasTransparency"]:
            failures.append(f"Örnek kare tamamen opak: {sample_frame}")
    except Exception as error:
        failures.append(f"Gerçek alfa decode testi başarısız: {type(error).__name__}: {error}")

    report = {
        "status": "PASS" if not failures else "FAIL",
        "file": str(target),
        "kind": args.kind,
        "video": video,
        "audioStreams": audio_streams,
        "alpha": alpha,
        "failures": failures,
    }
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())

