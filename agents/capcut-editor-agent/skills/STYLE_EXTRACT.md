# Skill: STYLE_EXTRACT

## Purpose
Extract the measurable editing rhythm from the user's finished (hand-edited) videos — so they don't have to describe their preferences.

## Serves Goals
- User score ≥4
- Unrequested changes 0 (if the template defaults are accurate, fewer corrections are needed)

## Inputs
- Finished MP4s the user dropped into the `final-sablonlar/` folder
- The existing `outputs/style_report.json` (if any, for comparison)

## Process

1. **Collect the references.** The mp4/mov/mkv/webm files in `final-sablonlar/`.

2. **Measure.**
   ```powershell
   & '<venv>\Scripts\roughcut-agent.exe' learn-style `
       --folder 'agents\capcut-editor-agent\final-sablonlar' `
       -o 'agents\capcut-editor-agent\outputs\style_report.json'
   ```

3. **Read the result.** What is measured:
   | Measure | What it tells |
   |---|---|
   | Median shot length | Typical cut interval |
   | Cuts per minute | Editing tempo |
   | Fast shot ratio (<1s) | Shock-cut frequency |
   | Long shot ratio (>6s) | Breathing room |
   | Opening shot length | Tempo of the first 5 seconds |

4. **If few shots were found, lower the threshold.** If the report notes "N plan bulundu — eşik düşürülmeli" ("N shots found — threshold should be lowered"), run again with `--threshold 0.2`. In edits with soft transitions, scene detection misses cuts.

5. **Don't make up what cannot be measured.** Zoom ratio, framing shifts and transition types cannot be reliably extracted from a finished frame. The report lists them under `not_measured` — leave them there. This information comes only from the user's description or from the `REVISION_APPLY` history.

6. **Deliver the report.** Show the markdown summary to the user. The measurement is not a "template", it is an **observation** — it becomes the default only if the user approves.

7. **If approved, write it to the defaults.** If the user says "evet böyle kurgula" ("yes, edit like this"), the measurements are written to `MEMORY.md` and, if needed, to a custom style profile.

## Outputs
- `outputs/style_report.json` — raw measurement
- `outputs/YYYY-MM-DD_capcut-editor-agent_style_report.md` — readable summary
- `MEMORY.md` update after approval

## Quality Bar
- Every measurement must come from a command that was actually run — no estimated numbers are written
- The `not_measured` list must be visible in the report
- A warning must be given for a reference with fewer than 3 shots found
- "This is your style" is not said from a single reference; patterns are discussed only with at least 3 videos

## Tools
`roughcut-agent learn-style` — ffmpeg scene detection (`select=gt(scene,eşik)`) + statistics.

## Integration
Its output feeds the defaults of `REVISION_APPLY`. It runs again when a new video is added to the `final-sablonlar/` folder. It never modifies/deletes the user's files.
