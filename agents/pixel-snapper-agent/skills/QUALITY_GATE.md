# Skill: QUALITY_GATE

## Purpose
Verify every snap output with visual + programmatic checks before delivery. The mandatory last step of all skills.

## Serves Goals
- Correct grid detection (wrong pixel-size deliveries 0)
- Clean grid output

## Inputs
- Input image + output PNG + the pixel-size and output size reported by the CLI

## Minimum Quality Standard (ABSOLUTE)
Reference = the repo's own showcase output (the hero.png demo). The `scripts/quality_check.py` thresholds were calibrated to this demo (2026-07-17): reconstruction ≤15.0 (demo 14.1), detail-retention ≥0.69 (demo 0.6997). **No output scoring worse than the demo may be delivered.** Thresholds are updated only by recalibration (if the demo changes); they cannot be relaxed case by case.

## Process
0. **Programmatic gate (mandatory first step)**:
   ```powershell
   python scripts/quality_check.py <girdi> <cikti.png> <pixel_size> <renk_sayisi>
   ```
   5 checks: size-sanity, palette, alpha-crispness, reconstruction, detail-retention. Exit 1 = FAILED → change parameters (decrease pixel-size / increase colours), do not move on to visual inspection. The script also produces `*_sidebyside.png`.
1. **Visual comparison**: Open the side-by-side produced by the script with the Read tool. Checklist:
   - Are the main shapes/silhouette preserved? (Are the head and object boundaries recognisable?)
   - Is the detail loss acceptable? (Do critical details like eyes and patterns survive?)
   - No mush? (Have blocks blended into each other and become meaningless?)
2. **Size sanity**: is `output_w × pixel_size ≈ input_w`? If the deviation is large, the detection is suspicious.
3. **Over-shrink check**: If a detailed scene was reduced to <50px per side, the pixel-size chosen was too large → go back to SNAP_SINGLE step 6.
4. **Colour check** (if a palette was given): the programmatic verification in PALETTE_LOCK step 4.
5. **Colour fidelity suspicion**: if a small but meaningful colour region (tongue, eye colour, accent) was lost in quantisation, increase the colour count (16→24) and retry — in the guven_amazed lesson, the pink tongue shifted to amber at 16 colours and came back at 24.
6. Decision: GEÇTİ (passed) / KALDI (failed) (+ the reason and the suggested parameter change). GEÇTİ = both the script and the visual check passed; either one alone is not enough. (The script itself prints `GATE: GECTI` / `GATE: KALDI`.)

## Outputs
- Report line: `[GEÇTİ|KALDI] <dosya> — pixel-size X, çıktı WxH, not`

## Quality Bar
- "I had a look, it seems fine" is NOT ENOUGH — the checklist items are answered one by one.
- A KALDI (failed) output never enters the outputs delivery list.

## Tools
- Read tool (visual PNG inspection)
- If needed, unique colour counting with Pillow

## Integration
- The last step of SNAP_SINGLE, SNAP_BATCH and PALETTE_LOCK. After 3 failed attempts, escalate to the human per RULES.
