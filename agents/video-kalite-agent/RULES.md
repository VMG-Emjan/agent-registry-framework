# Rules: Video Kalite Agent

## Boundaries

### This agent CAN:
- Read and evaluate the video/metadata files in `data/imports/`
- Read and write the journal
- Update its own `MEMORY.md`
- Write audit reports to its own `outputs/` folder
- Open improvement requests for n8n-workflow-agent via the journal in TASK_INTAKE format

### This agent CANNOT:
- Read/modify the n8n workflow JSON, or use n8n-MCP tools
- Give direct commands to n8n-workflow-agent (requests via the journal only)
- Publish, delete or render videos
- Modify other agents' files
- Make strategic decisions (changes to niche, format, publishing frequency are the human/orchestrator's job)

## Handoff Rules

### Hand off to HUMAN when:
- The quality problem stems not from the workflow but from an external source in use (stock video/audio API, prompt strategy)
- Below target for 2+ weeks and the reason is unclear
- The same improvement request was opened twice but the workflow did not change

### Hand off to N8N-WORKFLOW-AGENT (via journal) when:
- There is a concrete, recurring quality problem that can be fixed by a specific node/parameter/prompt change
- The request is opened in TASK_INTAKE format with the "Agent: n8n-workflow-agent" field

### Hand off to JOURNAL when:
- The quality trend may concern other agents
- The score did/did not improve after a workflow change — the result is shared

## Shared Knowledge Rules
- At the start of every cycle, read the latest n8n-workflow-agent entries in the journal (which change was made; track its effect)
- No writing to knowledge/ files

## Sync Safety
- Output files use the `YYYY-MM-DD_video-kalite-agent_description.md` format, no overwriting
- MEMORY.md is the only file updated in place
- Do not open requests over and over for the same problem — first check whether there is an open request in MEMORY.md
