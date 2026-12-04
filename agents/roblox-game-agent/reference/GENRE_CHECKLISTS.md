# Genre Mechanic Checklists — Quality Bar

Quality measure = **mechanics checklist**. A delivery is not accepted unless all MANDATORY mechanics of its genre are built (✓). "Bonus" mechanics raise the score but are not required.

This file is fed by ANALYZE_GENRE: if a new mandatory mechanic observed in popular games is found during analysis, it is added here (via a journal proposal).

---

## SIMULATOR (pilot — calibrated)

Reference loop: **action → money → upgrade → faster money → rebirth → permanent multiplier**.

### Mandatory (all must be ✓)
- [ ] **leaderstats** — per-player money/counter value (Players.PlayerAdded → leaderstats folder)
- [ ] **Core action → gain** — click/collect/hit → money increase (server-authoritative, RemoteEvent)
- [ ] **Visual/audio feedback** — number popup + sound + particles on action (without it the game feels "dead")
- [ ] **Shop / upgrade** — spend money → multiplier/speed increase (at least 1 purchasable upgrade line)
- [ ] **Rebirth / prestige** — reset progress → permanent multiplier (long-term goal)
- [ ] **DataStore persistence** — saving money + upgrades + rebirth (PlayerRemoving + BindToClose)
- [ ] **Leaderboard** — global (OrderedDataStore) or at least an in-server ranking
- [ ] **Progression gate / zone** — areas or tools that unlock as money/power grows (sense of progression)

### Bonus (raises quality)
- [ ] Pet/companion system (multiplier source)
- [ ] Daily reward / login streak
- [ ] Gamepass / dev product hook (monetization skeleton — NO sales, structure only)
- [ ] Codes system (promo code → reward)
- [ ] Trail/effect cosmetics

### Anti-pattern (do not do)
- Client-side money calculation (open to exploits) → server-authoritative is mandatory
- Clicking without feedback (retention killer)
- Writing the DataStore on every click (throttle limit) → write periodically + on exit

---

## COMBAT RNG SIMULATOR / FIGHT RNG (calibrated)

Reference loop: **material roll → defeat stage enemies that spawn around the player using continuously orbiting weapons → earn XP/gold/crystal → craft/upgrade weapons/orbit loadout + unlock passive nodes → unlock the next dark stage in linear order with gold → level cap → rebirth → repeat with a permanent bonus**.

### Design decisions (locked at approval)
- Default gold sink: stage unlocks + selected upgrade costs.
- Default crystal sink: passive skill tree.
- Default material sink: weapon craft + weapon XP/upgrade.
- Material is not a hard gate: every material carries an XP/salvage value; progression recipes have a guaranteed/Forge Essence alternative.
- Combat identity: equipped weapons orbit continuously and deal automatic contact damage; there is no manual attack remote.
- Stage identity: areas progress `N → N+1` along a single axis; only the next dark stage is unlocked with gold.
- Enemy feedback: as the percentage of HP lost increases, the model gradually turns red according to config thresholds; the health bar remains separately.
- XP: player level and rebirth requirement.
- The rebirth reset/persist table must be explicit. Starting proposal: level/XP, gold and stage reset; rebirth, crystal, materials, weapons and passive nodes persist. Do not finalize without human approval.

### Mandatory (all must be ✓)

#### Start and core loop
- [ ] **Fresh profile safety** — Stage 1, starter weapon/fist and access to the first roll; no soft-lock.
- [ ] **Dual loop connection** — combat rewards concretely feed roll/craft, and craft/upgrade concretely feeds combat/stage progression.
- [ ] **UI feedback** — clear feedback for hit, kill, reward, rarity, craft, upgrade, node, stage and rebirth.

