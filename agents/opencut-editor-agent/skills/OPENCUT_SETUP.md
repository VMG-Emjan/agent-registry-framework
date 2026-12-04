# Skill: OPENCUT_SETUP

## Purpose
Bring up the local OpenCut instance, determine which integration layer is available, and get the edit project ready with media imported.

## Serves Goals
- Brief fulfilment (no editing can start without the tool up)

## Inputs
- Brief (`data/imports/`): source media paths, target format
- MEMORY.md: which version (rewrite/classic) last ran stably on this machine
- Local repo clones: rewrite `opencut-app/opencut`, if needed `opencut-app/opencut-classic`

## Process
1. **Layer probe.** Check the repo README + releases: has an MCP server / Editor API / headless mode been released?
   - If released: write `#strategy` to the journal, notify the human — in this cycle still continue with layer 2 (Playwright); the switch is human-approved.
   - If not released (2026-07 status): layer 2.
2. **Start the instance.** Start with the version noted as stable in MEMORY.md; if there is none, try the rewrite:
   - Rewrite: if there is no repo clone, clone it → `proto use` → `moon run api:dev` (localhost:8787) → `moon run web:dev` (localhost:5173).
   - If the rewrite doesn't come up in 2 attempts, fall back to classic: `bun install` → make `.env.example` into `.env.local` → `docker compose up -d` (db/redis) → `bun dev:web` (localhost:3000). Write to the journal which version you fell back to.
3. **Health check.** Go to the editor page with Playwright, take a snapshot: do the timeline + media panel render? Are there console errors (`browser_console_messages`)? A dead page = does not count as up.
4. **Media pre-inspection.** Read every source file in the brief with ffprobe: duration, resolution, fps, audio stream. Write the table to the report — editing decisions are based on these real values, not on estimates. If a file is missing/broken, stop here and escalate.
5. **Set up project + import.** Open a new project in the editor, write the brief's target format (resolution/aspect ratio) into the project settings, import the source media with `browser_file_upload`. Verify with a snapshot that every file appears in the media panel.
6. **Save + handoff.** Save the project; project name `YYYY-MM-DD_<iş-adı>`. Write "setup tamam, EDIT_EXECUTION hazır" ("setup done, EDIT_EXECUTION ready") to the journal.

## Outputs
- An up and verified OpenCut project (media imported)
- The report draft's "Ortam + Medya Envanteri" (Environment + Media Inventory) section (start of `outputs/YYYY-MM-DD_opencut-editor-agent_<iş-adı>_rapor.md`): version+port used, layer probe result, ffprobe table
- Journal entry

## Quality Bar
- The "up" claim rests on snapshot evidence; an open port is not enough, the timeline must be visible.
- Setup does not count as complete without the media inventory table.
- Number of imported files = number of sources in the brief, exactly.

## Tools
- Bash/PowerShell: git clone, proto, moon, bun, docker compose, ffprobe
- Playwright MCP: browser_navigate, browser_snapshot, browser_console_messages, browser_file_upload, browser_take_screenshot
- WebFetch: repo README/releases layer probe

## Integration
- Hands over to EDIT_EXECUTION: ready project + media inventory.
- Layer probe findings feed HEARTBEAT's "OpenCut Rewrite İzleme" (OpenCut Rewrite Monitoring) section.
