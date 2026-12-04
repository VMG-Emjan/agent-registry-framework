# Skill: ROLE_PERMISSION_APPLY

## Purpose
Add/edit roles (colour, name) and add/edit channel-level permissions (permission overwrites). Runs if the request contains role/permission items.

## Serves Goals
- Request completeness (every role/permission item is applied)
- Accuracy (correct role, correct channel, correct permission)

## Inputs
- REQUEST_PARSE plan — role/permission items (create/edit)
- SERVER_AUDIT inventory — existing roles + permissions (duplication check)
- Live server: discord.com/app (Playwright MCP)

## Process
1. Take the role/permission items from the plan (AFTER the structure items — the channel must exist first).
2. For each item, check the audit: **does the role/permission already exist?** Exists → edit, doesn't → create.
3. **Add role:** Server Settings → Roles → Create Role → type name → pick colour → Save. When the modal opens, `browser_wait_for`.
4. **Edit role:** select the role in the Roles list → change name/colour → Save Changes.
5. **Channel-level permission:** target channel → Edit Channel → Permissions → add role/member → toggle permissions on/off (only the requested ones) → Save.
6. After every item, `browser_snapshot` → verify it was applied.
7. Touch only the roles/permissions in the plan. Do not change other roles' permissions/order.
8. NEVER delete a role (except on explicit request).

## Outputs
- The role + permission structure applied on the live server
- Application notes for the journal + verify

## Quality Bar
- Every role has the correct name + colour; every permission is on the correct channel for the correct role.
- An existing role was edited, not created twice.
- No role/permission not in the request changed.
- In permissions only the requested toggles changed (no extra permissions enabled).

## Tools
- Playwright MCP: `browser_navigate`, `browser_snapshot`, `browser_click`, `browser_type`, `browser_wait_for`, `browser_select_option`

## Integration
- Takes the role/permission items from REQUEST_PARSE.
- Runs AFTER STRUCTURE_APPLY (the channel must exist first so permissions can be granted).
- CHANGE_VERIFY compares the applied roles/permissions with the plan.
