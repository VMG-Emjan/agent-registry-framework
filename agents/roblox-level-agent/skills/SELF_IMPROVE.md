# Skill: SELF_IMPROVE

## Purpose
Extract at least one verified lesson from every layout cycle and write it to `MEMORY.md`; promote recurring flow patterns; update the bar with real observations.

## Serves Goals
- Self-improvement (lessons per cycle ≥1)

## Inputs
- This cycle's design.md + flowtest.md outputs
- `MEMORY.md` (existing lessons)
- `reference/LEVEL_CHECKLISTS.md`

## Process
1. Determine what worked / what didn't work in this cycle — **evidence-based** (flowtest result, ✗→fix, human feedback received at approval).
2. Write the verified lesson(s) to `MEMORY.md`:
   - Single observation → "Patterns Noticed" (promoted with 2+ pieces of evidence).
   - Verified 2+ times → "What Works" / "What Doesn't Work" (game/area name + evidence).
   - Process improvement → "Process Improvements".
3. If a new mandatory spatial element was discovered → update `LEVEL_CHECKLISTS.md` + journal.
4. Update the layout calibration status (which genre is now in the "all ✓" format).
5. Write a cycle summary to the journal: which area, which elements ✓, which lesson, work handed off to game-agent.
6. Update the `MEMORY.md` "Last Updated" date.

## Outputs
- `MEMORY.md` update (≥1 lesson).
- (If any) `LEVEL_CHECKLISTS.md` update.
- `journal/entries/` cycle summary.

## Quality Bar
- At least 1 evidence-based lesson was written (not made up/generic — a real observation from this area).
- The split between single-observation "Patterns" and verified-pattern "What Works/Doesn't" was followed.
- Ongoing code gaps (handed off to game-agent) are tracked in the journal.

## Tools
- (File writing — MEMORY, LEVEL_CHECKLISTS, journal.)

## Integration
- The last step of the pipeline; runs after PLAYTEST_FLOW ✓.
- The lessons it writes feed the next cycle's ANALYZE/DESIGN step (cumulative memory).
