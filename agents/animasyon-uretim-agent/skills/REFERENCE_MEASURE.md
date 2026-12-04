# Skill — REFERENCE_MEASURE

## Purpose

Measure not only the reference's look but also its framing, alpha geometry, motion events and export behavior.

## Execution

1. Analyze the reference with `ffprobe`; record width/height, FPS, `nb_frames`, stream/format duration, codec, profile, pix_fmt, alpha tag and audio status.
2. Pick the start, first visible pixel, main motion events, settle, hold and final frames. If change is fast, tighten the sampling interval.
3. If there is a transparent master, extract frames as alpha-preserving PNGs. On each key frame, measure:
   - alpha bounding box,
   - alpha area ratio,
   - center of mass,
   - opaque/semi-transparent pixel counts,
   - main element center/dimensions.
4. Write the first visible frame, full form, overshoot/settle and exit frames into an event timeline.
5. Measure the color palette from alpha > 0 pixels; do not include transparent RGB values in comparisons.
6. Produce a spec in the `references/GOLDEN_REFERENCE_SPEC.json` format and a `golden/` PNG set.

## Matching principle

In `MATCH_REFERENCE` mode, frames with the same number are first compared in the same canvas and alpha space. Automatic scores are diagnostic; they do not replace contact sheet review.

## Quality gate

- Conversion between frame number and time is deterministic via `frame / fps`.
- VFR/CFR and stream-duration/format-duration differences have been reported.
- WebM alpha has not been rejected just by looking at the `pix_fmt` field; `alpha_mode`, decode and real alpha have been tested.
- Golden frames are lossless and transparent.
