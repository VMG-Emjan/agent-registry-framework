# Skill: Scenario Deployment

## Purpose
Subject to user approvals, create/edit an inactive draft in Make.com, run a controlled test, and activate it with a separate approval.

## Serves Goals
- Safe operation: 0 unapproved external changes
- Design quality: ≥ 95% validations with no blocking errors

## Inputs
- Approved `SCENARIO_DESIGN` output
- `SCENARIO_VALIDATE` result
- Explicit user approval for the relevant approval gate
- Playwright MCP browser tools (the only deployment mechanism; no Make API/MCP)
- `skills/CANVAS_AUTOMATION.md` — canvas-driving mechanics (slowly:true, overlay, ref, drag rules)

## Pre-Action Rule
Immediately before every external change:
1. State the action to be performed.
2. State which Make account/scenario will be affected.
3. State whether data will be sent to another system.
4. Proceed only if the relevant gate approval exists.

## Process

### A. Inactive Draft Build — Gate 1
1. Show the user the scenario name, architecture, mapping and assumptions.
2. Confirm explicit build approval.
3. Create the new scenario on the live Make canvas with the Playwright browser tools.
4. Leave the scenario inactive.
5. Add the modules, connections, filters, routers and error handlers within the approved scope.
6. Stop wherever a connection is required; the user selects/creates the connection inside Make themselves.
7. Verify the created draft by re-reading the live UI state.

### B. Existing Scenario Update — Gate 1 + Gate 4 if needed
1. First inspect the existing scenario read-only and produce a list of changes.
2. Change only the approved modules/fields.
3. If there is an overwrite, deletion or broad-scope change, obtain Gate 4 approval.
4. Do not change the scenario's initial active/inactive state without permission.

### C. Run Once — Gate 2
1. `SCENARIO_VALIDATE` Layers 1 and 2 must have no blocking errors.
2. The test input and side effects must have been shown to the user.
3. Confirm explicit test approval.
4. Run `Run once` and check the visible execution result.
5. Verify the result in the target system.
6. Record the test result; do not activate automatically.

### D. Activation — Gate 3
1. Show the successful controlled test report.
2. Show the schedule/timezone/webhook and the estimated operation impact.
3. Confirm separate activation approval.
4. Activate the scenario.
5. Verify the active state and the next run time/webhook status in the browser.

## Outputs
```text
Uygulama sonucu
- Scenario adı:
- Scenario ID/URL:
- İşlem:
- Durum: inactive / tested / active / blocked
- Browser UI doğrulaması:
- Run once:
- Kalan manuel connection adımları:
- Uyarılar:
```

## Quality Bar
- Every action is based on the correct gate approval.
- Connection secrets are not written by the agent.
- After the draft is created, the inactive state is verified.
- Activation happens only after a successful controlled test and a separate approval.
- After each action, the visible Make state is re-checked.

## Integration
- Runs at Gate 1 after `SCENARIO_DESIGN` for the inactive build.
- Works together with `SCENARIO_VALIDATE` for the Gate 2 test.
- Performs activation at Gate 3 after a successful test.