#### Combat and monsters
- [ ] **Continuous multi-orbit** — 1–4 open/equipped slots working on a live character even with no target, equal angular spacing on the circle, config-based radius/angular speed, death/respawn cleanup and smooth interpolation on the client.
- [ ] **Server-authoritative orbit combat** — the server samples weapon position/contact using its own time, the player root, the saved loadout and enemy state; the client does not send `Touched`, target, weapon position or damage.
- [ ] **Swept contact test** — the segment/capsule between the previous and current weapon position is tested against the enemy hit volume; movement between ticks cannot skip a small target, and candidates are limited to the owner+stage list.
- [ ] **Discontinuity + substep separation** — finite root/stage sanity and a separate `dt + approvedWalkSpeed tabanlı root movement` (dt + approvedWalkSpeed-based root movement) budget reset teleport/respawn/hitch; a valid normal weapon sweep is bounded-substepped by per-segment length and is not accidentally cancelled by a total sweep threshold.
- [ ] **Per-pair hit cadence** — the same weapon-enemy pair does not hit again before the config cooldown elapses; FPS/latency cannot turn a single contact into multiple damage.
- [ ] **Cooldown lifecycle** — the hit cache is bounded by `LifeId + weaponInstanceId/slot`; there is death/despawn/pool/unequip/player death/leave/stage-exit cleanup and a TTL sweep.
- [ ] **Safe spawn around the player** — bounded rejection sampling + floor raycast + overlap + final ring/clearance check within the stage region; if there is no valid point the tick is skipped, no boundary clamping is used.
- [ ] **Spawn scale budget** — besides the player cap, a server-wide NPC cap, target MaxPlayers, pooling/staggered AI and a MicroProfiler/Stats acceptance budget at max players are defined.
- [ ] **Personal owner isolation** — every enemy has an owner/stage/life ID; NPC assemblies are server-owned; weapon and enemy attacks affect only the owner; other players cannot experience damage/rewards/body-blocking; death, stage exit and disconnect perform cleanup.
- [ ] **Percentage-based red tint** — the `1 - Health/MaxHealth` ratio is mapped monotonically to validated config start/full/maxBlend thresholds; the formula does not hard-code a fixed percentage, the health bar is kept, and every `BasePart.Color` is reset in a pooled multi-part model.
- [ ] **Stage monster config** — HP, damage, respawn, XP/gold/crystal and drop parameters for each stage are in config.
- [ ] **Single death/single reward** — the same NPC death does not produce a second reward via a repeated or parallel request.
- [ ] **Multiplayer ownership rule** — in the MVP personal spawn model only the owner gets damage/rewards; if shared NPCs are added later, kill credit is designed separately.

#### Material roll, luck and pity
- [ ] **Material catalog** — fixed ID, rarity, base weight, material XP, usage area and visual reference.
- [ ] **No empty rolls** — every material is useful in terms of weapon XP, craft or salvage.
- [ ] **Material freedom** — stage/rebirth and main progression are not tied to a single material ID/rarity.
- [ ] **Fallback conversion** — excess/unwanted material can be converted into Forge Essence at a fixed config ratio.
- [ ] **No new locks** — Forge Essence is not a separate mandatory grind; recipes accept a mix of material or Essence and there is no Essence-only gate.
- [ ] **Guaranteed power floor** — the successful first gold stage unlock transaction grants a single guaranteed material/Essence cache; the cache is not an unlock requirement and a repeated request does not produce a second reward.
- [ ] **Server RNG** — the server finalizes the result; the client only shows animation/feedback.
- [ ] **Luck formula** — stage, rebirth and node bonuses are calculated on the server; weights are normalized, results are bounded.
- [ ] **Roll cooldown** — enforced by the server; speed nodes do not go below the approved minimum cooldown.
- [ ] **Pity** — soft/hard thresholds, reset rarity and counter scope are explicit; pity state is saved.
- [ ] **MVP ethical boundary** — random rolls for Robux are not in MVP scope; if added, a separate product/legal review is required.

#### Inventory, craft and weapons
- [ ] **Material inventory** — stacks are server-owned; unknown IDs, negative/NaN/∞, overflow and insufficient amounts are rejected.
- [ ] **Craft recipe config** — recipe ID, inputs, output and unlock condition are in config.
- [ ] **Progression recipe alternative** — in mandatory recipes, missing material can be completed via Forge Essence or a guaranteed common route.
- [ ] **Atomic craft** — debit + grant in a single transaction; a repeated request does not produce a dupe.
- [ ] **Weapon progression** — baseDamage, level, XP, cap and multiplier formula defined; material XP is consumed once.
- [ ] **Orbit loadout validation** — only owned unique weapon instances are equipped in open slots; the same weapon cannot be put in two slots and damage is derived from server weapon data.
- [ ] **Slot progression** — Fresh 1, first Stage 2 unlock 2, first Stage 3 unlock 3, first rebirth 4 slots; the grant is persistent/capped/idempotent and material-free.

#### Skill tree and UI
- [ ] **Five tabs** — Resources, Swords/Weapons, Rolls, Craft and Player contain real nodes; no placeholders remain.
- [ ] **Node contract** — fixed ID, prerequisite, rank cap, currency/cost and effect in config.
- [ ] **Server purchase** — prerequisite, rank and balance are validated on the server.
- [ ] **Idempotent effect** — effects are recalculated from saved ranks; they do not stack after rejoin/rebirth.
- [ ] **Requested UI behaviors** — left tab switching, hover tooltips, gold and rebirth visibility work.

