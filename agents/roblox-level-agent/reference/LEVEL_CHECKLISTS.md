# Level Layout Checklists — Spatial Quality Bar

Quality criterion = **spatial checklist**. A delivery is not accepted unless all of its genre's MANDATORY spatial elements are in place (✓). "Bonus" elements raise quality but are not required.

This file is fed by ANALYZE_LAYOUT: if a new mandatory spatial element observed in popular games is found during analysis, it is added here (with a journal proposal).

The golden rule of spatial design: **when the player spawns, they must understand what to do within 3 seconds; as they progress, the "next goal" must always be visible; no area may be without an exit (dead-end).**

---

## TYCOON / SIMULATOR / RNG (pilot — calibrated to Steroid Simulator RNG)

Reference loop: **spawn → first action (lift) → earnings → roll → equip → stronger → new zone unlocks → repeat**. The space must tell this loop physically: progression = moving forward through space.

### Mandatory (all must be ✓)
- [ ] **Clear spawn point** — SpawnLocation; the first action (lift platform) is in view as soon as the player spawns. Back to the wall, facing the goal.
- [ ] **Spawn → first-action path** — unobstructed, no single-direction ambiguity; a new player walks to the lift without thinking. (funnel: start wide, narrow toward the goal)
- [ ] **Central action zone (Gym / lift)** — the heart of the world; the most visible, most accessible place. Everything else is positioned relative to it.
- [ ] **Roll zone** — roll stations are visible from the action zone and a short walk away (when the player has saved up money, "I should go there" must be obvious).
- [ ] **Rank-gated progression (gate chain)** — physical areas that unlock as strength/rank increases. Each gate: (a) a visible barrier, (b) a "X Strength/Rank required" label on it, (c) a visible reward/better zone behind it (motivation). The gate-opening **code is handed off to game-agent**; the level agent only builds the barrier + label + zone placement.
- [ ] **Progression axis (readable direction)** — zones are not random; they are laid out in order of increasing power (straight line / spiral / rising floors). The player must feel "forward = stronger".
- [ ] **Plate gallery / showcase** — the area where the 21-tier plate library is displayed (a visual goal as they collect/find rare ones). Physically shows the RNG game's showcase.
- [ ] **Apex display** — a showy podium/monument, visible from afar, for the rarest (Car/Truck/Mountain tiers 19-21) (aspirational goal; "I want to reach that").
- [ ] **Leaderboard position** — a visible, frequently passed wall/pillar for the global ranking board (social competition).
- [ ] **Return / circulation** — every zone has a path back to the action zone; nobody gets stuck (dead-ends 0). If far, a teleport pad.
- [ ] **Scale & collision health** — walkways ≥8 studs wide, ceiling ≥15 studs (camera does not get stuck), gate/wall CanCollide correct, no holes to fall into the void.

### Bonus (raises quality)
- [ ] Camera-sightline moments — the apex display is visible from afar from spawn (aspiration hook)
- [ ] Zone-based visual theme (color/light) — the environment "rises" as you progress (plain start → grand apex)
- [ ] Central plaza / social hub — an idle area where players gather
- [ ] Shortcut / teleport network — high-rank players move around quickly
- [ ] Codes/shop/daily NPC/stand positions (code belongs to game-agent; location belongs to this agent)
- [ ] Decorative landmarks (visual waypoints for orientation)

### Anti-pattern (don't)
- At spawn the player cannot see what to do (no direction) → retention killer
- Dead-end zone (you entered, no way back to the action) → getting stuck
- What is behind the gate is not visible (reward unclear) → progression motivation dies
- Narrow/low corridor (camera clips into the wall) → ≥8 stud path / ≥15 stud ceiling
- Zones placed randomly rather than in order of power → "where do I go" gets lost
- Apex reward hidden/looks unreachable → no aspiration
- Moving the working lift/roll/spawn and breaking remote/code references → **only add space, do not break what already works**

### Measurement reference (Steroid Sim current world)
- Floor: 120×120 studs. Lift platform: 16×16 (+neon edge). Roll station: beside the platform at x=∓14, z=−30. Plate row: laid out along the x-axis, z=60. Player ~5 studs tall, walkspeed 16 → crosses 120 studs in ~7.5 s. Plan new zones at this scale (a zone ~40-60 studs wide is comfortable).

---

## POPULAR GAME TEARDOWNS (genre-matching — world patterns)

> Teardown = NOT a closed-source decompile; inferred from observable world layout + dev blogs/wikis/gameplay video tours. ANALYZE_LAYOUT updates these.

### Weight Lifting Simulator (CLOSEST match — same lift→strength→zone loop)
- **Ring layout:** spawn/lift area in the center, **strength-gated concentric areas** around it — each new ring requires more strength, better lift objects + a grander theme.
- Gate = physical barrier + a clear "X Strength" label on it; what is behind it is visible (the next reward on display).
- **Sell point** close to the center, frequently passed. Egg/pet zone in a separate area (in this game = equivalent of the roll zone).
- **Lesson:** progression = a physical journey from the center outward. "Forward = stronger" is spatially obvious.

### Muscle Legends
- **Floor/theme jumps:** plain starting gym → upper zones in space/on golden islands. The visual theme rises dramatically as you progress (aspiration).
- **Arena/PvP area separate** — a social + power-showing space, isolated from the main grind but visible.
- Leaderboard pillars central in the spawn hub.
- **Lesson:** theme escalation = retention; upper zones visually feel like a "reward".

### Pet Simulator (RNG/egg mechanic match)
- **Egg (roll) zones are power-gated and theme-clustered** — each world is a theme, with increasingly expensive eggs. RNG showcase = egg walls + rare-pet display.
- **Teleport hub** — fast travel between worlds (the solution for a big map).
- Rare/exclusive pets on a visible podium (aspiration).
- **Lesson:** in an RNG game **the showcase must be physical** — display the rare drop so the player says "I want that". → In Steroid Sim: apex plate podium + gallery.

### General takeaway (genre pattern)
1. **Center = first action** (lift/gym), everything relative to it.
2. **Progression = spatial** — gated zones in the direction of increasing power (ring or line).
3. **RNG showcase is physical** — rare reward on display = aspiration engine.
4. **Theme escalation** — plain start, grand upper zones.
5. **The hub is social** — leaderboard + sell/roll + gathering, central and frequently passed.
6. **Circulation is fluid** — teleport/wide paths, no dead-ends.

---

## Other genres (not calibrated yet — to be added)

### OBBY / PARKOUR
Mandatory skeleton: checkpoint chain (visible, sequential) · difficulty curve (easy→hard spatially) · kill-brick + clear respawn · win zone (grand, visible from afar) · side-path/shortcut balance.

### PvP / ARENA
Mandatory skeleton: symmetric spawn balance · cover/sightline balance (no one-sided advantage) · readable lanes + choke points · safe respawn zone · map-center draw point (resource/objective).
