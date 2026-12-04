# Skill — MOTION_QUALITY

## Purpose

Turn the animation from a mechanical keyframe sequence into a readable, controlled motion system consistent with the reference.

## Principles

- Every motion should have a single purpose and a readable start/settle moment.
- Talk in event frames, not speed: first visible, peak, overshoot, settle, hold and exit.
- `spring()` or easing parameters come from named motion tokens; random constants are not scattered inside components.
- Icon/element entrances are staggered according to visual hierarchy. If the reference shows simultaneous entrance, stagger is not forced in.
- The transform origin is tied to the real source of motion; a thought bubble grows from its tail, a ring from its center.
- For pixel-art assets, `imageRendering: pixelated`, whole-pixel placement and integer sizes are preserved.
- `Math.random()`/`Date.now()` are not used. If needed, a deterministic PRNG with the seed from the task manifest is used.
- Blur, glow and shadow are kept limited enough not to produce a halo on the alpha edge; checked on black and white backgrounds.
- At 60 FPS, unintended 1–2 frame jitter, sub-pixel shimmer and last-frame jumps are not accepted.

## Motion token output

In every composition, at least the following fields are present in the manifest:

- `enterStartFrame`
- `firstVisibleFrame`
- `settleFrame`
- `exitStartFrame` or `null`
- `spring`/`easing` parameters
- `staggerFrames`
- `transformOrigin`
- seam test, if there is a loop

## Check

Render the key frames, review the consecutive-frame difference and the alpha bbox movement. Even if the numeric gate passes, human review is required for readability/aesthetics.
