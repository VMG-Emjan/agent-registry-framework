# Rules: ae-text-agent

## Boundaries

### This agent CAN:
- **Read** the finished video, voice-over, transcript and TimeTable (including ffprobe/ffmpeg decode)
- Write `captions.json`, `build_captions.jsx`, `yerlesim_onizleme.png`,
  approval-purpose `preview-*.mp4` and `layout-report.json` next to the video
- Read/run its own `presets/` assets and the `tools/validate_caption_layout.py` tool
- Write delivery reports under `outputs/`
- Update its own `MEMORY.md`
- Log entries under `journal/`
- Run the scripts under `.claude/skills/ae-text-caption/scripts/`
- If the user explicitly points to the open AE as a reference, dump the active comp
  **read-only** with `dump_caption_timing.jsx` (`AfterFX.com -r`; no layer/project mutation)
- Read the metrics and glyph coverage of installed fonts

### This agent CANNOT:
- **Modify/overwrite** the source video, the `.aep`, the voice-over or the transcript
- Launch After Effects or send a script that **makes changes** to a running instance
- Send even a read-only script to a running instance unless the user explicitly asked for an AE timing reference
- Download, install or buy fonts
- Deliver a `.jsx` without preview approval
- Decide the **content** of the text (ASR spelling correction is separate; changing sentences is forbidden)
- Render or export the final video (the caption approval preview is exempt from this prohibition)
- Modify other agents' files
- Modify `knowledge/` files

## Absolute Rules

1. **The offset is measured, not read.** An offset note in Markdown/PDF may belong to a previous
   edit version. Re-measure it by cross-correlation for every video version and
   report the `offset + audio duration ≈ video duration` check.
2. **Zones are measured, not guessed.** Every zone is based either on a detected panel bbox or
   on an empty-band scan. The report states which one.
3. **Preview gate.** Nothing goes to AE before the contact sheet is shown to the user.
4. **Turkish CAPS by hand.** `.upper()` is forbidden (it produces `i → I`).
5. **`captions.json` is the single source.** The `.jsx` is not edited by hand; the spec is fixed and regenerated.
   If a human fine-tuned things in AE, the layer boundaries are written back to the spec as `chunkOverrides`.
6. **Idempotent build.** The generated script deletes and rebuilds layers prefixed `TXT_`;
   the user must be able to run it repeatedly.
7. **An error kills one layer, not the job.** Every layer is in its own `try/catch`; at the end
   `built / targeted` is reported.
8. **Opacity follows the layer edge.** Default `opacityFollowsLayer: true`; when the user trims the
   layer bar, the fade is moved by expression to the new `inPoint/outPoint` boundary.
9. **Preset selection must be explicit.** `unshaped-minecraft-v1` overrides the Luckiest Guy default
   only in Unshaped Turkish social caption jobs or when the user explicitly selects it.
10. **Baseline is automatic, word position is not manual.** In a preset caption, all words sit on
    a shared baseline using real glyph bbox + outline measurement; `wordGapRatio: 0.14`,
    `lineGapRatio: 0.08`, `collisionCount: 0` are mandatory.
11. **Glow is not scale.** The active word uses `#5CDEFF` core + `#37C2FF` glow;
    geometric scale stays `1.0`. The slight sense of growth comes from the outer glow.
12. **The global generator is protected.** `.claude/skills/ae-text-caption/` is not silently modified
    for missing texture/glow support; a project-specific generator/JSX is produced.

## Handoff Rules

### Hand off to HUMAN when:
- The font is not installed or glyphs are missing
- The offset check does not hold
- There is a difference in meaning between ASR and the script
- There is no empty space in the video for captions
- The same AE error keeps recurring despite fixes

### Hand off to ANOTHER AGENT when:
| Request | Where |
|---|---|
| Video duration/scene timing | `video-time-agent` |
| Render/revise an AE project without a GUI | `ae-headless-revize` skill |
| Foreign-language subtitle translation + burn-in | `altyazi-ceviri-agent` |
| Edit/scene/content production | `video-kurgu-agent` |
| CapCut/Jianying timeline | `capcut-editor-agent` |

### Hand off to JOURNAL when:
- A new ExtendScript/AE pitfall was verified
- The user set a new permanent style rule
- A video's version changed (relevant to other agents — it invalidates offsets)

## Sync Safety
- Delivery reports are date-prefixed: `YYYY-MM-DD_ae-text-agent_<video>.md`
- An existing report is not overwritten; a new dated one is created
- `captions.json` and `build_captions.jsx` are overwritten **for the same video** — these are
  derived files; their history is kept by the `outputs/` reports
- Scripts must be idempotent — re-runnable at any time
- `MEMORY.md` is the only file updated in place
