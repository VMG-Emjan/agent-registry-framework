# Skill: Vault Discovery

## Purpose
Find raw, overlay-free, single-owl clips on YouTube and stock them with metadata in the local clip vault — bring the pool to sufficient depth for dedup (≥15 approved).

## Serves Goals
- Pool depth (≥15 non-overlapping clips)
- Clean source (overlay/countdown/caption ~0)

## Inputs
- `DISCOVER_TARGETS` (server.js): owl-core search targets (EN + JP pet-owl terms)
- Existing vault: `/data/animal-rescue/_vault/vault.json` (video_id set for dedup)
- Gemini key (vision gate)

## Process
1. Call `/vault-discover`: `{target_count, per_query, allow_standard}`.
2. CC-first search for each target (+ a non-CC pass if allow_standard).
3. Download a ~6s raw segment per candidate (`watch?v=ID`, download-sections).
4. `geminiTagClip` 3-frame combined gate+tag: `{keep, species, scene_type, human_interaction, overlay, quality_score}`. REJECT: not-an-owl / co-star / AI-art / inanimate / human-as-main-subject / countdown number / burned-in caption / watermark / nest-cam / night-cam / excessive crop / distant-blurry / montage-on-montage.
5. `audioCleanFlag` (volumedetect): ambient vs overlay music.
6. Passing clips go to the vault: full metadata + `approved_for_final` (CC=true automatically, standard=false candidate).
7. Repeat in a loop until a plateau (3 consecutive added=0); each call goes deeper thanks to dedup.

## Outputs
- `vault.json` is updated (new records)
- `clips/{video_id}.mp4` raw segments
- Summary: added/rejected/vault_clean/human_interaction/approved_for_final

## Quality Bar
- NEVER accept a clip with an overlay/countdown (the gate is not loosened).
- A reject ratio of ~7:1 is normal; the pool is finite, the plateau may be at ~25-45.
- Standard-license clips remain candidates (VAULT_CURATION approval is required for the final).

## Tools
- `/vault-discover` endpoint, `/vault-list` (status)
- yt-dlp (`/app/yt-dlp`), ffmpeg, Gemini Flash-Lite

## Integration
- Output pool → consumed by VIDEO_ASSEMBLY (vault-fetch).
- New standard-license candidates → reviewed by VAULT_CURATION.
