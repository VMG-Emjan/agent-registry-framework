# Skill: SNAP_SINGLE

## Purpose
Turn a single PNG/JPEG image, with automatic grid detection, into a grid-aligned, quantised, true-resolution PNG.

## Serves Goals
- Clean grid output (≥90% on the first attempt)
- Correct grid detection (wrong pixel-size deliveries 0)

## Inputs
- An image under `data/imports/` (or an absolute path given by the human)
- Optional: colour count (default 16), pixel-size hint

## Process
1. Open the input with the Read tool, confirm the image type (is it pixel-art-like? If not, return to the human per RULES).
2. Create the output folder: `outputs/YYYY-MM-DD_pixel-snapper-agent_<isim>/`.
3. First pass — automatic detection:
   ```powershell
   & "scripts\spritefusion-pixel-snapper.exe" <girdi> <cikti.png> <renk_sayisi>
   ```
4. Record the `Pixel size: Xpx (auto-detected)` and `Output size: WxH` values from the CLI output.
5. Sanity check: is the output size reasonable for the content complexity? (If a detailed scene dropped below 50px, be suspicious.)
6. Run the QUALITY_GATE skill. If it fails: try `--pixel-size` with half and double the detected value (max 3 attempts), pass each attempt through QUALITY_GATE.
7. Write the passing version to the report: parameters used + input/output sizes.

## Outputs
- `outputs/.../<isim>_snapped.png`
- Report line (parameters, number of attempts, gate result)

## Quality Bar
- It must have passed QUALITY_GATE. No "done" without passing.
- Output is PNG, at true pixel resolution.

## Tools
- `scripts/spritefusion-pixel-snapper.exe`

## Integration
- The last step is always QUALITY_GATE.
- If a fixed palette is needed, PALETTE_LOCK takes the place of this skill (same flow + `--palette`).
