# Skill — PLACEMENT_QA

## Purpose

Do not settle for the standalone alpha animation looking good on its own; verify its scale, position, z-order and timing inside the real 1080×1920 edit.

## Procedure

1. If the overlay and parent video FPS differ, do not map frame numbers directly; use `seconds = frame / fps` or rational time.
2. In the `PlacementPreview` composition, apply the real/representative background, target x/y/scale and start time from the props file.
3. Do not bake the parent scene transition into the overlay's alpha master. If spin/blur/fade belongs to the edit layer, define it separately in the placement manifest.
4. Produce 1080×1920 stills/contact sheets at the start, full form, emphasis and parent exit moments.
5. Check safe area, collision with characters/titles, z-order, readable size and overflow out of frame with human eyes.

## Measured examples

- `element_halka` (element ring): 1:1, x=0, y=-60; starts at 10.000 s in the parent video. No exit inside the asset; spin/blur is in the parent edit.
- `baloncuk` (bubble): 1:1, x=136, y=532; starts at 25.000 s in the parent video. No fade inside the asset; the scene fade is in the parent edit.

## Acceptance gate

- Standalone and parent transition responsibilities are separated.
- Mapping between different FPS values has been verified via seconds.
- Placement stills are in the QA report.
- "Placement done" is not said before the user has seen the real framing.
