# Skill: EDIT_EXECUTION

## Purpose
Apply the edit instructions in the brief exactly on the OpenCut timeline — cutting, ordering, transitions, titles, audio — and record every step in a verified way.

## Serves Goals
- Brief fulfilment (the edit itself)
- Few revisions (if the instruction→application mapping is exact, no revisions arise)

## Inputs
- Brief + OPENCUT_SETUP's media inventory (real ffprobe values)
- Ready OpenCut project (media imported)
- MEMORY.md: proven timeline interaction patterns, known UI pitfalls
- In revision mode: the previous report + the human's revision notes

## Process
1. **Draw up the edit plan.** Turn the brief line by line into operations: each instruction → (clip, timeline position, operation, parameter). The plan is written as a table — this table is the skeleton of the report's "requested → done". Do not add any creative decision not in the brief; if there is a gap, escalate, don't fill it.
2. **Do the timing with ffprobe values.** Cut points are calculated from the source durations; the target total duration is planned within ±1 s of the brief target. If it doesn't fit, escalate before starting the edit.
3. **Build the timeline in order.** For each operation the loop is: snapshot → operation → verify with snapshot → mark ✓ in the plan.
   - Drag clips from the media panel to the timeline (slowly, one by one).
   - Cut/split: bring the playhead to the calculated time (with time input if possible, not by dragging — more precise), apply split, delete the part to be dropped.
   - Ordering/transitions/text layers/audio level: in the brief's order; text content is copied from the brief, never rewritten.
   - Save the project every 3-5 operations.
4. **Preview verification.** When the edit is finished, play it from the start in the player; capture the critical points (cut transitions, title entry moments) with `browser_take_screenshot`. Read the timeline's total duration, compare it with the plan.
5. **Revision mode (patch).** When a revision comes in, ONLY the requested change is applied; don't touch untouched clips, don't rebuild the edit from scratch. Add a "changed rows" table to the report with the `_rev2` suffix.
6. **Handoff.** If the plan table is entirely ✓, write the report's "Kurgu Uygulaması" (Edit Application) section, and note "timeline tamam, EXPORT_QC hazır" ("timeline done, EXPORT_QC ready") in the journal.

## Outputs
- Completed, saved OpenCut timeline
- Report section "Kurgu Uygulaması" (Edit Application): requested→done table + screenshots of critical moments + timeline total duration
- Journal entry

## Quality Bar
- Every row in the plan carries ✓ or an escalation note — no silently skipped instruction.
- An unverified (no snapshot) operation does not count as "done".
- The text in text layers is character-for-character identical to the brief.
- If the timeline duration deviates more than ±1 s from the target, no handoff is made.

## Tools
- Playwright MCP: browser_snapshot, browser_click, browser_drag, browser_type, browser_press_key, browser_take_screenshot, browser_evaluate (read-only state queries only)
- ffprobe: source timing calculations

## Integration
- Takes the ready project from OPENCUT_SETUP; hands the verified timeline over to EXPORT_QC.
- Recurring UI pitfalls → journal; a pattern verified twice → MEMORY.md.