#### Stage, economy and rebirth
- [ ] **Linear stage progression** — Stage 1 is open; stage modules are on a single axis and only `HighestUnlockedStage + 1` is unlocked, with a single atomic gold payment.
- [ ] **Player-specific dark gate** — the next locked area shows a local black/dark curtain, stage label and gold cost; global `Lighting` is not used.
- [ ] **Server gate bypass protection** — the local curtain/collision is not security; the server rejects zone access, returns a locked player to the last open safe point and grants no spawns/rewards.
- [ ] **Server stage state** — enemies, rewards and rarity bonuses come from the server profile, not from client claims.
- [ ] **Rebirth gate** — the level cap is validated on the server; spam/double-click yields a single rebirth.
- [ ] **Reset/persist table** — reset/persist behavior for every profile field is written in a testable form.
- [ ] **Monotonic multiplier** — XP/gold/luck bonuses are configurable, upper-bound controlled and never decrease.
- [ ] **Source/sink balance** — each currency has at least one source and one sink; there are 10/30/60-minute progression targets.

#### Persistence and security
- [ ] **Versioned profile** — level/XP, gold, crystal, rebirth, stage, pity, materials, weapons, `EquippedWeaponIds`, open orbit slots and skill ranks are saved with a schema version.
- [ ] **Migration + load safety** — old data is migrated; if load fails, old data is not overwritten with an empty profile.
- [ ] **Session/transaction safety** — double-join, disconnect, shutdown and repeated requests do not duplicate items/money.
- [ ] **Remote boundary** — every remote validates type, value, context, ownership, distance, cooldown and rate-limit.

### Minimum test gate
- [ ] Fresh profile and the first core loop
- [ ] Continuous orbit even with no target, swept server contact cadence, rebuild on death/respawn and rejection of fake client contact/damage
- [ ] Rejection-sampled safe spawn ring, owner/server cap, server-owned NPCs, collision isolation and lifecycle cleanup
- [ ] Damage-percentage red tint thresholds + base color pool/reset
- [ ] Linear dark stage, atomic gold unlock and server bypass protection
- [ ] RNG bounds + pity threshold + persistence
- [ ] Inventory/craft atomicity
- [ ] Worst-case RNG: baseline craft/upgrade and stage progression within the target time with only common materials
- [ ] Weapon upgrade/orbit loadout + skill prerequisite/idempotency
- [ ] Rebirth reset/persist + double request
- [ ] Save/load + shutdown (mock and real DataStore results separate)
- [ ] At least 2-client personal spawn/orbit combat/owner/profile isolation
- [ ] Invalid type/ID/NaN/∞/remote spam abuse test
- [ ] Latency/packet loss test if possible

### Bonus
- [ ] Global leaderboard
- [ ] Daily reward/login streak
- [ ] Codes system
- [ ] Quest/achievement
- [ ] Cosmetic trail/aura

### Anti-pattern (do not do)
- Trusting the client to state damage, rarity, cost, reward or currency delta.
- Producing orbit damage via client `Touched`, client-reported weapon position or a per-frame remote.
- Tying a teleport/respawn/hitch discontinuity to the previous position and producing a huge swept damage corridor.
- Spawning an enemy right inside the player, outside the open stage boundary, behind a locked gate, or without caps.
- Leaving a personal NPC network-owned by the client, letting it attack/collide with another player, or dealing enemy attack damage via `Touched`.
- Changing global `Lighting` for player-specific stage state, or counting local collision alone as security.
- Losing the model's base color while applying damage tint and reusing a pooled enemy while still red.
- Running the pity/luck formula with a hidden formula separate from the UI text.
- Tying stage/rebirth or a mandatory progression weapon to a single random rare material drop.
- Turning common material into a junk drop that is never useful later.
- Granting first and debiting afterwards in craft/upgrade, or not handling repeated requests idempotently.
- Saving an empty profile and overwriting old data when data load fails.
- Counting a Solo Play result as evidence of multiplayer or real persistence.

---

## Other genres (not yet calibrated — to be added)

### OBBY
Mandatory skeleton: checkpoints (SpawnLocation chain) · kill-brick + respawn · timer/stage counter · leaderboard (stage) · win zone.

### TYCOON
Mandatory skeleton: dropper → conveyor → collector → money · purchasable section buttons · money leaderstats · DataStore (owned sections) · claim/ownership system.

### TOWER / ROUND-BASED
Mandatory skeleton: round state machine (lobby→wave→result) · enemy spawn + AI (pathfinding) · difficulty curve · player HP/death · round reward.

> Before a genre is built, expand this section into the "Mandatory (all ✓)" format. ANALYZE_GENRE does this.
