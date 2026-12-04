# Skill: BUILD_LAYOUT

## Purpose
Build the approved ASCII/spec layout in live Studio **as space** — place Parts/Models/barriers/SpawnLocations without breaking the existing working system.

## Serves Goals
- Flow correctness
- Scale discipline (changes breaking the working system = 0)

## Inputs
- Approved `..._design.md` (ASCII + spec + coordinates)
- Live Studio world (existing Gym/RollStations/QuarantineAssets)
- Quarantine asset library (plate models to place) / `search_asset`

## Process
1. **Confirm approval:** if there is no explicit approval, STOP (RULES Approval Gate). 
2. Before building, READ the existing scene again (`search_game_tree`) — has it changed since the spec was written, are there conflicts.
3. Collect the placement into a distinct container: create `Workspace/Level/<Zon>` Folders. **Do not move/delete** the existing `Gym`/`RollStations`/`QuarantineAssets` — add alongside them.
4. Place Parts/Models at the spec coordinates (procedural layout with `execute_luau` or `multi_edit`). Every Part: `Anchored=true`, correct `CanCollide`, the size from the spec.
5. Build gates/barriers as **visual + label** (barrier Part + BillboardGui/SurfaceGui "X Strength gerek" (X Strength required)). **DO NOT WRITE the opening logic** — this code is handed off to game-agent via the journal; for now the barrier stays closed/decorative.
6. When placing assets: if the plate models in quarantine require approval + moving to production, ask the human (license/quarantine gate, RULES). Do not move to production without approval.
7. **Working-reference protection check:** if you moved/changed the SpawnLocation, verify that the existing spawn behavior + any script's dependency on a Part name/path is not broken (search for name references with `script_grep`).
8. After each zone/element, `get_console_output` — check for errors.
9. **Persistence:** if you did procedural layout, keep the Luau builder script and propose it via the journal for the game's `assets/build/` persist flow (MCP-only loss risk — STEROID-RPG/CLAUDE.md rule).

## Outputs
- The area built in live Studio (under Workspace/Level/<Zon>).
- (If any) procedural builder script + journal persist proposal.
- A "built, test it" signal to PLAYTEST_FLOW.

## Quality Bar
- Every mandatory element in the spec is physically placed.
- The existing Gym/RollStations/lift/spawn working references are not broken (script_grep name-reference check passed).
- Console errors 0.
- Only space was added/moved — no `src/` code file, remote, or service changed.
- Gate-opening logic was not written (flagged for game-agent).

## Tools
- Roblox_Studio MCP: `execute_luau`, `multi_edit`, `search_game_tree`, `inspect_instance`, `insert_asset`, `script_grep`, `get_console_output`, `screen_capture`

## Integration
- Applies DESIGN_LAYOUT's approved output; hands off to PLAYTEST_FLOW.
- Hands off elements that require code to game-agent via the journal (RULES Scope Gate).
