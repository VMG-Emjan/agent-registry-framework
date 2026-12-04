# Skill: Video Assembly

## Purpose
Select clean clips from the vault and produce an Owl Core countdown Short: hybrid audio + content-specific captions + colored numbered overlay (#1 last).

## Serves Goals
- Stable quality (≥7.0)
- Clip variety (dedup, no repeats of clips used in the last 5 rows)
- Reference feel (≥4 balanced human interactions)

## Inputs
- Vault: approved, overlay-free clips (`/vault-fetch`)
- Music bed: `_assets/music_bed.m4a`
- Overlay payload: `{title, highlight, label, auto_captions:true}`

## Process
1. `/mkdir {row}` (container-owned directory + default captions.srt).
2. `/vault-fetch {row, count, dedup_window, final_only, require_human}`:
   - `final_only=true` (default): only `approved_for_final` clips.
   - `require_human=true`: selection balanced for human interaction.
   - Dedup: exclude what was used in the last 5 rows. Copy clips as `scene_NN_1.mp4`.
   - **Note:** keep `count` at 6-8 — curate may drop some; ≥3 must remain.
3. `/curate {row}`: assembly-level 3-frame vision gate (last line of defense against overlay/toy/hawk that slipped past the vault); renumber the survivors contiguously.
4. `/run {row, overlay}`:
   - Clip i → rank `N-i` (#1 in the LAST clip, suspense).
   - Hybrid audio: clip audio (0.9, if ambient) + music bed (0.15) + loudnorm -14 LUFS; clips with loud overlaid audio are MUTED.
   - auto_captions: Gemini looks at each clip, content-specific caption + dedup.
   - ASS: Arial Black title + colored numbers, thin band, Verdana label.

## Outputs
- `/data/animal-rescue/{row}/output.mp4` (host: `%USERPROFILE%\Desktop\n8n\animal-rescue\{row}\output.mp4`)
- `attribution.txt` (source + license)

## Quality Bar
- `/run` throws an error with <3 clean clips → increase count / expand the vault.
- ONLY our overlay in the final frame (no burned-in numbers/captions from the source).
- Audio present (probe: aac).

## Failure Modes (learned)
- Dedup also excludes TEST rows → good clips get locked, the queue weakens. Before production, clear test-row usage or adjust `dedup_window`.
- A failed run marks clips as "used" (at fetch time) → dedup gets poisoned. Fix: usage should be marked only on a successful render (`_vault_pick.json` sidecar).

## Integration
- Consumes from the vault (VAULT_DISCOVERY output).
- Output → QUALITY_GATE score.
