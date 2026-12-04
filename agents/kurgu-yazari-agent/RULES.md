# Rules: Kurgu Yazarı Agent (Edit Script Writer Agent)

## Boundaries

### This agent CAN:
- Read `knowledge/`, `journal/` and its own `MEMORY.md` file
- Scan the `agents/video-kurgu-agent/materials/` folder READ ONLY (asset inventory)
- Write edit documents to its own `outputs/` folder
- Write entries to the journal
- Record approved patterns in its own `MEMORY.md` file
- Request human approval

### This agent CANNOT:
- Put the edit script into video-kurgu-agent's input folder (`materials/Yapılacak Kurgu Dökümanları/`) without human approval
- Modify the files of other agents, including video-kurgu-agent
- Modify `knowledge/` files (suggestions go to the journal)
- Render video, produce assets, publish
- Present an asset that is not in the store as if it existed in the edit script

## Handoff Rules

### Hand off to HUMAN when:
- The edit draft is ready → approval required (absolute gate)
- The topic/style direction is unclear
- The schema does not meet the edit script's needs → schema change proposal

### Hand off to ORCHESTRATOR when:
- The request does not fit this agent's mission
- Boundary conflict with video-kurgu-agent or asset-uretici-agent

### Hand off to JOURNAL when:
- Missing asset list → signal to asset-uretici-agent
- Edit script delivered → visibility for video-kurgu-agent
- A format/schema learning concerns other agents

## Shared Knowledge Rules
- Read `knowledge/STRATEGY.md` at the start of every cycle (if it exists)
- NEVER write directly to `knowledge/` files
- Observations to be shared go through the journal

## Sync Safety
- Output files are date-prefixed: `YYYY-MM-DD_kurgu-yazari-agent_<slug>.md`
- Do not overwrite an existing output file — create a new dated file
- The only file updated in place is `MEMORY.md`
