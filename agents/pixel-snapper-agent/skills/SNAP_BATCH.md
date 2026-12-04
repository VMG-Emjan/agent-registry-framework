# Skill: SNAP_BATCH

## Purpose
Batch-process a folder full of images with a single command (the CLI runs in parallel with rayon).

## Serves Goals
- Batch reliability (unprocessable ≤5%)

## Inputs
- `data/imports/<batch-adi>/` folder (may be mixed PNG/JPEG)
- Optional: colour count, common pixel-size, common palette

## Process
1. List the input folder, note the number of supported files.
2. Create the output folder (DIFFERENT from the input): `outputs/YYYY-MM-DD_pixel-snapper-agent_<batch-adi>/`.
3. Decide whether the set is homogeneous: if it comes from the same production source (e.g. a single ComfyUI session), a common `--pixel-size` makes sense; if it is mixed, leave it to automatic detection.
   ```powershell
   & "scripts\spritefusion-pixel-snapper.exe" <girdi_klasoru> <cikti_klasoru> <renk_sayisi> [--pixel-size N] [--palette HEX,...]
   ```
4. Collect the detected pixel-size values per file from the CLI report. In a homogeneous set, if the values are inconsistent (e.g. most are 8, one is 3), those files are suspicious — flag them.
5. QUALITY_GATE: sample the outputs (≤10 files: all; >10: largest, smallest, suspicious ones + 5 random).
6. Reprocess the failed files one by one with manual parameters via the SNAP_SINGLE flow.
7. Write the batch report: total/successful/reprocessed/failed + parameter table.

## Outputs
- PNGs in `outputs/.../` with the same names as the input
- `outputs/YYYY-MM-DD_pixel-snapper-agent_rapor.md`

## Quality Bar
- Failed files ≤5% (excluding corrupt input), otherwise escalate to the human.
- In a homogeneous set all outputs must have been processed with the same pixel-size.

## Tools
- `scripts/spritefusion-pixel-snapper.exe`

## Integration
- Failed files fall to SNAP_SINGLE; palette requirements are subject to the PALETTE_LOCK rule; the last step is QUALITY_GATE.
