"""
Retime template for video-time-agent.

Rewrite SRC, OUT, FPS and the PIECES table per job, then run. Every piece is
rendered to its own file and frame-checked before the concat, so a bad piece
fails loudly instead of silently shifting the timeline.

Piece row: (name, src_start_frame, src_end_frame, out_frames, mode)
  "speed"  -> retime the source range into exactly out_frames
  "freeze" -> hold src_start_frame for out_frames (src_end_frame = start + 1)

Rules enforced by the budget, not by this script (see skills/TIME_BUDGET.md):
  - transition windows stay 1x  (out_frames == src range length)
  - the last 0.2s of every scene stays 1x
  - factor > 2.0 uses slow + freeze instead of a flat slowdown
  - sum(out_frames) must equal the target frame count exactly
"""

import subprocess
import sys
from pathlib import Path

SRC = Path(r"...\SRC.mp4")
OUT = Path(r"...\OUT.mp4")
WORK = Path(__file__).parent / "pieces"
FPS = 30
SILENT = True  # False -> kaynak sesi tasi; ses bindirme ayri bir karardir

PIECES = [
    # (name,        a,    b,   out,  mode)
    ("s1_body",     0,   197,  182, "speed"),
    ("s1_trans",  197,   205,    8, "speed"),   # gecis, 1x
    ("s2_body",   205,   343,  161, "speed"),
    ("s2_trans",  343,   347,    4, "speed"),   # gecis, 1x
    ("s3_fill",   347,   458,  166, "speed"),   # 1.5x yavas
    ("s3_hold",   457,   458,  114, "freeze"),  # dolmus hali sabit
    ("s3_tail",   458,   464,    6, "speed"),   # son 0.2s, 1x
    ("s3_trans",  464,   482,   18, "speed"),   # flash, 1x
    ("s4_body",   482,   592,  170, "speed"),
    ("s4_tail",   592,   598,    6, "speed"),   # son 0.2s, 1x
    ("outro_body", 598,  721,  108, "speed"),
    ("outro_tail", 721,  727,    6, "speed"),   # fade-out, 1x
]

ENC = ["-c:v", "libx264", "-preset", "slow", "-crf", "16",
       "-pix_fmt", "yuv420p", "-profile:v", "main", "-r", str(FPS)]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print(" ".join(str(c) for c in cmd))
        print(r.stderr[-3000:])
        sys.exit(1)
    return r


def frame_count(path):
    out = run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v",
               "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0",
               str(path)]).stdout
    return int(out.strip().rstrip(","))


def main():
    target = sum(p[3] for p in PIECES)
    print(f"target: {target} frames = {target / FPS:.3f}s @ {FPS}fps\n")

    WORK.mkdir(parents=True, exist_ok=True)
    for f in WORK.glob("*.mp4"):
        f.unlink()

    used = 0
    for name, a, b, out_n, mode in PIECES:
        dst = WORK / f"{name}.mp4"
        if mode == "freeze":
            vf = (f"trim=start_frame={a}:end_frame={b},setpts=N/{FPS}/TB,"
                  f"loop=loop={out_n - 1}:size=1:start=0,setpts=N/{FPS}/TB")
        else:
            # setpts+fps can land one frame short from rounding; clone a few tail
            # frames so -frames:v can always cut to the exact target.
            vf = (f"trim=start_frame={a}:end_frame={b},"
                  f"setpts=(PTS-STARTPTS)*{out_n / (b - a):.9f},"
                  f"fps={FPS},tpad=stop_mode=clone:stop=4")
            used += b - a

        run(["ffmpeg", "-v", "error", "-y", "-i", str(SRC), "-vf", vf,
             "-an", "-frames:v", str(out_n), *ENC, str(dst)])

        got = frame_count(dst)
        print(f"{'OK ' if got == out_n else '!! '}{name:12s} "
              f"src[{a:4d}:{b:4d}] -> {got:4d} fr ({got / FPS:6.3f}s) {mode}")
        if got != out_n:
            sys.exit(f"frame count mismatch on {name}: wanted {out_n}, got {got}")

    listing = WORK / "concat.txt"
    listing.write_text("".join(f"file '{(WORK / (n + '.mp4')).as_posix()}'\n"
                               for n, *_ in PIECES), encoding="utf-8")

    audio = ["-an"] if SILENT else ["-c:a", "copy"]
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0",
         "-i", str(listing), *audio, *ENC, str(OUT)])

    total_src = frame_count(SRC)
    got = frame_count(OUT)
    print(f"\nsource frames used: {used} / {total_src}")
    print(f"OUT {OUT}")
    print(f"    {got} frames, {got / FPS:.3f}s")
    if got != target:
        sys.exit(f"final mismatch: wanted {target}, got {got}")


if __name__ == "__main__":
    main()
