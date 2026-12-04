# COMPOSE_RENDER — Remotion Composition and Render

## Purpose

Use the target video as the composition source inside Remotion; produce a unique composition or revision according to the user's request.

## Core approach

- Accept that every target may be different.
- Do not impose a fixed layout library, a fixed `scenes.json`, or a ready-made template requirement.
- First examine the target video's duration, resolution, FPS, audio, and the materials in the folder.
- If needed, create a target-specific TSX composition or edit the existing composition.
- Switch to non-Remotion project editing only if the user explicitly asks.

## Technical assumptions

### New composition

- Resolution: 1080×1920
- FPS: 30
- Audio: silent if the user did not provide audio

### Existing video revision

- Keep the source resolution unless the user asks otherwise.
- Keep the source FPS unless the user asks otherwise; 30 FPS is fine.
- Keep the existing audio unless the user asks otherwise.

## Composition steps

1. Bring the target video into the composition with `OffthreadVideo` or a suitable Remotion component.
2. Apply the revisions with `Sequence` layers according to the second ranges the user gave.
3. Do not change transitions, motion, or framing the user wants to keep.
4. Apply the `ANIMATION_QUALITY.md` smoothness regime to new motion.
5. Put a random background, per the `RANDOM_BACKGROUND.md` rule, in ranges whose background would otherwise be empty: source `Rasgele Arkaplan.mp4`, a different random offset per range, `muted`, vertical `cover` crop, blur. The background layer sits at the bottom.
6. Do not add text, captions, subtitles, or typewriter.
7. Do not add an opening logo.
8. Do not add a corner crystal or a corner logo.
9. In the final, use the following video as the outro exactly once:
   `%USERPROFILE%\Desktop\Veri Analizi\video-kurgu-output\Outro.mp4`
10. If the outro file is inaccessible, do not present the final render as complete; tell the user.
11. Create a `_revN` output without overwriting the original target.

## Cost and internet

- An internet connection may be used.
- Downloading free packages, fonts, or tools is possible.
- Get the user's approval before using a paid API or service.

## Delivery

- Output video path
- Preserved source properties
- Time ranges applied
- Ranges that received a random background and the source offsets used
- Time ranges skipped
- Missing materials
