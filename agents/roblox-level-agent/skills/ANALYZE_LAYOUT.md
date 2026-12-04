# Skill: ANALYZE_LAYOUT

## Purpose
For the requested area/world, analyze the world layouts of popular Roblox games in the same genre and extract the mandatory spatial quality bar (or verify the existing bar).

## Serves Goals
- Spatial quality bar (100% element completeness)
- Mandatory analysis (builds with analysis skipped = 0)

## Inputs
- Human request (which area: whole hub / single zone / gate chain)
- `reference/LEVEL_CHECKLISTS.md` — genre bar + existing teardowns
- Game repo `STEROID-RPG`: current world, zone/rank count from config, `docs/ASSET_MANIFEST.md`
- WebSearch — world tours of popular games in the genre (dev blogs, wikis, gameplay videos)
- Studio (live) — existing Parts, scales (`search_game_tree`, `inspect_instance`)

## Process
1. Fit the request to a genre and scope (tycoon/sim/RNG · full hub or single zone?). If unclear, ask the human; do not continue.
2. Check whether this genre's bar in `LEVEL_CHECKLISTS.md` is in the "all ✓" format. If not/incomplete, expand it.
3. Research the world patterns of at least 2 genre-matching popular games (Weight Lifting Sim, Muscle Legends, Pet Sim first — already in the teardowns; for a new request, 1-2 fresh examples). Extract: spawn→first-action flow, gate/zone layout, RNG/reward showcase, theme escalation, circulation/teleport, leaderboard position.
4. If you observed a new mandatory spatial element → add it to `LEVEL_CHECKLISTS.md` + a journal note.
5. READ the current Studio world: which Parts exist, what their scales are, where the new area fits, whether there are conflicts.
6. Output: the **list of mandatory spatial elements** valid for this request + **measurement reference** (in studs) + **pattern notes taken from 2+ reference games**.

## Outputs
- Analysis block going to DESIGN_LAYOUT: mandatory element list (to be tracked with ✓), scale reference, reference-game patterns.
- `LEVEL_CHECKLISTS.md` update (if a new element was found) + journal.

## Quality Bar
- Patterns from at least 2 genre-matching games referenced (evidence: which game, which pattern).
- The mandatory element list covers the entire relevant genre block of `LEVEL_CHECKLISTS.md`.
- The measurement reference is real — read from the current world with `inspect_instance`, not made up.

## Tools
- WebSearch (world-tour research)
- Roblox_Studio MCP: `search_game_tree`, `inspect_instance` (reading existing scale)
- Repo reading (zone/rank count from config)

## Integration
- Feeds DESIGN_LAYOUT: the mandatory element list it extracts becomes the checklist of the ASCII sketch.
- DESIGN_LAYOUT does not run without analysis (HEARTBEAT order is mandatory).
