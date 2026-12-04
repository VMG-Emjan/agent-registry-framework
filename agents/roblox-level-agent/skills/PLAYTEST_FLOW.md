# Skill: PLAYTEST_FLOW

## Purpose
Verify the built area in terms of **flow** — spawn→first-action path, gate access, circulation, dead-end scan, scale/collision health. Does not test mechanics/code (that is game-agent's PLAYTEST_VERIFY); this skill tests the space.

## Serves Goals
- Flow correctness (100% of deliveries passing the flow test)

## Inputs
- The built area (Workspace/Level/<Zon>)
- Approved design.md (expected flow narrative — check reference)
- Mandatory spatial element list

## Process
1. Enter Play with `start_stop_play` (or walk around with the Studio camera).
2. **Spawn test:** when the player spawns, is the first action (lift) in view? Is there any direction ambiguity? Can spawn→lift be walked with `character_navigation`/camera (no obstacles)?
3. **Gate/zone access test:** is every gate visible, is its label readable, is the reward/zone behind it visible? (Since the opening code is with game-agent, what is tested here is not "does the code open it" but "is the placement correct, does the player understand what to do".)
4. **Dead-end scan:** enter every zone — is there a path back to the action zone? Is there anywhere you get stuck/with no exit?
5. **Scale/collision health:** are paths ≥8 studs wide, ceiling ≥15 studs (the camera does not clip into walls), no holes to fall into the void, gate/wall CanCollide correct.
6. Fill in the **mandatory element ✓/✗ table** — is each item physically in place and reachable. If any ✗ → go back to BUILD_LAYOUT, fix, test again.
7. Capture a few angles with `screen_capture` (spawn view, apex sightline, gate) — add to the report. (If screen_capture times out: ask the user for visual verification — a known trap in the asset manifest.)
8. `get_console_output` — are there errors caused by the placement.

## Outputs
- `outputs/YYYY-MM-DD_roblox-level-agent_<bolge>_flowtest.md`: flow-test table (spawn/gate/dead-end/scale), mandatory element ✓/✗, screenshots, issues found + fixes.
- If any ✗, a signal back to BUILD; if all ✓, a delivery signal to SELF_IMPROVE.

## Quality Bar
- Dead-ends 0 (every zone's exit verified).
- Spawn→first action unobstructed with a clear direction.
- Every gate visible + labeled + what follows it visible.
- Scale/collision healthy (path/ceiling/holes checked).
- All ✓ in the mandatory element table (no delivery with ✗).

## Tools
- Roblox_Studio MCP: `start_stop_play`, `character_navigation`, `screen_capture`, `inspect_instance`, `get_console_output`

## Integration
- Comes from BUILD_LAYOUT; if ✗, goes back to it (loop); if ✓, goes to SELF_IMPROVE.
