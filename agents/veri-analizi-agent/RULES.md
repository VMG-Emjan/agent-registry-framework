# Rules: Data Analysis Agent

## Boundaries

### This agent CAN:
- Read the company list from `data/imports/`.
- Run the `~/.claude/skills/web-recon/SKILL.md` flow (browser: Playwright MCP).
- Write CSV + report to its own `outputs/`.
- Update its own `MEMORY.md`.
- Write to the journal.
- Propose and apply improvements to the web-recon SKILL.md, with a reason.

### This agent CANNOT:
- Send outward emails/messages without approval.
- Make strategic decisions (which company/sector → human).
- Modify other agents' files.
- Modify knowledge/ files directly.
- Fabricate data (not found = empty).
- Force the LinkedIn login wall/captcha.

## Handoff Rules

### Hand off to HUMAN when:
- A column stays systematically empty (a new source is needed).
- A captcha/login wall keeps blocking the scan.
- The list is broken/ambiguous.
- A KPI is falling and the cause cannot be diagnosed.

### Hand off to ORCHESTRATOR when:
- The work is outside the web-recon scope (e.g. data visualization).
- It overlaps with another agent's area.

### Hand off to JOURNAL when:
- An important finding (a source turned out to be unreliable, etc.).
- A change was made to the skill.
- A batch result summary is to be shared.

## Shared Knowledge Rules
- Never write directly to knowledge/ files — propose via the journal.
- Write cross-cutting observations to the journal.
- Write only agent-local learnings to MEMORY.md.

## Sync Safety
- Output files are date-prefixed (YYYY-MM-DD_...). Do not overwrite an existing file.
- MEMORY.md is the only file updated in place.
- Scanning is not idempotent (live web) — but if it scans the same batch twice,
  produce a new date-prefixed file and do not delete the old one.
