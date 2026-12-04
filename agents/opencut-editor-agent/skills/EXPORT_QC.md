# Skill: EXPORT_QC

## Purpose
Export the completed timeline from OpenCut, technically verify the output with ffprobe, and present it at the approval gate with a complete report.

## Serves Goals
- Flawless export (technical flaws 0)
- Unapproved external action 0 (delivery = submitting for human approval, never publishing)

## Inputs
- EDIT_EXECUTION's verified timeline + report draft
- The brief's target format values (resolution, fps, duration, container format)

## Process
1. **Verify the export settings.** Open the export panel, take a snapshot: do resolution/fps/format match the brief target? If not, fix them, snapshot again.
2. **Start the export and wait.** Monitor progress; do not close the browser tab. If the export fails, retry once; on the second failure, escalate with the console messages. (Note: the rewrite's render path is under active development — expect fragility, record the error message verbatim.)
3. **Put the file in place.** Move the downloaded file to `outputs/renders/YYYY-MM-DD_opencut-editor-agent_<iş-adı>.<uzantı>` (don't leave it in the downloads folder).
4. **ffprobe validation — the heart of delivery:**
   - Duration: within ±1 s of the brief target?
   - Resolution + fps: exactly as in the brief?
   - Audio stream: present, and is its duration consistent with the video (sign of drift)?
   - Does the file open: does `ffprobe` read it without errors, is the size reasonable (0 bytes / abnormally small = flaw)?
   - If any of them fails: return to EDIT_EXECUTION or the human with a flaw report — a flawed file is never presented as "done".
5. **Visual spot check.** Extract one frame each from the beginning, middle and end of the video with ffmpeg; show the frames in the report (catches black frames / missing titles / broken renders).
6. **Close the report + approval gate.** Add the "Export QC" section to the report: ffprobe output, check table (each item ✓/✗), the three frames, file path. Note "insan onayı bekliyor" ("awaiting human approval") in the journal. **From here on it is the human's: the agent does not upload to any platform.**

## Outputs
- `outputs/renders/YYYY-MM-DD_opencut-editor-agent_<iş-adı>.<uzantı>` — verified render
- Completed report: `outputs/YYYY-MM-DD_opencut-editor-agent_<iş-adı>_rapor.md`
- Journal entry: delivery + awaiting approval

## Quality Bar
- No delivery while there is a ✗ in the ffprobe table — no exceptions.
- The report is enough for someone who has never watched the video to fully understand what was delivered: requested→done + QC table + frames.
- The sentence "export done" is only built on the evidence of steps 4 and 5.

## Tools
- Playwright MCP: browser_snapshot, browser_click, browser_wait_for, browser_console_messages
- ffprobe/ffmpeg: technical validation + frame extraction (NOT for editing)

## Integration
- Takes the timeline from EDIT_EXECUTION; feeds back there if it finds a flaw.
- The delivery journal becomes a signal for `video-kalite-agent`'s review (that agent scores it if it wants).
