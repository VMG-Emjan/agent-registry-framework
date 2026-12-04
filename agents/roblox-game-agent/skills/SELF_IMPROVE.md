# Skill: SELF_IMPROVE

## Purpose
Draw lessons from every game cycle and write them to MEMORY — the "self-improvement" mechanism. The next game gets better with these lessons.

## Serves Goals
- Self-improvement (≥1 lesson per cycle)

## Inputs
- PLAYTEST_VERIFY test report
- Errors / fixes encountered during the build (console history)
- Current `MEMORY.md`

## Process
1. **What held up?** Working mechanic/code pattern → "What Works". Concrete evidence (in which game, how).
2. **What blew up?** Error that came up during the build + root cause + fix → "What Doesn't Work". (e.g. DataStore throttling, RemoteEvent server/client mix-ups, leaderstats parent timing.)
3. **Recurring pattern?** If the same error/fix was seen in 2+ games, move it from "Patterns Noticed" to "What Works/Doesn't".
4. **Bar update?** If there is a new mandatory mechanic found in the analysis → write the `reference/GENRE_CHECKLISTS.md` update proposal to the journal (change the file directly yourself, since it is an agent-local reference).
5. **Process improvement?** How the cycle itself can become faster/more robust → "Process Improvements".
6. **Update MEMORY.md** + write a cycle summary to the journal.

## Outputs
- Updated `MEMORY.md` (≥1 new verified lesson).
- Journal entry (cycle summary, tags: performance/decision).
- `reference/GENRE_CHECKLISTS.md` update if needed.

## Quality Bar
- A lesson must be concrete and actionable (not "be careful", but like "create the leaderstats folder inside PlayerAdded, not outside it").
- Do not write a one-off observation to "What Works" — first "Patterns Noticed", promote with 2+ pieces of evidence.

## Tools
- None (writing). MEMORY + journal updates.

## Integration
- The last step of the cycle. The lessons it writes are read by the next ANALYZE_GENRE and BUILD_STUDIO → closed learning loop.
