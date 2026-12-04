# Skill: Scenario Validation

## Purpose
Validate a designed or inactive-built Make scenario across the static structure, live UI and approved `Run once` layers.

## Serves Goals
- Design quality: ≥ 95% validations with no blocking errors
- Safe operation: 0 unapproved external changes

## Inputs
- `SCENARIO_DESIGN` output
- Module research evidence
- The inactive live scenario or blueprint, if any
- The user's test approval and test data

## Process

### Layer 1 — Static Design Validation
1. Does every app/module name match the official evidence?
2. Is there exactly one trigger, and is it correct?
3. Are the module connections unbroken?
4. Do the router/filter conditions cover all required branches?
5. Do the mapping source fields actually exist in the upstream output?
6. Are connection placeholders present and secret values absent?
7. Have pagination, limits, rate limits, retries and timeouts been assessed?
8. Are there duplicate/idempotency and empty-data paths?
9. Are the error handler and result/notification behavior defined?
10. Are the schedule, timezone, webhook and operation cost clear?

### Layer 2 — Browser UI Validation
11. Open the inactive scenario with the browser skill.
12. Check the module order, connections, filters and routers via the visible UI.
13. Record missing connections, required fields or warning markers.
14. If a blueprint was imported, verify that the structure Make accepted matches the design.
15. Do not run `Run once` in this layer.

### Layer 3 — Controlled Run Once
16. If there is no Gate 2 approval, stop at this layer.
17. Restate the test payload and any possible side effects.
18. Use a sandbox, mock or test-only target where possible.
19. Run `Run once`.
20. Check each module's input/output bundle result and the error handler behavior.
21. Verify that the expected record was created/not changed in the target system.
22. If the same input can be processed a second time, run the idempotency test.

## Result Rules
- **PASS:** 0 blocking errors; the approved test produced the expected result.
- **PASS WITH WARNINGS:** 0 blocking errors; acceptable warnings are listed explicitly.
- **DESIGN VALIDATED:** Static + UI checks passed but `Run once` approval was not given.
- **BLOCKED:** There is a missing connection, an unverifiable field, a UI warning or a failed test.
- A warning can never be accepted without evidence by calling it a “validator quirk”.

## Outputs
- Each module: PASS / WARNING / ERROR / NOT TESTED
- Static validation result
- Browser UI validation result
- `Run once` result or why it was not run
- Fixed issues
- Remaining warnings and their impact
- Ready / not ready for activation verdict

## Quality Bar
- “Completed” requires zero blocking errors.
- If `Run once` was not done, the result is not presented as production-ready.
- Warnings are not suppressed.
- Test approval is kept separate from draft-creation approval.

## Integration
- Runs after the inactive draft created under Gate 1.
- After a successful controlled test, signals `SCENARIO_DEPLOY` to proceed to the Gate 3 activation stage.
