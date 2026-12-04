# Skill: RETIME_BUILD

## Purpose
Turn the approved frame budget into an executable retime script, render it piece by piece, and concatenate to produce the output video.

## Serves Goals
- Total duration fits the target
- Transitions stay intact

## Inputs
- The approved frame budget from `TIME_BUDGET`
- Source video
- Source encoding profile (resolution, pix_fmt, profile)
- `scripts/retime_template.py`

**Prerequisite:** explicit human approval. Without approval this skill does not run.

## Process

### 1. Write the `PIECES` table
Each row: `(isim, src_başlangıç_kare, src_bitiş_kare, çıktı_kare, mod)` (name, src start frame, src end frame, output frames, mode)

- `"speed"` → retime the source range to the output frame count (for 1×, output = source)
- `"freeze"` → freeze a single frame for the output frame count

Keep naming readable: `s3_fill`, `s3_hold`, `s3_tail`, `s3_trans`.

### 2. Set the encoding to match the source
```
-c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -profile:v main -r <fps>
```
CRF 16 = visually near-lossless; prevents cumulative degradation in chained revisions.

### 3. Render piece by piece
**Do not use one giant `filter_complex`** — you cannot see which piece the error is in.

`speed` mode:
```
trim=start_frame=A:end_frame=B,setpts=(PTS-STARTPTS)*<faktör>,fps=<FPS>,tpad=stop_mode=clone:stop=4
```
`tpad` is required: from rounding, `setpts`+`fps` can come out **one frame short**. `-frames:v N` cuts the extra cloned frames.

`freeze` mode:
```
trim=start_frame=A:end_frame=A+1,setpts=N/<FPS>/TB,loop=loop=<N-1>:size=1:start=0,setpts=N/<FPS>/TB
```

Each piece is cut with `-frames:v <çıktı_kare>` (output frames).

### 4. Verify each piece
```bash
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 piece.mp4
```
If the frame count does not equal the target, **stop and exit** — do not feed a broken piece into the concat.

### 5. Concatenate
```bash
ffmpeg -f concat -safe 0 -i concat.txt -an <ENC> OUT.mp4
```
`concat.txt` paths are written with POSIX separators, in UTF-8 (there are folder names with Turkish characters).

If audio is not wanted, `-an`. If it is wanted, a separate mux step — overlaying retimed audio onto the video is a separate decision; do not assume it.

### 6. Name and deliver
- Output next to the source, under a new name **continuing the existing naming** (`1-FİNAL2.mp4` → `1-FİNAL3.mp4`)
- Never write to an existing name
- Permanently copy the production script to the same folder as the video (`retime_<ad>.py`) — if the duration changes, the table is edited and rerun

## Outputs
- Retimed video (next to the source, new name)
- `retime_<ad>.py` production script
- Piece-by-piece frame verification log

## Quality Bar
- Each piece's frame count is **exactly** equal to its target (`OK` line in the log)
- The frame count of the concat output equals the budget total
- The source file is unchanged
- The script is idempotent: `pieces/` is cleaned from scratch, the same input gives the same output
- The number of source frames used is reported (justified if any were discarded)

## Tools
- `ffmpeg` (trim, setpts, fps, tpad, loop, concat)
- `ffprobe -count_frames`
- `scripts/retime_template.py`
- Python: raw string paths + `subprocess(..., encoding="utf-8", errors="replace")` — for paths with Turkish characters

## Integration
Takes the approved budget from `TIME_BUDGET`, hands the output video to `VERIFY_TIMING`. No delivery without verification running.
