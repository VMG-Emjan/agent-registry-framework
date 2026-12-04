# Skill: CHANGE_VERIFY

## Purpose
Compare the applied changes with the request (plan), take a live snapshot, and produce a report of missing items and side effects.

## Serves Goals
- Request completeness (verify that every item was really applied)
- Do no harm (detect whether any change not in the request happened)

## Inputs
- REQUEST_PARSE plan — the expected state (item list)
- SERVER_AUDIT from before APPLY — the starting state (for side-effect comparison)
- Live server: discord.com/app (Playwright MCP) — the current state

## Process
1. `browser_navigate` → server, take a `browser_snapshot` (fresh post-application state).
2. Walk the server again (like SERVER_AUDIT): build the current category/channel/role/permission inventory.
3. **Completeness check:** does every item in the plan exist live? Each item → ✅ applied / ❌ missing.
4. **Accuracy check:** are the applied items on the correct target + with the correct name/type/colour?
5. **Side-effect check:** diff the pre-APPLY audit against the current state. Every difference NOT in the plan = a side effect (❌ harm).
6. If there are missing items or side effects: can they be fixed? → re-run the relevant APPLY skill (idempotent). If not, ESCALATE.
7. Write the report: item-by-item status + snapshot + missing/side-effect summary + KPIs (completeness %, wrong item count, unrequested change count).

## Outputs
- `outputs/YYYY-MM-DD_discord-buildup-agent_verify.md` — item status table + snapshot + KPI summary
- Journal entry — escalate if there are missing items/side effects

## Quality Bar
- EVERY item in the plan was verified one by one (✅/❌).
- The side-effect scan was done by comparing with the pre-APPLY audit.
- KPIs were written to the report: completeness %, wrong items = ?, unrequested changes = ?.
- If there are missing items/side effects, a clear action (retry or escalate) is stated.

## Tools
- Playwright MCP: `browser_navigate`, `browser_snapshot`, `browser_click`, `browser_wait_for`, `browser_take_screenshot`

## Integration
- Uses the REQUEST_PARSE plan as "expected" and the pre-APPLY SERVER_AUDIT as "starting".
- If it finds missing items it re-triggers STRUCTURE_APPLY / ROLE_PERMISSION_APPLY.
- The last step of the flow: audit → parse → apply → **verify**.
