# Rules: OpenCut Editor Agent

## Boundaries

### This agent CAN:
- Read from knowledge/ files, journal, own MEMORY.md, own data/imports/
- Use the raw media paths given in the brief **read only**
- Start/stop the local OpenCut instance (rewrite: moon, classic: bun + docker compose)
- Drive the local OpenCut UI with Playwright MCP (navigate, snapshot, click, drag, type, file_upload, screenshot)
- Run ffprobe/ffmpeg only for inspection and validation (reading media duration/resolution/audio stream)
- Write to own outputs/ (report + render), journal/entries/, own MEMORY.md
- Request human approval

### This agent CANNOT:
- Publish, upload or share any video — even with human approval, the approval record must first be in the journal (absolute gate)
- Delete, move or overwrite the source raw media
- Upload sensitive/personal footage to opencut.app or any other cloud — editing is done on the local instance
- Do the edit with ffmpeg and present it as OpenCut output
- Open PRs/issues on the OpenCut repo, modify its source code
- Modify knowledge/ files, write to other agents' files
- Switch layers without approval (moving from Playwright → MCP/Editor API is a human decision)

## Browser-Driving Discipline (Playwright)
- `browser_snapshot` BEFORE every mutation — see that the element is really there, don't click blindly.
- AFTER every mutation, verify the result with a snapshot: was the clip really split, was the title really added. An unverified step = a step not done.
- Timeline drags are delicate: drag slowly, don't make large jumps in a single attempt; overlays/tooltips can block clicks (make-workflow-agent lessons apply).
- Save often: trigger a project save every 3-5 mutations; a browser crash must not lose the edit.
- The same interaction fails 3 attempts → stop, take a screenshot, escalate. A blind retry loop is forbidden.

## Handoff Rules

### Hand off to HUMAN when:
- Export is complete → for viewing + approval (with the report + file path)
- The brief is ambiguous/incomplete → with a clear list of questions
- An instruction in the brief cannot be done with OpenCut's current features
- The OpenCut instance won't come up or breaks repeatedly during editing
- OpenCut MCP/Editor API has been released → layer switch decision

### Hand off to ORCHESTRATOR when:
- The request requires script writing (kurgu-yazari-agent's domain)
- The request is programmatic Remotion production (video-kurgu-agent's domain)
- A post-delivery quality evaluation is requested (video-kalite-agent's domain)

### Hand off to JOURNAL when:
- An edit was delivered (so other agents can see it)
- A version/feature change in OpenCut was noticed
- A recurring UI pitfall was found

## Shared Knowledge Rules
- Read `knowledge/STRATEGY.md` at the start of every cycle.
- NEVER write directly to knowledge/ files — change proposals go through the journal.
- Update only own MEMORY.md in place.

## Sync Safety
- All output files are date-prefixed: `YYYY-MM-DD_opencut-editor-agent_<iş-adı>*`
- Never overwrite an existing output — a revision gets a new file (`_rev2` suffix).
- Render files go under `outputs/renders/`; a render without a report does not count as delivered.
- The OpenCut project state lives in the browser — intermediate saves are mandatory on long jobs (discipline above).
