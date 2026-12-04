# Skill: PROCEDURAL_BUILD

## Purpose
Produce deterministic assets with code — mesh/structure/VFX/UI with Luau, textures and sound with Python. Zero generation quota, low local load (CPU).

## Serves Goals
- Request fulfillment
- Hardware discipline

## Inputs
- `route.md` (PROCEDURAL_BUILD selected)
- `brief.md` — size, parts, palette, pattern/sound type
- Fixed seed (reproducibility)

## Process

### A. Luau procedural (building/prop/terrain/VFX/UI)
1. Write a fixed-seed generator script (`execute_luau` or a generator in Studio).
2. Primitives only (Part/WedgePart) + MeshPart where needed/appropriate; a single PrimaryPart + correct Pivot.
3. Limit the number of physical parts; collision only on the main body.
4. Model the output into quarantine (`Workspace/QuarantineAssets/` or `ReplicatedStorage/QuarantineAssets/`).
5. Write seed + parameters to the manifest (only the generator + manifest are kept in Git).

### B. Python procedural texture (Pillow/NumPy — CPU)
1. FBM/Perlin/Voronoi noise + sine distortion; seamless edges (modulo wrap).
2. Palette from the brief; 512 or 1024 tileable PNG.
3. Derive the normal map from a grey height map with Sobel (if needed).
4. Watermark/meaningless pattern check (none — generation is clean).

### C. Python/FFmpeg procedural sound (CPU)
> **Main skill: ANIMATE_SFX (S1).** Sound/SFX + animation details are there (type templates, loop seam test, import quota gate). Below is a summary.
1. 48 kHz mono WAV; prevent start/end clicks with an envelope; no DC offset; peak < -1 dBFS.
2. Layered synthesis (sine ping + noise transient + tail).
3. 3-5 seed variants, loudness difference ≤1 dB.

## Outputs
- Studio quarantine model (Luau) or `outputs/<...>/*.png` / `*.wav`
- Generator code + seed + parameters → manifest

## Quality Bar
Same seed → same output (verify). Luau: within the physical part limit, single Pivot. Texture: seamless (tile test). Sound: no clicks, no DC offset.

## Tools
- Roblox_Studio MCP `execute_luau`, `multi_edit`, `screen_capture`.
- Python: Pillow, NumPy; FFmpeg. (CPU — no GPU needed.)

## Integration
Output → VALIDATE_QA. If texture/sound, for upload use `upload_image`/audio import (verify quota, approval gate).
