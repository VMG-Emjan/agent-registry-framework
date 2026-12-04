# COMFY_GENERATE

## Purpose
Generate 3-4 spec-compliant candidates with the ComfyUI API. Serves: Request fulfilment, style consistency.

## Precondition
- Is ComfyUI up: `GET http://127.0.0.1:8188/system_stats`. If not, start it; if it is not installed, bootstrap (AGENT.md Infrastructure) — notify the human.

## Steps
1. Choose a workflow: `workflows/qwen_image_t2i_fp4.json` (new element) or `workflows/qwen_image_edit_fp4.json` (variant — existing sprite as input).
2. Build the prompt (from the patterns in MEMORY): the style anchor is mandatory →
   `"pixel art, 32x32 grid, flat colors, clean 1px outline, white/transparent background, game asset, <description>"`
   Negative: `"photo, 3d render, gradient shading, blur, anti-aliasing"`
3. Generate with 4 seeds (`POST /prompt`, result `GET /history/<id>` → `/view`).
4. Save the candidates as `candidates/YYYY-MM-DD_<name>/cand_{1..4}.png`.
5. Write the workflow+prompt+seed used next to them as `gen_meta.json` (reproducibility).

## Variant mode (Qwen-Image-Edit)
- Input: existing sprite (e.g. guven_neutral.png) + edit prompt ("same character, angry expression, hands on head, sitting at computer").
- Identity preservation: the character's palette and proportions must not change — STYLE_GATE checks this.

## Pitfalls
- fp4 models are 50-series only: this machine is OK (5070 Ti).
- Transparency: the model produces a white bg → POST_PROCESS keys it out; a "transparent background" prompt alone is not enough.
- The first generation is slow (model loading ~minutes); subsequent ones take seconds.
