# Skill: ROUTE_METHOD

## Purpose
Select the cheapest **correct** production route based on the brief — zero-GPU first; heavy local AI is forbidden (insufficient hardware).

## Serves Goals
- Hardware discipline
- Request fulfillment

## Inputs
- `brief.md` (REQUEST_INTAKE)
- `MEMORY.md` — route-selection map (which type → which route worked)
- MCP quota status

## Process
Decision tree (top to bottom, first match wins):

```
1. Ready-made/standard prop requested, quality is urgent
   → SOURCE_CC0 (Creator Store free + scan scripts)  [zero compute]

2. UI / icon / decal / pattern-texture
   → PROCEDURAL_BUILD: Python Pillow/NumPy (FBM/SVG→PNG)  [CPU]
   → or ambientCG/Poly Haven CC0 (SOURCE_CC0)  [zero compute]

3. PBR material / surface
   → SOURCE_CC0 (ambientCG/Poly Haven CC0)  [zero compute]
   → or MCP_GENERATE generate_material  [server-side, zero GPU]

4. Building / prop / terrain / VFX that can be made with primitives
   → PROCEDURAL_BUILD: Luau procedural  [CPU, no quota]

5. Parametric / editable model
   → MCP_GENERATE generate_procedural_model  [server; 24h/50 quota]

6. Single stylized organic mesh (fast)
   → MCP_GENERATE generate_mesh  [server-side, zero GPU; 10k tris default]

7. Humanoid animation (walk/run/idle/emote)
   → ANIMATE_SFX A1: Mixamo (auto-rig + ready anim) → R15/R6 retarget  [processed at Adobe]
   → or A4: Creator Store free Animation bundle + scan scripts  [zero compute]

8. Mechanical / prop / camera animation (door, platform, rotating, floating)
   → ANIMATE_SFX A2: Luau TweenService / KeyframeSequence  [CPU, no quota]

9. Custom rig / skinned mesh animation
   → ANIMATE_SFX A3: Blender headless bake (CPU) or Studio Animation Editor (human-in-the-loop)

10. Sound — ANY type (UI/impact/pickup/ambient loop/realistic effect)
   → DEFER. Sound = final phase (RULES). Record in `audio_queue.md`, DO NOT PRODUCE.
   → Only if the human triggers "ses fazına geç" (or says "şu sesi şimdi yap"):
       S1: Python NumPy+FFmpeg procedural (UI/impact/pickup/loop)  [CPU]
       S2: CC0 library (Kenney/Freesound-CC0/OpenGameArt) → SOURCE_CC0 check
       S3: Creator Store free audio + verify license  [zero compute]

11. Simple mesh requiring custom UV/topology/rig
   → Blender headless (CPU)  [slow but works]

12. Natural/complex organic mesh, solvable ONLY with heavy local AI
   → STOP. Insufficient hardware. Escalate to the human ("hardware constraint").
     Interim: propose the closest stylized alternative (MCP generate_mesh / Luau).
```

**Sound import note:** Even if sound is produced, the import quota (verified 2000/30 days) REQUIRES an upload → human approval gate (ANIMATE_SFX). Animation KeyframeSequence stays inside Studio, no upload needed.

**Strict rule:** No branch calls heavy local AI (SD/ComfyUI/Hunyuan3D/TRELLIS). A request that falls into branch 9 goes to the human.

## Outputs
- `outputs/<...>/route.md` — selected route + rationale + quota check + local GPU load (None/Low)

## Quality Bar
The selected route's local GPU load must be "None" or "Low". If "High", the selection is invalid — fall back to an alternative or escalate.

## Tools
- Quota check: MCP `get_studio_state` / tool error message; audio quota at create.roblox.com.

## Integration
Depending on the selection, MCP_GENERATE / PROCEDURAL_BUILD / SOURCE_CC0 runs → all go to VALIDATE_QA.
