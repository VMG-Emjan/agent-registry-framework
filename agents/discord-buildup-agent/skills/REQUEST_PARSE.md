# Skill: REQUEST_PARSE

## Purpose
Turn a free-text request (data/imports/ or directly in the prompt) into a concrete, applicable list of changes: each item add/edit + target category/channel/role.

## Serves Goals
- Request completeness (no item may be missed)
- Accuracy (every item must be mapped to the correct target)

## Inputs
- Free-text request: `data/imports/` or directly in the prompt
- SERVER_AUDIT output — the current inventory (for target mapping + duplication check)

## Process
1. Split the request into items — each sentence/demand is one atomic change.
2. Classify each item:
   - **Type:** category / channel / role / permission
   - **Action:** add (create) or edit (edit)
   - **Target:** under which category / which channel / which role
   - **Properties:** name, type (text/voice), order, colour, permission details
3. Map against the audit inventory:
   - Does the item already exist? → action = **edit** (not create).
   - Does the target category/channel exist? → if not, ESCALATE (contradiction).
4. Flag any delete request separately → only if explicitly requested, and only the named item.
5. Flag ambiguous items (missing target, vague name) → ESCALATE.
6. Order the items for application: categories first, then channels, then roles/permissions (dependency order).

## Outputs
- `outputs/YYYY-MM-DD_discord-buildup-agent_plan.md` — numbered item list: [type | action | target | properties | create/edit]

## Quality Bar
- EVERY item in the request is in the list (none skipped).
- Every item has a clear target and a create/edit decision.
- Items that exist in the audit are marked as edit (no duplicate creation).
- Ambiguous/contradictory items are clearly stamped ESCALATE.

## Tools
- None (text analysis). Uses the SERVER_AUDIT output as input.

## Integration
- Takes the inventory from SERVER_AUDIT.
- Feeds the STRUCTURE_APPLY (category/channel) and ROLE_PERMISSION_APPLY (role/permission) items.
- CHANGE_VERIFY uses this plan list as the "expected state".
