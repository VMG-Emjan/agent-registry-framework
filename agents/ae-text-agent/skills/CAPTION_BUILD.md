# Skill: CAPTION_BUILD

## Purpose
Turn `captions.json` first into a preview a human can approve, then into an ExtendScript
that builds in AE in a single pass.

## Serves Goals
- Script must build in one pass (100%, absolute)
- No unapproved AE build (0, absolute)
- Text must stay readable

## Inputs
- Completed `captions.json` (output of WORD_SCRIPT + ZONE_MAP)
- Final video (for preview frames)
- Font `.ttf` path + PostScript name
- If selected, agent-local `presets/<preset-id>/preset.json`

## Process
1. **Verify the font:** `font_info.py <part>` → get the PostScript name, check the language's
   glyphs. `td.font` requires the PostScript name, not the menu name; if it is not installed or
   glyphs are missing, **stop and ask the human.**
2. If a preset is selected, run `TEXTURE_GLOW_LAYOUT` first. Compute the shared-baseline arrangement
   with real glyph bbox + outline; do not write manual per-word `x/y`.
3. **Generate the preview:** in a legacy job, `preview_captions.py`; in a texture/glow job, use a
   project-specific renderer that uses the same font, texture, outline and word timings to produce,
   preferably, a full-length 540x960 MP4 + contact sheet.
4. In a preset job, run `tools/validate_caption_layout.py --plan ... --preset ... --report ...`.
   If `collisionCount` or `zoneOverflowCount` is not zero, do not submit for approval.
5. **APPROVAL GATE — cannot be skipped.** Show the preview and layout report to the user.
   Placement, size, splitting, timing, texture and glow are approved here.
6. If a revision comes in, patch `captions.json`/the plan and go back to 2. Do not cover a recurring layout
   error with manual per-caption coordinates; fix the algorithm/preset ratios.
7. **Generate the script:** in a legacy job, `gen_captions.py captions.json build_captions.jsx`.
   Font size is measured with the real `.ttf` before AE and fitted to the zone; AE only applies the numbers.
   If the global generator lacks texture/glow support, generate a project-specific generator/JSX
   without silently modifying the global skill. One main precomp per caption, containing an alpha matte
   texture + editable text + black outline; the highlight comes from the `words` timings.
8. Give the user the build instructions: in AE, `File > Scripts > Run Script File...`
   **Do not run the build script yourself** — `AfterFX.exe -r build_captions.jsx` goes to the running
   instance and interferes with the user's unsaved state.
9. If the user **explicitly** points to the open AE as a timing reference, run only the
   `dump_caption_timing.jsx` file read-only with `AfterFX.com -r`.
   Write the human `inPoint/outPoint` values in `%TEMP%/ae-caption-timing.json` back into the spec as
   `chunkOverrides`; if the grouping changed, first match the `groups` order. Preserve single-caption
   line/font-size corrections with `lines`/`fontSize`.
   Re-preview, and generate the `.jsx` after approval.

## Outputs
- `yerlesim_onizleme.png` — approval contact sheet (before the build)
- In a preset job, `preview-*.mp4` + `layout-report.json` — evidence for approval and automatic QC
- `build_captions.jsx` — AE build script
- `captions.json` — source of revisions (the `.jsx` is not edited by hand)

## Quality Bar
- The preview was shown to the user **before the build**.
- In a preset job, the layout report showed `collisionCount: 0` and `zoneOverflowCount: 0`.
- The active word follows the `words[].start/end` timing; geometric scale is `1.0`, the slight
  sense of growth comes from the glow.
- The texture does not spill outside the text alpha matte and does not cover the black `10%` outline.
- No caption fell below `minFont` (if it would, it overflows the zone, but never goes off-screen).
- The generated script is idempotent: it deletes and rebuilds layers prefixed `TXT_`.
- `opacityFollowsLayer: true`: when a layer edge is trimmed, the opacity fade moves to the same edge
  via expression; the user does not drag opacity keyframes separately.
- If a human timing reference was taken, the raw `words` timings are preserved and the differences are
  written per caption into `chunkOverrides`. If a small overlap was measured, its upper bound is
  stated explicitly with `maxOverlapSeconds` for that job only.
- Every layer is in its own `try/catch`; at the end `built / targeted` is reported.
- Timings are relative to the video layer's `inPoint` (`sourceHint`), not to the comp.

## Tools
- `.claude/skills/ae-text-caption/scripts/font_info.py`
- `.claude/skills/ae-text-caption/scripts/preview_captions.py`
- `.claude/skills/ae-text-caption/scripts/gen_captions.py`
- `.claude/skills/ae-text-caption/scripts/dump_caption_timing.jsx` (only with explicit user permission, read-only)
- `tools/validate_caption_layout.py` (agent-local preset layout validation)
- `presets/unshaped-minecraft-v1/` (approved style and 34-caption regression fixture)

## Integration
Consumes the combined output of ZONE_MAP + WORD_SCRIPT and, if there is a preset, the TEXTURE_GLOW_LAYOUT
result. Hands off to DELIVER_QC.
If the user sets a new style rule (font, word count, size), the `captions.json`
defaults are updated and also apply to subsequent videos.

## ExtendScript pitfalls
The full list is in `.claude/skills/ae-text-caption/SKILL.md`. The critical ones:
- **Position is a spatial property** → `setTemporalEaseAtKey` requires a **1-element** array.
- **A single error kills the whole loop** → per-layer `try/catch`, `endUndoGroup` inside `finally`.
- **`td.font` requires the PostScript name**, the menu name fails silently → check that it was applied.
- **Turkish characters as `\u` escapes**, line breaks as `\r`.
- **`addText()` leaves the anchor on the baseline** → move it to the centre with `sourceRectAtTime`.
- **Fixed opacity keyframes do not follow the layer trim** → default
  `opacityFollowsLayer: true`; the fade should come from a live `inPoint/outPoint` expression.
- **Top anchors do not show words aligned on the same line** → all words should be placed on a shared
  typographic baseline using the real bbox including the outline.
