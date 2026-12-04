# Skill: BUILD_STUDIO

## Purpose
Implement the approved design document in live Roblox Studio — write scripts, build Instances, connect systems.

## Serves Goals
- Working build (delivery that passes testing)

## Precondition (HARD GATE)
Does NOT RUN until DESIGN_SPEC approval and the Project Lock are complete. If there is no approval, any target field is missing, or the active Studio does not match the lock, stop and go back to the human.

## Inputs
- Approved `..._design.md` (data model + script plan + mechanics list)
- Project Lock (repo, `default.project.json`, place name/ID, active Studio, source-of-truth model)
- Roblox_Studio MCP (active Studio)

## Process
1. **Verify the Project Lock.** Do the local repo and `default.project.json` really exist; check whether the new project has been mixed up with an old repo/Place.
2. **Verify the active Studio.** `list_roblox_studios` → is the correct Place active? If it differs, do not write automatically; notify the user and have them select the correct session.
3. **Read the existing scene.** `search_game_tree` — check for conflicts/existing structure. If the clean-project expectation is not met, stop.
4. **Apply the source-of-truth model.** If `ROJO_SOURCE`, write persistent script/module changes to the local repo and sync Studio; `STUDIO_ONLY` may be used only if explicitly approved.
5. **Build the skeleton.** According to the design's script plan:
   - Folder/Instance structure with `execute_luau` (ReplicatedStorage RemoteEvents, ServerScriptService folders)
   - Server + client scripts via `multi_edit` / script writing
6. **Connect the systems in dependency order per genre.** For Fight RNG:
   `config/schema → profile/remotes/security → roll/pity/inventory → craft/weapon/orbit loadout → linear stage boundaries + personal dark gate → personal enemy spawn → server orbit combat + health/tint/rewards → skill tree → rebirth → UI/feedback → persistence`.
   - The combat server tick must produce weapon orbit positions using `workspace:GetServerTimeNow()`; it must run a swept segment/capsule contact test between the previous and current positions; the client must not send `Touched`, target, damage or per-frame weapon positions.
   - The orbit must run continuously on a live character even with no target; death cleanup and rebuilding from the loadout after respawn must be explicit.
   - The open slot range, weapon ownership and a single instance being in only one slot must be validated on the server.
   - The client must only interpolate orbit models; visual parts must be `CanCollide/CanTouch/CanQuery=false`, and the client must realign when it drifts from server damage.
   - A large teleport/hitch must not create a swept corridor: first validate `dt` and the `approvedWalkSpeed × dt × tolerance + slack` root budget; an overrun/respawn discontinuity must reset and that interval must be damage-free. A valid normal weapon sweep must be bounded-substepped with a separate per-segment length as `ceil(length/segment)`; a single total sweep limit must not cancel out normal running + maximum orbit speed.
   - The spawn point must pass bounded rejection sampling within the stage region + floor raycast + overlap + final ring/clearance validation; no boundary clamping. If the owner active cap and the server-wide cap are full, the tick must be skipped. Every NPC must carry `OwnerUserId`, `StageId`, `LifeId`; death/stage-exit/disconnect cleanup is mandatory.
   - NPC assembly network ownership must be taken by the server (`SetNetworkOwner(nil)`); personal character root data must not produce economy damage before passing a finite CFrame/stage/movement sanity check.
   - Weapon and enemy attacks must affect only the owner and be resolved on the server with distance/cooldown; enemy attacks must not use `Touched`. Collision groups must prevent other players from pushing/body-blocking someone's personal NPCs and prevent unnecessary NPC-NPC collisions.
   - Target MaxPlayers, player/server NPC caps, pooling, disabling unnecessary Humanoid states and a staggered AI/path budget must be implemented in config + code; MicroProfiler/Stats measurement points must be left for PLAYTEST.
   - Per-weapon/enemy cooldown records must be keyed by `LifeId`; they must be deleted on death/despawn/unequip/player death/leave/stage-exit and there must be a bounded TTL sweep.
   - Every `BasePart.Color` in the enemy model must be stored separately; a red tint of `1 - Health/MaxHealth` and per-part restoration during pool/reset must be built. `DamageRatio` must be updated as a server-owned attribute/state only when HP changes; no remote is sent per combat tick.
   - Stage modules must be on a single axis; a local dark curtain/non-global visibility must be applied together with server-side zone bypass protection.
7. **`get_console_output` after every system** — if there is an error, fix it immediately; do not move on to the next system.
8. **Verify source sync.** Persistent scripts in Studio must have a repo counterpart; close live-only differences before delivery.
9. When finished, hand off to PLAYTEST_VERIFY.

## Outputs
- Game systems built in live Studio.
- Build note (which script went where, which Instance was added) — goes into the test report.

## Quality Bar
- Server-authoritative (money/progression is not computed on the client).
- Combat, spawn ownership, stage access, roll/pity, inventory and transaction results are server-authoritative; all remotes must validate type/value/context/rate-limit.
- No manual attack/per-frame position remote for orbit combat; damage cadence verified in a server test.
- The dark appearance of a locked stage is player-specific; global `Lighting` is not used for progression state, and a local bypass does not produce rewards/spawns on the server.
- Console is clean after each script is added (no red errors).
- Every mandatory mechanic in the design document has a corresponding code/Instance.
- DataStore writes are throttle-safe (not on every action).
- Persistent Studio/repo drift is 0 in the Rojo source model.

## Tools
- `execute_luau` — build Instances, quick logic
- `multi_edit` / `script_read` — write/read scripts
- `inspect_instance` — verify properties
- `get_console_output` — catch errors
- `search_asset` / `insert_asset` — required ready-made models (if approved)

## Integration
- Runs after the PROJECT_INTAKE Project Lock and DESIGN_SPEC approval are complete. Its output goes to PLAYTEST_VERIFY.
