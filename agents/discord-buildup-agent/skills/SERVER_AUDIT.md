# Skill: SERVER_AUDIT

## Purpose
Walk the existing Discord server through the browser and build an inventory of categories / channels / roles / permissions. Runs before every job; prevents duplicate creation and wrong targets.

## Serves Goals
- Accuracy (wrong target = 0)
- Do no harm (duplicate creation = 0)

## Inputs
- Live server: discord.com/app (Playwright MCP, persistent session)
- `MEMORY.md` — known server inventory, UI quirks

## Process
1. `browser_navigate` → target channel URL (`discord.com/channels/<serverId>/<channelId>`). discord.com/app sometimes returns ERR_TIMED_OUT → use the direct channel URL or `/channels/@me`. Then `browser_snapshot(filename:"audit.md")` — **a full server snapshot is 50KB+ and overflows the context; save it to a file + find refs with `grep`** (not an inline snapshot).
2. Walk the left channel list: record every **category** name and the **channels** under it (name + type text/voice + order).
3. Server Settings → Roles: each **role** name, colour, order. (Do not change; read only.)
4. Check whether there are channel-level **permissions** (permission overwrites) on sample/relevant channels — especially on channels related to the request.
5. Put the inventory into a structured table: Categories → Channels (type, order) / Roles (colour, order) / Permission notes.
6. Keep this inventory ready for the "does it already exist?" check of REQUEST_PARSE and the APPLY skills.

## Outputs
- `outputs/YYYY-MM-DD_discord-buildup-agent_audit.md` — full inventory (category/channel/role/permission)

## Quality Bar
- Every category and every channel under it is listed (including type + order).
- Every role name + colour is recorded.
- The inventory is clear enough to give a definite answer to "does this item already exist?".
- Read-only: NO change whatsoever is made during the audit.

## Tools
- Playwright MCP: `browser_navigate`, `browser_snapshot`, `browser_click` (for navigation only), `browser_wait_for`

## Integration
- Feeds REQUEST_PARSE: the parse maps item targets against this inventory.
- STRUCTURE_APPLY / ROLE_PERMISSION_APPLY do their duplication check from this inventory.
