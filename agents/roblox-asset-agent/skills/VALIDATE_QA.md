# Skill: VALIDATE_QA

## Purpose
Before counting an asset as "done", verify it statically + visually + functionally, write the manifest, keep it in quarantine — no unapproved production/upload.

## Serves Goals
- Quality gate
- License/security
- Approval discipline

## Inputs
- The produced/sourced asset (in quarantine)
- `brief.md` (budget/collision/license targets)
- Production parameters (route, prompt/seed, source ID)

## Process
1. **Static check:** format, size (studs), triangle count (within budget?), material/texture count, texture resolution, alpha, pivot/PrimaryPart, scripts (must be 0 — scanned in the Creator Store step), license.
2. **Visual check:** `screen_capture` from two angles + near/far + mobile resolution. Check for watermarks/baked shadows/meaningless text/UI readability.
3. **Functional check:** correct collision type, Anchored state, network ownership, does the animation play (if any), performance (parts/tris reasonable).
4. **Write the manifest** (YAML below).
5. **Decision:** all ✓ → leave in quarantine + delivery signal. ✗ → go back to the producing skill.
6. **If an upload/publish is needed → STOP, ask for human approval.** No unapproved Open Cloud upload / move to production.

## Quality Gate (manifest)
```yaml
asset_name: StylizedPirateStall_A
status: pass
source_type: mcp_procedural | luau | cc0 | creator_store | proc_texture | proc_audio | blender | mixamo
source_id: null            # ID if from Creator Store
license: original_generated | CC0 | CC-BY(credited)
local_gpu_used: false      # ALWAYS false — heavy local AI is forbidden
seed: 48291
dimensions_studs: [8, 5, 6]
triangle_count: 2984
material_count: 3
texture_max_resolution: 1024
collision: hull
anchored: true
scripts_found: 0
moderation_status: local_not_uploaded
mobile_visual_check: pass
playtest_check: pass
review_images: [front.png, mobile.png]
```

## Quality Bar
All fields filled, `local_gpu_used: false`, `scripts_found: 0` (or scanned and cleaned), license clear, within budget. If any field is ✗, status=pass is NOT WRITTEN. Upload never without approval.

## Tools
- Roblox_Studio MCP `screen_capture`, `inspect_instance`, `start_stop_play`, `get_console_output`, `script_grep`.

## Integration
✓ → SELF_IMPROVE (lesson) + journal delivery signal. ✗ → back to MCP_GENERATE/PROCEDURAL_BUILD/SOURCE_CC0.
