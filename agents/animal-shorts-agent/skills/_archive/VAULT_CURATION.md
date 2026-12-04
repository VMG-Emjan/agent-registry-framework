# Skill: Vault Curation

## Purpose
Review standard-license (NA) candidate clips in the vault; collect/apply HUMAN approval for final upload. Check license + quality + overlay safety.

## Serves Goals
- Clean source (overlay/burn-in ~0)
- License safety (only approved clips go into the final)

## Inputs
- Vault: `/vault-list` → metadata for each clip (license, approved_for_final, overlay, human_interaction, quality_score, use_count)

## Process
1. `/vault-list` → list the `approved_for_final=false` (standard/NA-license) candidates.
2. Show each candidate to a HUMAN: source_url, channel, license, scene_type, quality_score.
3. HUMAN decision:
   - Approve → `/vault-approve {video_ids:[...], approve:true}` → `approved_for_final=true`.
   - Reject → `approve:false` (never goes into the final).
4. Suspicious license/unclear copyright → do NOT take it into the final, leave it as a candidate.
5. Periodically: flag/clean vault clips that keep getting dropped in curate (false positives).

## Outputs
- Updated `approved_for_final` flags
- Human approval record (journal)

## Quality Bar
- CC BY = automatically approved. Everything else requires HUMAN approval.
- HUMAN = the final-upload decision authority (user rule). The agent never approves on its own.
- An unapproved clip is not selected in vault-fetch `final_only=true`.

## Tools
- `/vault-list`, `/vault-approve`

## Integration
- Holds VAULT_DISCOVERY's standard-license output at the gate.
- Approved ones → enter VIDEO_ASSEMBLY's `final_only` pool.
