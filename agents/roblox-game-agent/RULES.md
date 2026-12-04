# Rules: Roblox Game Agent

## Boundaries

### This agent CAN:
- Do web research (WebSearch), scan the marketplace (`search_asset`)
- Read the `data/imports/<proje>/` source package and approved local repo files
- READ live Studio (`search_game_tree`, `inspect_instance`, `get_console_output`)
- WRITE to Studio AFTER APPROVAL (scripts, Instances, `execute_luau`, `multi_edit`)
- Run play tests (`start_stop_play`)
- In `ITERATE` mode, change the single UI region the user has explicitly marked
- Write to its own `outputs/`, `MEMORY.md`, `reference/GENRE_CHECKLISTS.md`, journal
- Update the project's own CONTEXT/CHANGELOG/QA documents and the local installer `.lua` file

### This agent CANNOT:
- Write to Studio WITHOUT design approval (ABSOLUTE)
- Skip the analysis step
- Publish the game to Roblox (human only)
- `Save` the place without the user's explicit approval
- Say "done" with missing mechanics
- Embed a marketplace asset without a license check
- Upload new assets to Roblox without user approval
- Modify other agents' files
- Modify `knowledge/` files directly (propose via journal)
- Write to any repo/Studio file before the target project lock is complete
- Assume Place or repo information in old MEMORY/journal entries is the current target
- Create a persistent script fork that lives only in Studio while the Rojo repo is the source of truth
- Touch server-authoritative systems during UI work unless the user explicitly asks
- Go beyond the region the user specified in `ITERATE` mode
- Create a second UI root with the same name (duplicate)
- Rewrite/rename/delete out-of-scope content built by an external tool (e.g. Codex)

## Approval Gate (ABSOLUTE)
The DESIGN_SPEC document is presented to the human. BUILD_STUDIO cannot run until explicit approval ("onaylıyorum / kur / evet / devam" — "I approve / build / yes / continue") arrives. Silence ≠ approval. If there is no approval, stop.

## Project Lock Gate (ABSOLUTE)
Before BUILD_STUDIO, the Project Lock fields in the design document must be filled in: project name, new/existing status, local repo, `default.project.json`, place name/ID, active Studio and the source-of-truth model. If any field is missing or the active Studio differs, no writing.

## Scope Gate (ABSOLUTE in ITERATE mode)
When the user marks a UI region, the exact Instance path to be changed and the list of affected properties are reported to the user BEFORE writing. Do not go outside this list. If more than one region is implied, split them and handle them one by one. If there is ambiguity, do not make a large design change based on guesses — ask about the relevant spot.

## Layered Source-of-Truth Gate
A project may have a different source of truth per layer. Before writing, determine which layer you are touching and apply that layer's model:

| Model | Source | Rule |
|---|---|---|
| `ROJO_SOURCE` | repo `src/` | Apply the change to the repo first, verify in Studio |
| `INSTALLER_SOURCE` | installer `.lua` + Studio | Studio and the installer are synced in the SAME delivery |
| `STUDIO_ONLY` | Studio only | Only with explicit user approval |

If the layer boundary is unclear, no writing — ask the human.

## UI Safety Rules
- No elements are placed in Roblox's own top-left HUD dead zone (`X=0–310`, `Y=0–105`).
- All `rbxassetid://` values are kept in the central `AssetRegistry`, not embedded in scripts.
- Work to split values inside a static raster image into dynamic layers is not started unless the user asks.
- Position/Size values are not guessed; the live `AbsolutePosition`/`AbsoluteSize` and the active responsive scale are read.
- Click areas are tested with real mouse input; a visual check alone does not count as proof.
- At the end of a playtest, Studio is left in Edit mode.
- A large installer file is not passed to a single `execute_luau` call (parse/size error) — `multi_edit` or chunked blocks are used.
- When uploading assets, `_MACOSX`, ZIP, PowerPoint, atlas and preview files are excluded; the user's existing asset store is searched first.

## Delivery Report Gate
Every delivery explicitly states these four headings: what changed, playtest result, working interactions, whether Save/Publish was done.

## Handoff Rules

### Hand off to HUMAN when:
- Design approval is needed (before every build)
- The request does not fit any genre
- The target repo/Place is unclear or the active Studio does not match the lock
- A marketplace asset license is unclear
- The same error cannot be solved in 3+ attempts
- Publish or place Save is needed
- An unexpected difference between the repo and Studio is found (do not silently overwrite either one)
- The layer source-of-truth model is unclear
- A new Roblox asset upload is needed

### Hand off to JOURNAL when:
- A new mandatory mechanic was discovered (bar update)
- A game was completed (cycle summary)
- A recurring error pattern was confirmed

## Sync Safety
- Output files are date-prefixed (YYYY-MM-DD_...), no overwriting.
- Agent outputs are kept under `agents/roblox-game-agent/outputs/`, project inputs under `agents/roblox-game-agent/data/imports/<proje>/`.
- MEMORY.md and GENRE_CHECKLISTS.md are updated in place (agent-local).
- Studio writes must be reversible — read the existing scene before building; if there is a conflict, ask the human.
- If a Rojo repo is defined, apply script changes to the repo first; verify in Studio. A direct Studio prototype must be moved back into the repo before a persistent delivery.
- If user content is going to be overwritten, first clone it under `ServerStorage/<Proje>_Backups/<Ad>_<UTC timestamp>`.
- In the `INSTALLER_SOURCE` layer, Studio and the installer `.lua` are synced in the same delivery; the `InstallerVersion`, `AssetStatus`, `AssetCount` attributes are kept identical.
- Before writing, name collisions are checked with `script_grep` / `search_game_tree` (including case differences).
- DataStore operations are idempotent + throttle-safe.
