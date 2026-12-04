# Skill: ZONE_MAP

## Purpose
Determine where the text goes **by measuring the video**: find the panels the edit
already left empty, and scan for the emptiest horizontal band in the remaining scenes.

## Serves Goals
- Placement must be measured (unmeasured zones 0, absolute)
- Text must stay readable

## Inputs
- Final video
- Speech windows from WORD_SCRIPT (which interval will have text)
- The user's placement preference ("karakterin üstüne" (above the character), "boş çerçevelere" (in the empty frames), "alta" (at the bottom))

## Process
1. **Panel detection:** `find_zones.py boxes FINAL.mp4`
   Returns flat dark rectangles with bbox + **visible frame range**.
   - A result labelled `FULL-FRAME` is an intro/outro card, not a caption home.
   - If a panel is **very short (≲2s)** it cannot be a caption home — note it and move on.
2. **Empty-band scan:** separately for each speech window,
   `find_zones.py bands FINAL.mp4 T0 T1 [height]`
   It uses the **worst-case** edge energy across the window; this prevents text ending up under
   an icon that appears mid-shot.
3. Compare the results:
   - If different windows give **different** bands → one zone per scene.
   - If they all give the **same** band → **a single zone**. Text that does not move around is better
     for readability; do not move it around just because we can define zones.
4. Match the user's preference to the measurement. "Karakterin üstüne" (above the character) = the band that stays
   above the character's head and below the overlay panels at the top — the scan already returns this
   as the emptiest band.
5. Write the zone table: each zone has a centre `(x, y)` + maximum box `(w, h)`,
   plus `zoneAt` stating the time range in which it is valid.
6. If writing inside a panel, keep the box narrower than the panel (margin), centred on the panel's centre.
7. In the texture/glow preset, do not make per-word position corrections after the zone is chosen.
   `TEXTURE_GLOW_LAYOUT` automatically places the whole caption union bbox at the zone centre.

## Outputs
- The `zones` and `zoneAt` blocks in `captions.json`
- To the report: which measurement each zone came from (panel bbox or band scan) + numbers

## Quality Bar
- Every zone is based on a measurement; no "by eye" justification.
- If a panel is used, the caption's end does not exceed the panel's visible window
  (enforced by the generator — otherwise the text is left hanging in the air as the panel disappears).
- Text does not stick to the edge of the screen, and the `hardWidth` ceiling is not exceeded.
- If the same band appears in every window, a single zone was used (no unnecessary jumps).
- In a preset job, the validator showed `zoneOverflowCount: 0`.

## Tools
- `.claude/skills/ae-text-caption/scripts/find_zones.py` (`boxes` / `bands`)

## Integration
Completes `captions.json` together with WORD_SCRIPT. Its output determines CAPTION_BUILD's font-size
fit — a narrow zone means a small font size, so the zone box is not kept narrower than
necessary.

## Evidence
| video | measurement | result |
|---|---|---|
| `1-FİNAL5.mp4` | 2 panels: `y1376-1812` (16.67-24.07s), `y64-680` (24.50-30.50s) | overlapped almost exactly with the speech lines — the editor expected text there; 5 zones |
| `2-FİNAL-2.mp4` | in **all** 7 windows the emptiest band was `y1128-1384` | single zone (`y1240`); the detected panel was visible for only 1.4s, discarded |
