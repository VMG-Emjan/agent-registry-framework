# Skill — INTAKE_ASSET_AUDIT

## Purpose

Before starting the animation, inventory the inputs based on their sources, find what is missing and create a reproducible job contract.

## Inputs

- The user's task text and working mode
- Materials folder and references, if any
- Target output folder/slug
- Previous `scene-manifest.json`, `assets-manifest.json` and revision record

## Execution

1. Scan the materials folder read-only; extract the real codec/dimensions/duration/alpha information without trusting the extension.
2. For each used file, record the relative source path, byte size, SHA-256, role and license/note field.
3. Measure the following for PNG/SVG/GIF/video/audio:
   - raster: width, height, color mode and presence of alpha;
   - GIF: frame count, frame durations, loop and disposal information;
   - video/audio: ffprobe stream/format, real frame count, FPS, duration, codec and audio stream;
   - font: family, weight and usage permission.
4. Determine the target technical properties in the order user request → reference → approved previous job → package default.
5. If a missing decision materially changes the result, ask a single concrete question; otherwise write the assumption explicitly in the manifest.
6. Produce `job-spec.json` and `assets-manifest.json`; do not write to the original files.

## Quality gate

- Every used asset is hashed and traceable.
- Alpha/codec/duration have not been assumed just by looking at the file name.
- The output path and slug are definite.
- For `MATCH_REFERENCE`, a reference and a measurable golden set exist; if not, the match claim has been stopped.

## Outputs

- `job-spec.json`
- `assets-manifest.json`
- Short missing-items/assumptions report
