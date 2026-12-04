# Skill: DESIGN_SPEC

## Purpose
Turn the analysis + human request into a concrete game design document to be submitted for approval. **The approval gate is here.**

## Serves Goals
- Approval discipline (unapproved Studio writes = 0)
- Quality bar

## Inputs
- ANALYZE_GENRE output (mandatory mechanics list + core loop)
- PROJECT_INTAKE output (source inventory, Project Lock, contradictions and open decisions)
- Human request (special requests, theme, name)
- `MEMORY.md` (past design lessons)

## Process
1. **Source Brief + Project Lock.** Write the sources, the confirmed/assumption/open-decision split and the target repo/Place at the top of the document. If the lock is incomplete, mark it `PLAN_ONLY`.
2. **Product promise and player.** Define the target player, the one-sentence game promise, how it differs from the references, and the MVP success signals.
3. **Core loop definition.** The player's first 30 seconds + first session + return hook. In hybrid games, show the main and side loops separately. For Fight RNG, do not assume an attack button: make multi-weapon orbit, spawn pressure around the player and positioning the main combat loop.
4. **System list.** Each mandatory mechanic → behavior, edge cases, owning service, client/server boundary and acceptance criterion. For Fight RNG, separate at least the responsibilities of `OrbitCombatService`, `EnemySpawnService`, `CombatService`, `StageService`, `OrbitVisualController`, `EnemyFeedbackController` and `StageVisibilityController`. `OrbitCombatService` only produces the `workspace:GetServerTimeNow()` snapshot/swept candidates/hit cadence; `CombatService` turns a validated hit into damage/death/a single reward. The same damage or reward decision cannot be owned by two services at once. Enemy attacks are likewise applied only to the owner by server decision; there is no `Touched`.
5. **Economy, combat tuning and RNG model.** Define currency sources/sinks, the stage difficulty curve, XP/gold/crystal, drop tables, rarity weights, pity, craft cost, the upgrade curve and rebirth formulas with sample values. Separate formulas from tuning values. Prove that main progression is not locked behind a single random material ID/rarity, with any-material XP, salvage/Forge Essence, a single guaranteed cache in the first gold stage unlock transaction, and a worst-case RNG test. The cache is not an unlock requirement. For Fight RNG, additionally give orbit radius/angular speed/server tick/per-pair hit cooldown/slot cap; a separate max dt + approvedWalkSpeed-based root discontinuity budget; per-segment sweep length + max bounded substeps; spawn min-max radius/player clearance/player+server cap/interval/rejection budget; target MaxPlayers; damage tint start/full/maxBlend; linear stage geometry and gold unlock configs as formulas + tables.
6. **Data model.** leaderstats fields, inventory/weapon/material records, `EquippedWeaponIds` and persistent/capped/idempotent `UnlockedOrbitSlots`, DataStore schema, schema version, migration and session-lock strategy. Fight RNG v0.1 slot milestones must be written explicitly as Fresh/first Stage 2 unlock/first Stage 3 unlock/first rebirth. Orbit angle, weapon world position and the active enemy list must remain runtime state; they must not be written to the profile.
7. **Security model.** RemoteEvent contracts, server-authoritative checks, cooldown/rate-limit, distance/ownership validation and an idempotent transaction approach. For Fight RNG orbit combat, do not design `RequestAttack`, client `Touched`, client-reported damage/target/weapon position or a per-frame combat remote; the server must generate contact in its own combat tick. NPC `SetNetworkOwner(nil)`, finite root/stage/movement sanity, discontinuity reset, owner-only enemy attacks and collision group isolation must be written. The local stage curtain must not count as the only security layer; the server must block zone bypass.
8. **Folder/script plan.** Rojo `src/` mapping or an approved Studio-only layout; ServerScriptService / ReplicatedStorage / StarterGui boundaries.
9. **MVP phases.** Split the vertical slice, content expansion, polish and release preparation into separate milestones; write dependencies, outputs and exit criteria for each phase.
10. **Asset and level handoff.** Write asset/animation/SFX requests for roblox-asset-agent, and the world/space brief for roblox-level-agent adapted to Fight RNG, as transferable packages. Hand over orbit weapon pivot/hit volume, enemy base-color/tint compatibility, single-axis stage modules and the player-specific dark gate layer with explicit acceptance criteria.
11. **Mechanics + test matrix.** Map the `GENRE_CHECKLISTS.md` mandatory items to their design counterpart and test evidence. For Fight RNG, separate tests: continuous/evenly spaced orbit + bounded swept server cadence/lifecycle, rejection-sampled spawn + owner/server cap/network/collision cleanup, percentage-based per-part tint/reset, linear dark gate + atomic gold + server bypass, and target MaxPlayers/MicroProfiler budget.
12. **Scope boundary.** Explicitly write the IN, LATER and OUT areas for the MVP.
13. **Write the document** → `agents/roblox-game-agent/outputs/`.
14. **APPROVAL GATE:** present the document to the human. BUILD_STUDIO cannot run until explicit approval ("onaylıyorum / kur / evet" — "I approve / build / yes") arrives. If there is no approval, stop.

## Outputs
- `outputs/YYYY-MM-DD_roblox-game-agent_<oyun>_design.md` — full analysis + design document.
- Approval request (to the human).

## Quality Bar
- For every mandatory mechanic, how it is fulfilled is written explicitly in the document.
- The data model and script plan are clear enough for BUILD_STUDIO to implement without additional decisions.
- Formulas, tuning tables, security checks and acceptance tests must be traceable to one another.
- If the Project Lock is incomplete, the document must be explicitly `PLAN_ONLY`.
- The scope boundary leaves no ambiguity.

## Tools
- None (planning). Output is markdown.

## Integration
- Fed by PROJECT_INTAKE and ANALYZE_GENRE. Moves on to BUILD_STUDIO once the Project Lock is complete and approval is received. This skill is the agent's ABSOLUTE approval gate — it cannot be skipped.
