# Skill: TEXTURE_GLOW_LAYOUT

## Purpose

When producing Unshaped Turkish social media captions with a Minecraft texture, a black pixel outline and
a word-timed sky-blue glow, place the words on the same baseline without moving them by hand,
and reduce collisions to zero using real glyph bounds.

This skill is mandatory only when `presets/unshaped-minecraft-v1/preset.json` is selected.
In other jobs, unless the user picked a new style, the existing Luckiest Guy flow is kept.

## Approved Visual Contract

- Font: `Minecraft-TR.ttf` / PostScript `Minecraft-TR`.
- Fill: `texture-selected.png`, density B, 1:1 inside the letter alpha matte.
- Outline: black, `10%` relative to font size, behind the fill without covering it.
- Active word core: `#5CDEFF`, strength `0.72`.
- Active word glow: `#37C2FF`, opacity `0.48`, radius `18 px` at 1080 width.
- Attack/release: `2/2` frames.
- Geometric scale: `1.0`. The slight growth seen during the glow is only the optical glow;
  no separate scale keyframe is added.
- Caption fade: `2/2` frames and follows the live layer `inPoint/outPoint` boundary.

## Automatic Layout Algorithm

1. Measure the words on each line on the same typographic baseline. Do not align them individually
   with an `lt`/top-left anchor; diacritics above letters such as `İ`, `Ö`, `Ğ` do not change the baseline.
2. Measure the real glyph bbox of `Minecraft-TR.ttf` including the black outline.
3. Between adjacent word origins use the font's natural space advance +
   `fontSize * 0.14` extra spacing; report the real painted bbox gap.
4. Put `fontSize * 0.08` of spacing between the real painted bboxes of lines.
5. Centre each line by its own real width; then move the union bbox of all lines to
   the caption's `(x, y)` centre.
6. If the union bbox exceeds the zone width, scale down the whole caption with a single font size. Do not give
   a separate font size or separate Y value per word.
7. Produce a report with `tools/validate_caption_layout.py`. If `collisionCount != 0` or
   `zoneOverflowCount != 0`, do not produce the preview; fix the algorithm/spec.

An approved `(x, y)` zone-centre override that applies to the caption as a whole is valid. Writing manual
per-word `x/y` overrides and making each word a separately hand-positioned AE
layer is forbidden. The only exception is a user-approved `chunkOverrides` timing or zone
change applied to the caption as a whole.

## Texture and AE Layer Model

- Produce one transparent full-size precomp per caption.
- Inside the precomp, the editable `Minecraft-TR` text becomes the alpha matte; the selected texture
  sits 1:1 at the centre of the text; the black outline is visible on top.
- The active word colour/glow is derived from the `words[].start/end` timings. If separate word
  layers are needed, their positions are solely the output of the shared-baseline algorithm;
  they are not moved by hand.
- In the main comp, only the `TXT_XX_ZONE` precomp layer is visible per caption.
- The main layer's in/out, zone, font size, line breaks, pop behaviour and the user's timing
  corrections are preserved.
- The opacity expression uses the main precomp's live `inPoint/outPoint` value; when the layer
  edge is trimmed, texture, glow and fade update together in a single move.

If the global `.claude/skills/ae-text-caption/` generator does not support texture/glow, do not
silently modify it. Produce a project-specific generator/JSX from `captions.json` and state
this distinction in the delivery report.

## Preview Gate

1. Produce a full-length preview of at least 540x960, 30 FPS.
2. In the same round, produce `layout-report.json` and a contact sheet of problem scenes.
3. In particular check the captions that previously showed errors: `TXT_07`, `TXT_09`,
   `TXT_10`, `TXT_14`, `TXT_16`, `TXT_21`, `TXT_26`, `TXT_28`, `TXT_30`.
4. The final JSX is not delivered until the report shows `0` collisions and the user explicitly approves the preview.

## Approved Fixture

`presets/unshaped-minecraft-v1/` contains the following evidence:

- `approved-preview.mp4`: the full-length sky-blue preview approved by the user.
- `approved-contact-sheet.png` and `approved-preview-settings.json`: quick visual comparison
  and a machine-readable record of the preview parameters.
- `approved-problem-scenes-vs-reference.png`: problem scenes versus the position reference.
- `approved-layout-plan.json`: 34-caption regression input.
- `approved-layout-report.json`: real preview renderer report; 34 captions, 0 collisions.
- `validator-self-test-report.json`: the agent validator's fixture result.
- `approved-preview-renderer.py`: reference code that produced the approved preview; project paths
  are hard-coded, so it must not be run as a general tool on a new job without being copied and parameterised.

In the `ATEŞİ, ATEŞ,` comparison, the dot above `İ` can make the word look optically
larger; the font size and baseline of the two words are kept identical. The `K` glyph was
compared against the original Minecraft font and no outline/metric difference was found; no special
correction is applied.
