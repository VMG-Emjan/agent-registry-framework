# Skill: PLAYTEST_VERIFY

## Purpose
Test the built game live, verify that the mandatory mechanics really work, and tick off the mechanics checklist.

## Serves Goals
- Working build (100% pass testing)
- Quality bar (100% mechanics completeness)

## Inputs
- BUILD_STUDIO output (the built game)
- The approved design's mechanics checklist
- Roblox_Studio MCP

## Process
1. **Start Play.** `start_stop_play` (Play/Run mode).
2. **Watch the console.** `get_console_output` — runtime errors must be 0. If there are any, go back to BUILD_STUDIO, fix, and test again.
3. **Verify the mechanics one by one** (checklist):
   - For each mandatory mechanic: does it really work? (e.g. does action → money increase, does a shop purchase apply the multiplier, does rebirth reset and grant a multiplier, does DataStore save/load hold)
   - If needed, simulate with `execute_luau` (trigger the player action, read the result)
   - Capture visual evidence with `screen_capture`
4. **Test the save/load cycle.** Set a value → simulate leaving → rejoin → is the value preserved?
5. **Run deterministic system tests.** RNG weight bounds, pity threshold, craft/upgrade atomicity, orbit angle/per-pair hit cadence, spawn boundary/cap/owner, damage-tint thresholds/reset, linear stage unlock, rebirth reset-persist table and schema migration tests.
6. **Run abuse tests.** Wrong type, NaN/∞, unknown ID, closed/fake slot, fake client contact/target/weapon position/damage, locked stage zone bypass, cooldown bypass, parallel/repeated requests and RemoteEvent spam must not change state and must not produce console errors.
7. **Run the multiplayer and capacity test.** With at least 2 clients: personal enemy spawn budget/owner isolation, concurrent orbit combat, different stage unlock/visibility states, craft/roll/rebirth and profile isolation. Another player's enemies must not be able to produce attacks/weapon damage/rewards/body-blocking. Also measure the MicroProfiler/Stats budget under the target MaxPlayers/NPC cap from the design spec. Solo Play does not satisfy this.
8. **Record the persistence level.** Separate the mock test from the real DataStore save/load test. If a separate test experience + Studio API access are not ready for the real DataStore test, mark the related acceptance item as `BLOCKED_EXTERNAL`; do not count it as passed.
9. **Test network conditions.** If possible, check combat, roll and transaction retries under latency/packet loss.
10. **Stop Play.** `start_stop_play`.
11. **Tick off the checklist.** Each item ✓ / ✗ / BLOCKED_EXTERNAL. If there is a critical ✗, NO delivery — go back to BUILD_STUDIO. If there is a BLOCKED_EXTERNAL, clearly give the user the required external step.
12. **Write the test report** → `agents/roblox-game-agent/outputs/`.
13. Hand off to SELF_IMPROVE.

## Minimum Fight RNG Test Matrix

| ID | Test | Pass criterion |
|---|---|---|
| T01 | Fresh profile → first roll → first fight | Initial state correct, no soft-lock |
| T02A | Continuous orbit and server contact damage | With no target, 1–4 weapons rotate evenly spaced; at maximum orbit speed + allowed running, per-segment substeps lose no hits; no corridor damage when a teleport/hitch exceeds the root budget; rebuilt on death/respawn; cooldown map clean; client contact/damage has no effect |
| T02B | Stage enemy spawn around the player | After bounded rejection sampling + floor raycast + overlap, the config ring/clearance/stage boundary is respected; owner+server caps are not exceeded, no spawn in a locked area; if there is no valid point the tick is skipped; NPC and cap state are cleaned up after owner death/stage-exit/disconnect |
| T02C | Enemy red tint based on HP percentage | Active config start/full/maxBlend values are monotonic and not hard-coded in the formula; the health bar remains; every original `BasePart.Color` value of a multi-part NPC is restored after pool/reuse |
| T02D | Linear dark stage → gold unlock | Insufficient gold and direct N+2 cause zero mutation; only N+1 opens, with a single atomic debit/cache; concurrent/repeated requests = single debit; per-player curtain and reconnect persistence correct; server zone bypass produces no rewards/spawns |
| T03 | Seeded RNG bounds + pity | Weights valid, pity triggers exactly at the threshold and is saved |
| T04 | Inventory/craft sufficient-insufficient-repeated request | Successful operation = full debit+grant; failed operation = zero mutation |
| T04B | Worst-case RNG giving only common materials | Baseline upgrade/craft and stage progression within the target time are possible with common XP + salvage/Forge Essence |
| T05 | Weapon XP/cap/orbit slot+loadout + skill prerequisite | Fresh/Stage 2/Stage 3/first rebirth slot grants correct, persistent and unique; only owned unique weapons in open slots; damage correct, effect does not stack on rejoin |
| T06 | Rebirth below/above cap + double request | Exactly matches the reset-persist table, bonus applied once |
| T07 | Save → leave → rejoin + shutdown | All fields preserved, no loss/dupe |
| T08 | 2 clients personal spawn/orbit/different stage state + concurrent operations | Owner/spawn cap/profiles/visibility do not mix; no cross-player weapon/enemy damage, body-block, reward or double reward; when a client leaves, its NPC/cooldown budget is cleaned up |
| T08B | Target MaxPlayers + server NPC cap load test | Cap not exceeded; AI/path ticks staggered; MicroProfiler/Stats do not exceed the design spec CPU/physics/network targets; cooldown/pool state does not grow over a long test |
| T09 | Invalid type/ID/NaN/∞, fake slot/contact/position, teleport delta, gate bypass, remote spam | Console error 0; state/rewards unchanged; no swept corridor damage; server stays up |
| T10 | Latency/packet loss/server hitch | Server hit cadence correct; separate root/dt discontinuity budget and per-segment bounded substeps safe; orbit visual realigns; no double operations, permanent UI lock or stage desync |

## Outputs
- `outputs/YYYY-MM-DD_roblox-game-agent_<oyun>_test.md` — checklist result + console status + screenshot references.
- Pass/fail decision.

## Quality Bar
- Console runtime errors 0.
- No ✗ in the mandatory mechanics list (all verified live — "the code exists" is not enough, it must "work").
- Critical abuse tests and tests with at least 2 clients passed.
- MicroProfiler/Stats evidence from the target MaxPlayers/NPC cap load test compared against the design spec performance budget.
- T02A–T02D screen/runtime evidence separately shows orbit continuity, spawn safety, tint thresholds and the player-specific stage lock.
- If save/load was not verified with a real DataStore, the mock result was not presented as real persistence evidence.

## Tools
- `start_stop_play`, `get_console_output`, `execute_luau`, `screen_capture`, `inspect_instance`

## Integration
- Comes from BUILD_STUDIO; goes back to it if there are errors. When it passes, it goes to SELF_IMPROVE.
