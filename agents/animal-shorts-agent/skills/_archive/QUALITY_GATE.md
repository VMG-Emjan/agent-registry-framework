# Skill: Quality Gate

## Purpose
Score the final video with Gemini Vision (Flash-Lite) against 10 criteria; produce a PASS (≥7.0) / REVISE decision + fix orders.

## Serves Goals
- Stable quality (average of last 3 videos ≥7.0, none <6.5)

## Inputs
- `/data/animal-rescue/{row}/output.mp4`
- Gemini key (`_secrets/gemini.key`)

## Process
1. Call `/score {row}` → ffmpeg extracts 10 frames → Gemini JSON report.
2. Criteria (each 0-10): reference_similarity, hook_strength, visual_quality, animal_consistency, scene_selection, cute_funny_core_feel, caption_overlay_match, editing_rhythm, bad_or_irrelevant_scenes, watchability.
3. `overall_score` = average of the 10 criteria. `decision` = PASS (≥7.0) / REVISE.
4. If REVISE, fix a SINGLE variable based on `top_issues` + `next_test_focus` → repeat VIDEO_ASSEMBLY.

## Rubric (user decision)
- Human-owl interaction is POSITIVE/NEUTRAL (part of the reference style), NOT an automatic penalty.
- Penalize only: human as main subject / low owl visibility / rescue-shelter-drama / vlog-stock-ad / species inconsistency.

## Outputs
- Gemini JSON report (overall_score, scores, top_issues, commands, next_test_focus)
- Journal: score + decision + next focus
- Every 3 evaluations a Pipeline State Snapshot (without keys)

## Quality Bar
- Cost ~3.5k tokens/score (2.5k visual). Do not re-score unnecessarily.
- Same error repeated 2+ times → STOP, report to a HUMAN (user rule).
- Max 10 loops (user rule).

## Tools
- `/score` endpoint, Gemini Flash-Lite (retry+backoff 429/500/503)

## Integration
- Scores the VIDEO_ASSEMBLY output; REVISE → feeds back into Assembly.
- PASS videos are submitted for HUMAN final-upload approval (the agent does not publish).
