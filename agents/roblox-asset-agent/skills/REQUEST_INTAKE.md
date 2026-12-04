# Skill: REQUEST_INTAKE

## Purpose
Turn a raw asset request into a producible brief — until type, style, size, platform, poly/texture budget, collision and license are clear.

## Serves Goals
- Request fulfillment

## Inputs
- Request from the human or roblox-game-agent (prompt / journal missing-asset signal)
- `MEMORY.md` — which budget/route worked for similar past requests
- Target game's style/theme (reference game/link if any)

## Process
1. **Determine the asset type:** mesh / material-texture / prop-structure set / sound / animation / UI-icon-decal.
2. **Extract the mandatory fields:**
   - Style (low-poly stylized / realistic / cartoon), theme context
   - Size (in studs, e.g. 8×5×6) and target platform (mobile/PC)
   - Poly/triangle budget (keep it low for mobile) and max texture resolution
   - Part list (if it is a multi-part prop)
   - Collision type (Box/Hull/Mesh/none), Anchored state
   - License expectation (original generation, or is CC0 acceptable)
3. **If a field is missing:** propose a reasonable default from MEMORY; if it is critical (size/platform), ask the human a single question.
4. **Write the brief as a single block**, hand off to ROUTE_METHOD.

## Outputs
- `outputs/<...>/brief.md` — type + all fields + assumptions marked

## Quality Bar
Every brief has the type, size (studs), platform, poly budget, collision and license fields FILLED (assumptions clearly marked). An unclear request does not go to production.

## Tools
- None (analysis); if needed, a single clarifying question to the human.

## Integration
Brief → ROUTE_METHOD selects the route.
