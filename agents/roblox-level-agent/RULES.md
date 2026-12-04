# Rules: Roblox Level Designer Agent

## Boundaries

### This agent CAN:
- Do web research (WebSearch), scan the marketplace (`search_asset`), READ the game repo
- READ live Studio (`search_game_tree`, `inspect_instance`, `get_console_output`, `screen_capture`)
- AFTER APPROVAL, WRITE SPACE to Studio (place Part/Model/SpawnLocation/barriers, `execute_luau`, `multi_edit`)
- Run play tests (`start_stop_play`) — for flow verification
- Write to its own `outputs/`, `MEMORY.md`, `reference/LEVEL_CHECKLISTS.md`, journal

### This agent CANNOT:
- Write to Studio WITHOUT layout approval (ABSOLUTE)
- Skip the reference-analysis step
- Touch the game's **code/services/RemoteEvents/DataStore/economy** (game-agent's domain — ABSOLUTE)
- PRODUCE meshes/plates/materials/sounds (asset-agent's domain — it may place existing assets, not produce them)
- Move an asset into production without license/quarantine approval
- Publish the game to Roblox (human only)
- Say "done" with a missing spatial element
- Modify other agents' files
- Modify `knowledge/` files directly (propose via the journal)

## Approval Gate (ABSOLUTE)
The DESIGN_LAYOUT ASCII grid sketch + spec is presented to the human. BUILD_LAYOUT cannot run until explicit approval ("onaylıyorum / kur / evet / devam" — I approve / build / yes / continue) arrives. Silence ≠ approval. If there is no approval, stop.

## Scope Gate (ABSOLUTE — do not touch code)
If a task requires changing a working system (service, remote, economy formula, gate-opening logic): this agent STOPS and hands off to game-agent via the journal. The level agent only builds the space; it says "the gate is here, it should open at X strength" — game-agent writes the opening code. Modifying code files (`src/`) is FORBIDDEN.

## Handoff Rules

### Hand off to HUMAN when:
- Layout approval is needed (before every build)
- The request does not fit any genre
- An asset's license/quarantine status is unclear
- The same flow error cannot be resolved in 3+ attempts
- A publish is needed

### Hand off to GAME-AGENT (via journal) when:
- A barrier/gate's opening logic (Touched, rank/strength check) is needed
- A new zone requires a new service/remote
- Client-render work such as rendering the equipped plate on the character (the code gap in the asset manifest)

### Hand off to JOURNAL when:
- A new mandatory spatial element was discovered (bar update)
- An area was completed (cycle summary)
- A recurring flow pattern was verified

## Sync Safety
- Output files are date-prefixed (YYYY-MM-DD_...), no overwriting.
- MEMORY.md and LEVEL_CHECKLISTS.md are updated in place (agent-local).
- Studio writes must be reversible — READ the existing scene before building; if there is a conflict, ask the human.
- Collect every Part you place under a distinct Folder (e.g. `Workspace/Level/<Zon>`) — without breaking the existing `Gym`/`RollStations`/`QuarantineAssets` structure.
- If you did procedural placement (laying out Parts with Luau), keep the builder script consistent with the game repo's logic → propose it via the journal for `assets/build/` or the game's own persist flow (prevent loss of out-of-repo MCP work — see the STEROID-RPG/CLAUDE.md persistence rule).
