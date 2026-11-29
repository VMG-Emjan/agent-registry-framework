"""
Sample frames from a video and tile them into one labelled contact sheet.

Scene-detect gives boundary timestamps; it does not say what is on screen.
SCENE_MAP and VERIFY_TIMING both require looking at the frames before mapping
blocks to a TimeTable or calling a transition intact.

Usage:
    python contact_sheet.py <video> <out.png> <t1> <t2> ...
    python contact_sheet.py <video> <out.png> --every 1.5
"""

import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

COLS = 7
THUMB_W = 180
PAD = 18


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print(" ".join(str(c) for c in cmd))
        print(r.stderr[-2000:])
        sys.exit(1)
    return r


def duration(video):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                      "-of", "csv=p=0", str(video)]).stdout.strip())


def build(video, out_png, times):
    with tempfile.TemporaryDirectory() as tmp:
        ims = []
        for t in times:
            png = Path(tmp) / f"t{t}.png"
            run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(video),
                 "-frames:v", "1", "-vf", f"scale={THUMB_W}:-1", str(png)])
            ims.append((t, Image.open(png).convert("RGB")))

        w, h = ims[0][1].size
        rows = (len(ims) + COLS - 1) // COLS
        sheet = Image.new("RGB", (COLS * w, rows * (h + PAD)), (20, 20, 20))
        d = ImageDraw.Draw(sheet)
        for i, (t, im) in enumerate(ims):
            r, c = divmod(i, COLS)
            sheet.paste(im, (c * w, r * (h + PAD) + PAD))
            d.text((c * w + 4, r * (h + PAD) + 3), f"t={t}", fill=(255, 220, 0))
        sheet.save(out_png)
    print(f"{out_png}  {len(ims)} frames")


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    video, out_png = sys.argv[1], sys.argv[2]
    rest = sys.argv[3:]
    if rest[0] == "--every":
        step = float(rest[1])
        dur = duration(video)
        times = [round(t, 2) for t in
                 (i * step for i in range(int(dur / step) + 1)) if t < dur]
    else:
        times = [float(t) for t in rest]
    build(video, out_png, times)


if __name__ == "__main__":
    main()
