# Skill: PALETTE_LOCK

## Purpose
Lock the output to a specific hex palette — exact match with the game's existing palette or with known retro palettes (PICO-8, SLSO8, etc.).

## Serves Goals
- Clean grid output (palette consistency)

## Inputs
- Image(s) + palette source. The palette comes in one of three ways:
  1. The human gives a hex list directly
  2. A reference sprite is given → extract its palette (below)
  3. A known palette name is given → take it from MEMORY.md / the known palettes table

## Process
1. Prepare the palette list: 6-digit hex, comma-separated, NO `#` sign (the CLI does not accept it).
2. If extracting the palette from a reference sprite is needed: count the unique colours with Python/PowerShell; if there are >24 colours, ask the human (which colours take priority?).
3. Run:
   ```powershell
   & "scripts\spritefusion-pixel-snapper.exe" <girdi> <cikti.png> --palette "0d2b45,203c56,544e68,8d697a"
   ```
   Note: when `--palette` is given, the colour count argument is unnecessary — the palette wins.
4. QUALITY_GATE + extra check: are the unique colours in the output a subset of the palette? (Verify with a script, not by eye.)
5. Write the palette and the colour-fidelity result to the report.

## Outputs
- Palette-locked PNG(s)
- The hex list of the palette used, in the report

## Quality Bar
- There must not be even ONE colour outside the palette in the output (programmatic verification is mandatory).
- If the palette is ≤4 colours and the image turns to mush, go back to the human (the palette is too narrow).

## Tools
- `scripts/spritefusion-pixel-snapper.exe`
- A one-line Python (Pillow) or PowerShell script for colour verification

## Integration
- The `--palette` variant of the SNAP_SINGLE/SNAP_BATCH flow; the last step is still QUALITY_GATE.
- Save frequently used palettes in MEMORY.md by name (e.g. "unshaped-ana-palet: ...").
