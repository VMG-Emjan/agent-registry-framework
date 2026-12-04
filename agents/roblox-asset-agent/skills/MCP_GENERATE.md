# Skill: MCP_GENERATE

## Purpose
Produce server-side assets with Roblox Studio MCP — mesh, material, procedural model. Spends no local GPU (GenerationService runs on Roblox).

## Serves Goals
- Request fulfillment
- Hardware discipline

## Inputs
- `route.md` (MCP_GENERATE selected)
- `brief.md` — size, poly budget, part list, theme
- An open Roblox Studio session (Place1), MCP connected

## Process
1. **Verify quota:** procedural limit of 50 in a 24h window, mesh ≤10k tris (request lower depending on the budget), max 8 segments.
2. **Prepare the quarantine location:** `Workspace/QuarantineAssets/<asset>` (not production).
3. **Generate (by route type):**
   - `generate_procedural_model` — editable multi-part model (block/sphere/cylinder/wedge). Prompt with size+parts+theme.
   - `generate_material` — material variant such as wood/fabric/stone.
   - `generate_mesh` — single stylized organic mesh; give the triangle budget in the prompt.
4. **Place:** put it in the quarantine folder, set PrimaryPart/Pivot/Anchored/Collision.
5. **Produce at most 3 candidates** (quota + clutter control); keep the best, move the rest to `Review/`.
6. Take images from two angles with **screen_capture** → hand to VALIDATE_QA.

## Outputs
- In Studio: `Workspace/QuarantineAssets/<asset>`
- `outputs/<...>/mcp_*.png` (screen_capture)
- Generation parameters (prompt, model, seed if any) → manifest draft

## Quality Bar
Asset is in quarantine, within the poly budget, correct Pivot/PrimaryPart, contains no scripts. Quota exceeded → fall back to the procedural/CC0 route.

## Tools
- Roblox_Studio MCP: `generate_mesh`, `generate_material`, `generate_procedural_model`, `insert_asset`, `screen_capture`, `inspect_instance`, `multi_edit`.

## Integration
Output → VALIDATE_QA (static + visual + functional + manifest).
