# ANIMATION_QUALITY — Smooth Animation Standard

## Default regime

Use smooth, controlled motion in new or revised animations.

| Parameter | Default |
|---|---|
| Entry duration | 0.8–1.0 seconds |
| Spring | `damping: 200`, sufficient `durationInFrames` |
| Motion | Fade + short distance |
| Scale | Small, controlled change |
| Stagger | 0.30 seconds |
| Stagger range | 0.25–0.40 seconds |
| Exit | No abrupt disappearance unless the user asks |

## Application

- Bring the main element in first, then the dependent elements at 0.30-second intervals.
- Use short motion and fade instead of a hard slide across the whole screen.
- Do not use bouncing or a bouncy spring; apply an exception only if the user explicitly asks for fun/bouncy motion.
- If the existing animation in the source video is to be kept, do not change the motion language outside the region the user asked for.
- Do not produce text animation; this agent does not render text.

## Remotion example

```tsx
const progress = spring({
  frame: frame - startFrame,
  fps,
  config: { damping: 200 },
  durationInFrames: Math.round(0.9 * fps),
});

const opacity = progress;
const translateY = interpolate(progress, [0, 1], [36, 0]);
const scale = interpolate(progress, [0, 1], [0.96, 1]);
```

## Check

- Is the entry shorter than 0.8 seconds?
- Are the elements arriving at the same time?
- Is the motion distance unnecessarily long?
- Is there sudden bouncing or a hard stop?
- Was an existing animation the user wanted to keep broken?
