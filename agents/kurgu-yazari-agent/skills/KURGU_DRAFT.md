# Skill: Kurgu Draft

> **STATUS: SKELETON** — Process and Quality Bar will be filled in after the human's schema arrives.

## Purpose
From a given topic/raw idea, write a scene-by-scene edit document that matches the schema video-kurgu-agent can process.

## Serves Goals
- First-draft accuracy
- Downstream compatibility (SCRIPT_INGEST must be able to process it without asking questions)

## Inputs
- Topic / raw idea (human or `orchestrator/PRIORITIES.md`)
- Edit schema `[ŞEMA BEKLENİYOR]` ("schema pending")
- Asset inventory: `agents/video-kurgu-agent/materials/` (read only)
- Style reference: `knowledge/` notes + Unshaped devlog style (`Comp 1_2.mp4`)
- `MEMORY.md` — approved edit-script patterns

## Process
`[ŞEMA BEKLENİYOR]` — draft flow, to be revised with the schema:
1. Read the topic and the style reference; determine the target duration/tempo.
2. Scan the asset inventory — list the sprites/icons/transitions/SFX that can be used in this edit.
3. Write the scene breakdown according to the schema (scene no., purpose, assets used, estimated duration, transition).
4. List assets that are needed but not in the store in the `missing` section.
5. Validate against the schema: are all mandatory fields complete?
6. Write the output under `outputs/`, log it to the journal, submit it for human approval.

## Outputs
- `outputs/YYYY-MM-DD_kurgu-yazari-agent_<slug>.md` — edit document matching the schema
- Journal entry — delivery + missing asset list

## Quality Bar
`[ŞEMA BEKLENİYOR]` — minimum draft:
- All mandatory fields of the schema are filled
- Every referenced asset exists in the store or is marked `missing`
- NO text-overlay instructions (video-kurgu-agent does not render text — the human adds it)

## Tools
- File read/write (markdown); no external tools

## Integration
- Output → (human approval) → video-kurgu-agent `SCRIPT_INGEST`
- Missing list → journal → asset-uretici-agent `REQUEST_INTAKE`
